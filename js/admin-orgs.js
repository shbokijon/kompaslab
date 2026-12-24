// ═══════════════════════════════════════════════════════════════
//  KOMPAS LAB — admin-orgs.js (2026-12-25): Admin → Muassasalar
//  Maktab yoki OTM uchun oʻrinli paket: yaratish, tahrirlash, masʼul biriktirish.
//  Oʻquvchilar roʻyxati va jarayoni: maktab-panel.html?o=<id> (admin uchun ham ochiq).
//  RPC: kompas_admin_orgs, kompas_admin_org_save (faqat admin). Sanalar Toshkent vaqti bilan.
// ═══════════════════════════════════════════════════════════════
const OR = (() => {
  const LABS = [['bachelor-lab', 'Bakalavr'], ['gks-lab', 'GKS'], ['usa-lab', 'USA'], ['master-lab', 'Magistratura'], ['phd-lab', 'PhD']]
  const DAY = 86400000, $ = (id) => document.getElementById(id)
  const esc = (x) => String(x == null ? '' : x).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
  const say = (t) => { if (typeof toast === 'function') toast(t) }
  // Baza: tugash = oxirgi kundan keyingi 00:00 (Toshkent, UTC+5). Formada oxirgi ochiq kun koʻrsatiladi.
  const toDay = (iso, last) => new Date(new Date(iso).getTime() + 5 * 3600000 - (last ? 1000 : 0)).toISOString().slice(0, 10)
  const toIso = (d, last) => new Date(new Date(d + 'T00:00:00+05:00').getTime() + (last ? DAY : 0)).toISOString()
  const dmy = (d) => d.split('-').reverse().join('.')
  const link = (o) => 'https://www.kompaslab.uz/maktab?k=' + o.code
  const ERR = { SEATS_TOO_LOW: 'Oʻrin soni qoʻshilgan oʻquvchilardan kam boʻlmasin', COURSE_REQUIRED: 'Kamida bitta dastur tanlang', GROUP_REQUIRED: 'Sinf yoki guruhlarni yozing', ACCESS_DENIED: 'Faqat Super Admin oʻzgartira oladi' }
  let rows = [], cur = null

  function form(o) {
    cur = o || null
    const d = o || { name: '', seats: 100, kind: 'trial', price_som: '', groups: ['9-sinf', '10-sinf', '11-sinf'], courses: ['bachelor-lab', 'gks-lab', 'usa-lab'], managers: [], starts_at: new Date().toISOString(), expires_at: new Date(Date.now() + 31 * DAY).toISOString() }
    $('orForm').innerHTML = `<div class="card"><div class="ch"><h2>${o ? esc(o.name) : 'Yangi muassasa'}</h2></div><div class="mb">
      <div class="fr klx-two"><div class="fld"><label for="orName">Nomi *</label><input id="orName" maxlength="120" value="${esc(d.name)}"></div>
      <div class="fld"><label for="orSeats">Oʻrinlar soni *</label><input id="orSeats" type="number" min="1" max="2000" value="${d.seats}"></div></div>
      <div class="fr klx-two"><div class="fld"><label for="orFrom">Boshlanishi *</label><input id="orFrom" type="date" value="${toDay(d.starts_at)}"></div>
      <div class="fld"><label for="orTo">Oxirgi ochiq kun *</label><input id="orTo" type="date" value="${toDay(d.expires_at, true)}"></div></div>
      <div class="fr klx-two"><div class="fld"><label for="orKind">Holati</label><select id="orKind"><option value="trial">Bepul sinov</option><option value="paid">Toʻlangan</option></select></div>
      <div class="fld"><label for="orPrice">Paket narxi, soʻm</label><input id="orPrice" type="number" min="0" value="${esc(d.price_som)}"></div></div>
      <div class="fld"><label>Dasturlar (hamma modullari bilan)</label><div class="klx-actions">${LABS.map(([s, t]) => `<label class="klx-modopt"><input type="checkbox" name="orLab" value="${s}"${(d.courses || []).includes(s) ? ' checked' : ''}> ${t}</label>`).join('')}</div></div>
      <div class="fld"><label for="orGroups">Sinf yoki guruhlar (vergul bilan)</label><input id="orGroups" value="${esc(d.groups.join(', '))}"></div>
      <div class="fld"><label for="orMan">Masʼul emaili (bir nechta boʻlsa vergul bilan)</label><input id="orMan" value="${esc((d.managers || []).map(m => m.email).join(', '))}"><p class="klx-muted">Masʼul avval saytda roʻyxatdan oʻtgan boʻlishi kerak.</p></div>
      ${o ? `<label class="klx-modopt"><input type="checkbox" id="orClosed"${o.closed_at ? ' checked' : ''}> Kirishni yopish (hamma oʻquvchida modullar yopiladi)</label>` : ''}
      <div class="klx-actions"><button class="btn bp bsm" type="button" id="orSave">Saqlash</button><button class="btn bs bsm" type="button" id="orCancel">Bekor qilish</button></div></div></div>`
    $('orKind').value = d.kind
    $('orSave').onclick = save
    $('orCancel').onclick = () => { $('orForm').innerHTML = '' }
    $('orForm').scrollIntoView({ block: 'start' })
  }
  async function save() {
    const list = (id) => $(id).value.split(',').map(x => x.trim()).filter(Boolean)
    const from = $('orFrom').value, to = $('orTo').value, seats = +$('orSeats').value
    if ($('orName').value.trim().length < 2) return say('⚠️ Nomini yozing')
    if (!Number.isInteger(seats) || seats < 1 || seats > 2000) return say('⚠️ Oʻrin soni 1 dan 2000 gacha')
    if (!from || !to || to < from) return say('⚠️ Sanalarni tekshiring')
    const closed = !!($('orClosed') && $('orClosed').checked)
    if (closed && !cur.closed_at && !confirm(cur.name + ': hamma oʻquvchida modullar yopiladi. Davom etilsinmi?')) return
    $('orSave').disabled = true
    const { error } = await supabase.rpc('kompas_admin_org_save', { p_id: cur ? cur.id : null, p_name: $('orName').value.trim(), p_seats: seats, p_kind: $('orKind').value,
      p_price: $('orPrice').value === '' ? null : +$('orPrice').value, p_starts: toIso(from), p_expires: toIso(to, true), p_groups: list('orGroups'),
      p_courses: [...document.querySelectorAll('[name=orLab]:checked')].map(x => x.value), p_managers: list('orMan'), p_closed: closed })
    if (error) {
      $('orSave').disabled = false
      const k = Object.keys(ERR).find(x => error.message.includes(x))
      return say('❌ ' + (k ? ERR[k] : error.message.includes('MANAGER_NOT_FOUND') ? 'Bu email saytda roʻyxatdan oʻtmagan: ' + error.message.split(': ').pop() : error.message))
    }
    $('orForm').innerHTML = ''; say('✅ Saqlandi'); load()
  }
  async function load() {
    const box = $('orList')
    const { data, error } = await supabase.rpc('kompas_admin_orgs')
    if (error) { box.textContent = 'Roʻyxat olinmadi: ' + error.message; return }
    rows = data || []
    box.innerHTML = rows.length ? rows.map((o, i) => {
      const off = o.closed_at || new Date(o.expires_at) <= new Date()
      return `<div class="klx-grant"><div><b style="font-size:15px">${esc(o.name)}</b> <span class="tag ${off ? 'tg' : o.kind === 'paid' ? 'tgr' : 'tgd'}">${off ? 'Yopiq' : o.kind === 'paid' ? 'Toʻlangan' : 'Bepul sinov'}</span>
        <div class="klx-muted">Oʻrin: ${o.active} / ${o.seats}${o.pending ? ', tasdiq kutmoqda: ' + o.pending : ''} · ${dmy(toDay(o.starts_at))} dan ${dmy(toDay(o.expires_at, true))} gacha${o.price_som ? ' · ' + Number(o.price_som).toLocaleString('ru-RU') + ' soʻm' : ''}</div>
        <div class="klx-muted">Masʼul: ${(o.managers || []).map(m => esc(m.name || m.email)).join(', ') || 'biriktirilmagan'}</div></div>
        <div class="klx-actions"><a class="btn bp bsm" href="maktab-panel.html?o=${esc(o.id)}" target="_blank" rel="noopener">Oʻquvchilar</a><button class="btn bs bsm" type="button" data-or="copy" data-i="${i}">Havola</button><button class="btn bs bsm" type="button" data-or="edit" data-i="${i}">Tahrirlash</button></div></div>`
    }).join('') : 'Hozircha muassasa yoʻq.'
  }
  function open() {
    const sec = $('sec-orgs')
    if (!sec.dataset.built) {
      sec.dataset.built = '1'
      sec.innerHTML = '<div class="card"><div class="ch"><h2>Muassasalar</h2><button class="btn bp bsm" type="button" id="orNew">+ Yangi muassasa</button></div><div class="mb" id="orList">Yuklanmoqda...</div></div><div class="klx-margin" id="orForm"></div>'
      $('orNew').onclick = () => form(null)
      sec.addEventListener('click', async (e) => {
        const b = e.target.closest('[data-or]'); if (!b) return
        const o = rows[+b.dataset.i]
        if (b.dataset.or === 'edit') return form(o)
        try { await navigator.clipboard.writeText(link(o)); say('✅ Havola nusxalandi') } catch (x) { prompt('Havola:', link(o)) }
      })
    }
    load()
  }
  return { open }
})()
