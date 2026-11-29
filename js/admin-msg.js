// ═══════════════════════════════════════════════════════════════
//  KOMPAS LAB — admin-msg.js (2026-11-29): Admin → Xabarlar
//  Tablar: Navbat (outreach_queue), Toʻlovni boshlaganlar, Yuborish (broadcasts),
//  Tarix, Bot sozlamalari (cron ishlari, Telegram adminlar), Bloklanganlar.
//  Baza: supabase/migrations/20261129b_xabarlar_paneli.sql (RPC kompas_admin_*).
//  Yuborish: Edge Function admin-msg (Telegram tokeni va RESEND_API_KEY serverda).
//  Test hisoblari (admin, shbokijon@gmail.com, kompaslab.uz@gmail.com) roʻyxatlarga kirmaydi.
//  Matn manbada amaldagi alifboda; ekranda alifbo.js, yuborishda server yangi alifboga oʻgiradi.
// ═══════════════════════════════════════════════════════════════
const MS = (() => {
  const $ = (id) => document.getElementById(id)
  const esc = (x) => String(x == null ? '' : x).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
  const SEG = {
    checkout_left: 'Toʻlov sahifasida qolgan', pay_failed: 'Toʻlov oʻtmadi', m0_done: 'M0 tugadi, toʻlov yoʻq',
    m0_stalled: 'M0 da toʻxtagan', reg_no_m0: 'Roʻyxatdan oʻtgan, M0 ochmagan', all: 'Hammasi',
    no_tg: 'Telegram ulanmaganlar', paid: 'Obunachilar', subs: 'Obunachilar',
    free: 'Bepul (M0)', hot: 'Issiq lidlar (M0 ≥ 60%)', idle: 'Boshlamaganlar', soon: 'Tugayotgan (7 kun)', expired: 'Muddati tugagan'
  }
  const KIND = {
    payment_user: 'Toʻlov tasdigʻi', expiry_3d: 'Obuna tugashiga 3 kun', expiry_0d: 'Obuna tugadi',
    welcome: 'Telegram ulandi', reminder: 'Eslatma'
  }
  const JOB = {
    admin_digest_daily: ['Kunlik hisobot adminlarga', 'Har kuni 09:00 (Toshkent)'],
    outreach_hourly: ['Murojaat kartalari', 'Har soat, 11:20–01:20 (Toshkent)'],
    tg_reminders_daily: ['Obuna muddati: Telegram eslatmasi', 'Har kuni 10:07 (Toshkent)'],
    mail_reminders_daily: ['Obuna muddati: email', 'Har kuni 10:12 (Toshkent)'],
    tg_flush_retry: ['Telegram navbatini qayta yuborish', 'Har 10 daqiqada (texnik)'],
    mail_flush_retry: ['Email navbatini qayta yuborish', 'Har 15 daqiqada (texnik)']
  }
  const REPLY = {
    price: 'Narx', plan: 'Tarif tushunarsiz', bug: 'Texnik xato', later: 'Keyinroq', no: 'Kerak emas', time: 'Vaqt yoʻq',
    hard: 'Tushunarsiz joy', cont: 'Davom etaman', trust: 'Ishonch', new: 'Endi qiziqyapti', choose: 'Dastur tanlayapti',
    docs: 'Hujjat tayyorlayapti', other: 'Boshqa', card: 'Karta yoki SMS', mind: 'Fikridan qaytdi'
  }
  const TPL = {
    all: { kind: 'marketing', channel: 'email', subject: 'Kompas Labda yangilik',
      body: 'Salom, {ism}!\n\n[Bir jumla: nima oʻzgardi va kimga foydali.]\nBatafsil: https://www.kompaslab.uz/\n\nXat qisqa, chunki uzun xatni oʻzimiz ham oxirigacha oʻqimaymiz.' },
    paid: { kind: 'service', channel: 'email', subject: 'Dasturingiz qayerda turibdi?',
      body: 'Salom, {ism}!\n\nObunangiz faol, ochilgan modullar kabinetingizda turibdi. Qaysi darsda toʻxtaganingiz u yerda belgilangan, davom etish uchun bitta tugmani bosasiz.\nhttps://www.kompaslab.uz/dashboard.html\n\nBiror dars tushunarsiz boʻlsa, botga yozing: https://t.me/yordam_klab_bot' },
    free: { kind: 'marketing', channel: 'email', subject: 'M0 dan keyingi qadam',
      body: 'Salom, {ism}!\n\nMaʼlumot koʻp, lekin aniq muddat va reja boʻlmasa, ariza tayyorlash choʻzilib ketadi. M0 bepul: oxirida sizning muddatingiz va tayyorgarlik darajangiz boʻyicha bosqichma-bosqich reja chiqadi. M0 ni tugatgan boʻlsangiz, rejaning I bosqichi "1 ta bosqich" tarifi bilan ochiladi.\n\nKabinet: https://www.kompaslab.uz/dashboard.html\nNarxlar: https://www.kompaslab.uz/narxlar.html\n\nBepul M0 ni ochmaslik choyxonaga kirib, faqat suv ichib chiqqanday gap.' },
    hot: { kind: 'marketing', channel: 'email', subject: 'Rejangizga oxirgi qadam qoldi',
      body: 'Salom, {ism}!\n\nM0 ning katta qismini oʻtgansiz. Yakun sahifasida tayyorgarlik darajangiz, ariza kalendaringiz va I bosqich darslari turibdi.\nYakun sahifasi sizni anchadan beri kutyapti, xafa boʻlmasin.\n\nKeyingi qadam uchun "1 ta bosqich" tarifi yetadi: u 30 kunga I bosqich modullarini ochadi.\nKabinet: https://www.kompaslab.uz/dashboard.html\nNarxlar: https://www.kompaslab.uz/narxlar.html' },
    idle: { kind: 'marketing', channel: 'email', subject: 'Qayerdan boshlaysiz?',
      body: 'Salom, {ism}!\n\nHisob ochgansiz, lekin hali birorta dasturni boshlamagansiz. Qaysi biri sizga mos ekanini bilmasangiz, M0 dan boshlang: u bepul, natijada keyingi qadamingiz chiqadi.\nhttps://www.kompaslab.uz/dashboard.html\n\nBoshlash uchun dushanbani kutmang, bugungi kun ham yomon emas.' },
    soon: { kind: 'service', channel: 'email', subject: 'Obunangiz muddati tugayapti',
      body: 'Salom, {ism}!\n\nObunangiz 7 kun ichida tugaydi, aniq sana kabinetingizda yozilgan. Muddat tugagach ochilgan modullar yopiladi, javoblaringiz esa hisobingizda saqlanib qoladi.\n\n"1 ta bosqich" tarifida yangi toʻlov navbatdagi bosqichni ochadi va toʻlov kunidan 30 kun hisoblanadi. Eski muddatdan qolgan kunlar qoʻshilmaydi, shuning uchun toʻlovni muddat tugagan kuni qilsangiz, bir kun ham yoʻqotmaysiz.\nhttps://www.kompaslab.uz/dashboard.html' },
    expired: { kind: 'marketing', channel: 'email', subject: 'Javoblaringiz joyida turibdi',
      body: 'Salom, {ism}!\n\nObunangiz muddati tugadi va modullar yopildi. Yozgan javoblaringiz hisobingizda saqlanib turibdi: qayta ochsangiz, toʻxtagan joyingizdan davom etasiz.\nQayta ochish: https://www.kompaslab.uz/narxlar.html\n\nHozir kerak boʻlmasa, hech narsa qilishingiz shart emas.' },
    no_tg: { kind: 'service', channel: 'email', subject: 'Kompas Lab xabarlari Telegramda',
      body: 'Salom, {ism}!\n\nKompas Lab hisobingizni Telegram botga ulasangiz, toʻlov, obuna muddati va savollaringizga javob shu yerga keladi. Ulash bir daqiqa oladi: kabinetdagi "Telegramni ulash" tugmasi.\nhttps://www.kompaslab.uz/dashboard.html\n\nUlamasangiz ham hammasi saytda ishlayveradi.' },
    m0_stalled: { kind: 'marketing', channel: 'both', subject: 'M0 siz toʻxtagan joyda turibdi',
      body: 'Salom, {ism}!\n\nM0 ni boshlagansiz, keyingi qadam siz toʻxtagan joyda ochiq turibdi. Kabinetdan davom etasiz:\nhttps://www.kompaslab.uz/dashboard.html\n\nQaysi joy qiyin boʻlgan boʻlsa, shu xabarga javob yozing.' },
    reg_no_m0: { kind: 'marketing', channel: 'both', subject: 'Qayerdan boshlaysiz?',
      body: 'Salom, {ism}!\n\nKompas Labda hisob ochgansiz. M0 bepul: 4 qadamda muddat, yoʻl, tayyorgarlik va budjetingiz boʻyicha reja chiqadi.\nhttps://www.kompaslab.uz/dashboard.html' }
  }
  let tab = 'queue', built = false, cache = {}
  const rpc = async (fn, args) => {
    const { data, error } = await supabase.rpc(fn, args || {})
    if (error) throw new Error(error.message)
    return data
  }
  const fn = async (body) => {
    const { data, error } = await supabase.functions.invoke('admin-msg', { body })
    if (error) {
      let m = error.message
      try { const j = await error.context.json(); m = j.error || m } catch (e) {}
      throw new Error(m)
    }
    return data
  }
  const dt = (s) => {
    if (!s) return '—'
    const d = new Date(s)
    return d.toLocaleString('uz-UZ', { timeZone: 'Asia/Tashkent', day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })
  }
  const ago = (s) => {
    if (!s) return ''
    const h = (Date.now() - new Date(s).getTime()) / 36e5
    return h < 1 ? Math.max(1, Math.round(h * 60)) + ' daq oldin' : h < 48 ? Math.round(h) + ' soat oldin' : Math.round(h / 24) + ' kun oldin'
  }
  const who = (r) => `<button class="lnk-user" onclick="viewStudent('${esc(r.user_id)}','${esc((r.name || '').replace(/'/g, ''))}')"><span class="snm">${esc(r.name || '—')}</span>${r.email ? `<span class="sem">${esc(r.email)}</span>` : ''}</button>`
  const tgTag = (r) => r.tg ? `<span class="tag tgr">Telegram${r.tg_user ? ' @' + esc(r.tg_user) : ''}</span>` : '<span class="tag tg">Telegram yoʻq</span>'
  const stTag = (s) => ({
    sent: '<span class="tag tgr">Yetdi</span>', manual: '<span class="tag tgr">Qoʻlda</span>', failed: '<span class="tag trd">Xato</span>',
    skipped: '<span class="tag tg">Oʻtkazildi</span>', queued: '<span class="tag tgd">Navbatda</span>', carded: '<span class="tag tgd">Kutyapti</span>',
    new: '<span class="tag tgd">Yangi</span>', draft: '<span class="tag tgd">Qoralama</span>', sending: '<span class="tag tgd">Ketmoqda</span>',
    cancelled: '<span class="tag tg">Bekor</span>'
  })[s] || `<span class="tag tg">${esc(s || '—')}</span>`
  const err = (e) => `<div class="ms-err">Xatolik: ${esc(e.message || e)}</div>`

  function css() {
    if ($('ms-css')) return
    const st = document.createElement('style'); st.id = 'ms-css'
    st.textContent = `
.ms-kpi{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;margin-bottom:14px}
.ms-kpi div{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:12px 14px}
.ms-kpi b{display:block;font-size:22px;font-family:'JetBrains Mono','IBM Plex Sans',monospace}
.ms-kpi span{font-size:11.5px;color:var(--muted)}
.ms-kpi .hot{border-color:var(--accent2,#c4622d)}
.ms-tabs{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}
.ms-tabs button{border:1px solid var(--border);background:var(--surface);color:var(--text);font:600 13px 'Outfit','IBM Plex Sans',sans-serif;border-radius:99px;padding:7px 14px;cursor:pointer}
.ms-tabs button.on{background:var(--accent);border-color:var(--accent);color:#fff}
.ms-tabs button b{margin-left:4px;opacity:.75}
.ms-note{font-size:12.5px;color:var(--muted);line-height:1.55;padding:0 20px 14px}
.ms-note summary{cursor:pointer;font-weight:700}
.ms-err{color:var(--red);padding:16px 20px;font-size:13px}
.ms-card{border:1px solid var(--border);border-radius:12px;padding:14px 16px;margin:0 20px 12px;background:var(--surface)}
.ms-card h4{margin:0 0 4px;font-size:14px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.ms-meta{font-size:12px;color:var(--muted);margin-bottom:8px}
.ms-var{white-space:pre-wrap;font-size:13px;line-height:1.5;background:var(--bg);border-radius:9px;padding:10px 12px;margin:6px 0}
.ms-var small{display:block;color:var(--muted);margin-top:6px}
.ms-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.ms-f{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;padding:0 20px}
.ms-f label{display:block;font-size:12px;font-weight:700;color:var(--muted);margin-bottom:4px}
.ms-f input,.ms-f select,.ms-f textarea{width:100%;padding:8px 10px;border:1px solid var(--border);border-radius:9px;font:13px 'Outfit','IBM Plex Sans',sans-serif;background:var(--surface);color:var(--text);box-sizing:border-box}
.ms-f textarea{min-height:150px;resize:vertical;line-height:1.5}
.ms-f .w2{grid-column:span 2}.ms-f .w4{grid-column:1/-1}
.ms-prev{margin:12px 20px;font-size:13px}
.ms-prev .ok{color:var(--green)}.ms-prev .no{color:var(--muted)}
.ms-txt{max-width:420px;white-space:pre-wrap;font-size:12px;line-height:1.45;max-height:4.4em;overflow:hidden}
.ms-txt.open{max-height:none}
@media(max-width:760px){.ms-kpi{grid-template-columns:repeat(3,minmax(0,1fr))}.ms-f{grid-template-columns:1fr 1fr}.ms-f .w2{grid-column:1/-1}.ms-card{margin:0 12px 12px}}`
    document.head.appendChild(st)
  }

  function build() {
    css()
    $('sec-announce').innerHTML = `
      <div class="ms-kpi" id="msKpi"></div>
      <div class="ms-tabs" id="msTabs" role="tablist"></div>
      <div class="card"><div id="msBody"><div class="ms-note" style="padding:20px">Yuklanmoqda…</div></div></div>`
    built = true
  }

  async function kpi() {
    try {
      const [o, s] = await Promise.all([rpc('kompas_admin_msg_overview'), fn({ action: 'status' }).catch(() => null)])
      cache.ov = o; cache.st = s
      const pill = $('pMsg'); if (pill) pill.textContent = (o.cards || 0) + (o.checkouts7 || 0)
      $('msKpi').innerHTML = [
        [o.checkouts7, 'Toʻlovni boshlagan, toʻlamagan (7 kun)', o.checkouts7 > 0],
        [o.cards, 'Karta qaroringizni kutyapti', o.cards > 0],
        [o.tg + ' / ' + o.students, 'Telegram ulagan talabalar'],
        [o.email_ok, 'Emaili tasdiqlangan'],
        [o.consent, 'Marketing xatiga rozilik'],
        [s ? (s.email ? 'Ulangan' : 'Yoʻq') : '?', 'Email (Resend kaliti)', s && !s.email]
      ].map(([v, t, hot]) => `<div class="${hot ? 'hot' : ''}"><b>${esc(v)}</b><span>${esc(t)}</span></div>`).join('')
      tabs()
    } catch (e) { $('msKpi').innerHTML = err(e) }
  }

  function tabs() {
    const o = cache.ov || {}
    const T = [['queue', 'Navbat', o.cards], ['checkouts', 'Toʻlovni boshlaganlar', o.checkouts7], ['send', 'Yuborish'],
      ['history', 'Tarix'], ['bot', 'Bot sozlamalari'], ['blocked', 'Bloklanganlar', o.blocked]]
    $('msTabs').innerHTML = T.map(([k, t, n]) => `<button role="tab" class="${tab === k ? 'on' : ''}" onclick="MS.go('${k}')">${t}${n ? `<b>${n}</b>` : ''}</button>`).join('')
  }

  function go(k) { tab = k; tabs(); render() }
  async function render() {
    const b = $('msBody'); b.innerHTML = '<div class="ms-note" style="padding:20px">Yuklanmoqda…</div>'
    try {
      if (tab === 'queue') await queue(b)
      else if (tab === 'checkouts') await checkouts(b)
      else if (tab === 'send') await send(b)
      else if (tab === 'history') await history(b)
      else if (tab === 'bot') await bot(b)
      else if (tab === 'blocked') await blocked(b)
    } catch (e) { b.innerHTML = err(e) }
  }

  // ── Navbat ──
  async function queue(b) {
    const rows = await rpc('kompas_admin_outreach', { p_status: 'open' })
    cache.q = rows
    const head = `<div class="ch"><h2>Murojaat navbati</h2><button class="btn bs bsm" onclick="MS.go('queue')">🔄 Yangilash</button></div>
      <details class="ms-note"><summary>ⓘ Qanday ishlaydi</summary>
      <p>Tizim har soatda nomzod topadi: toʻlov sahifasida qolgan, toʻlovi oʻtmagan, M0 ni tugatgan, M0 da toʻxtagan, roʻyxatdan oʻtib M0 ochmagan. Har biriga A va B matn tayyorlanadi. Siz tanlaysiz, keyin xabar ketadi.</p>
      <p>Telegram ulangan boʻlsa, xabar talabalar botidan ketadi va talaba tugma bilan javob beradi. Ulanmagan boʻlsa, matnni nusxalab telefon raqami orqali oʻzingiz yozasiz va "Qoʻlda yubordim" ni bosasiz: tarixda shunday qoladi.</p>
      <p>Bir odamga haftada bittadan koʻp murojaat chiqmaydi. "Kerak emas" deganlarga boshqa karta chiqmaydi. Shu kartalar Telegramdagi admin botga ham keladi: qaysi joyda bossangiz ham bir marta hal boʻladi.</p></details>`
    if (!rows.length) { b.innerHTML = head + '<div class="ms-note">Hozir qaror kutayotgan karta yoʻq.</div>'; return }
    b.innerHTML = head + rows.map((r) => {
      const v = r.variants || []
      return `<div class="ms-card" id="msq${r.id}">
        <h4>${esc(SEG[r.segment] || r.segment)} ${stTag(r.status)} ${tgTag(r)}</h4>
        <div class="ms-meta">${who(r)} ${esc([r.ctx && r.ctx.lab_title, r.ctx && r.ctx.detail].filter(Boolean).join(' · '))} · ${esc(ago(r.created_at))}${r.phone ? ' · tel ' + esc(r.phone) : ''}</div>
        ${v.map((x, i) => `<div class="ms-var"><b>${'AB'[i]})</b> ${esc(x.t)}${x.kb && x.kb.length ? `<small>Tugmalar: ${x.kb.map((k) => esc(k[0])).join(' · ')}</small>` : ''}</div>`).join('')}
        <div class="ms-act">
          ${r.tg ? v.map((x, i) => `<button class="btn bp bsm" onclick="MS.qsend(${r.id},${i})">${'AB'[i]} matnni yuborish</button>`).join('')
                 : v.map((x, i) => `<button class="btn bs bsm" onclick="MS.qcopy(${r.id},${i})">${'AB'[i]} matnni nusxalash</button>`).join('') + `<button class="btn bp bsm" onclick="MS.qmark(${r.id},'manual')">Qoʻlda yubordim</button>`}
          <button class="btn bs bsm" onclick="MS.qmark(${r.id},'skip')">Oʻtkazib yuborish</button>
        </div></div>`
    }).join('')
  }
  async function qsend(id, i) {
    const r = (cache.q || []).find((x) => x.id === id)
    if (!confirm(`${r ? r.name : 'Talaba'}ga ${'AB'[i]} matn Telegramda yuborilsinmi?`)) return
    try {
      const res = await fn({ action: 'outreach_send', id, i })
      if (!res.ok) throw new Error(res.error)
      toast('Yuborildi'); kpi(); render()
    } catch (e) { toast('Yuborilmadi: ' + e.message) }
  }
  async function qcopy(id, i) {
    const r = (cache.q || []).find((x) => x.id === id)
    const t = r && r.variants[i] ? r.variants[i].t : ''
    const txt = window.KAlifbo && KAlifbo.conv ? KAlifbo.conv(t) : t
    try { await navigator.clipboard.writeText(txt); toast('Nusxa olindi') } catch (e) { prompt('Matn:', txt) }
  }
  async function qmark(id, act) {
    if (act === 'manual' && !confirm('Matnni oʻzingiz yubordingizmi? Tarixga "qoʻlda" deb yoziladi.')) return
    try { await rpc('kompas_admin_outreach_mark', { p_id: id, p_act: act }); toast(act === 'skip' ? 'Oʻtkazildi' : 'Belgilandi'); kpi(); render() }
    catch (e) { toast('Xatolik: ' + e.message) }
  }

  // ── Toʻlovni boshlaganlar ──
  async function checkouts(b) {
    const rows = await rpc('kompas_admin_checkouts', { p_days: 60 })
    const PL = { monthly: '1 ta bosqich', '6m': 'Toʻliq dastur' }
    b.innerHTML = `<div class="ch"><h2>Toʻlovni boshlaganlar</h2><button class="btn bs bsm" onclick="MS.go('checkouts')">🔄 Yangilash</button></div>
      <details class="ms-note"><summary>ⓘ Bu roʻyxat nima</summary>
      <p>Toʻlov sahifasini (tolov.html) ochgan foydalanuvchilar, oxirgi 60 kun. Manba: <code>conversion_events.checkout_started</code>. Test hisoblari (admin, shbokijon@gmail.com, kompaslab.uz@gmail.com) kirmaydi.</p>
      <p>"Buyurtma yoʻq" degani Click ga oʻtilmagan: odam tarif yoki rozilik bosqichida toʻxtagan. 2 soatdan keyin ularga "Toʻlov sahifasida qolgan" kartasi chiqadi.</p></details>
      <div class="tbl-scroll"><table class="tbl"><thead><tr><th>Talaba</th><th>Qachon</th><th>Dastur va tarif</th><th>Buyurtma</th><th>Aloqa</th><th>Murojaat</th></tr></thead><tbody>
      ${rows.length ? rows.map((r) => `<tr>
        <td>${who(r)}</td><td>${esc(dt(r.at))}<br><span class="sem" style="font-size:11px;color:var(--muted)">${esc(ago(r.at))}</span></td>
        <td>${esc(r.title || r.lab)}<br><span style="font-size:11px;color:var(--muted)">${esc(PL[r.plan] || r.plan || '')}</span></td>
        <td>${r.paid ? '<span class="tag tgr">Toʻlangan</span>' : r.order ? `${esc(r.order.ref)} ${stTag(r.order.status)}` : '<span class="tag tgd">Buyurtma yoʻq</span>'}</td>
        <td>${tgTag(r)}${r.phone ? `<br><span style="font-size:11px">${esc(r.phone)}</span>` : ''}</td>
        <td>${r.outreach ? stTag(r.outreach.status) + (r.outreach.reply ? ' · ' + esc(REPLY[r.outreach.reply] || r.outreach.reply) : '') : '<span style="font-size:11px;color:var(--muted)">hali yoʻq</span>'}</td></tr>`).join('')
        : '<tr><td colspan="6" style="padding:16px">Hali yoʻq.</td></tr>'}
      </tbody></table></div>`
  }

  // ── Yuborish ──
  async function send(b) {
    const labs = ((await supabase.from('courses').select('slug,title,status').eq('status', 'active')).data || []).filter((c) => c.slug !== 'test-lab')
    const o = (k) => `<option value="${k}">${SEG[k]}</option>`
    const segOpts = `<optgroup label="Foydalanuvchilar filtri">${['all', 'paid', 'free', 'hot', 'idle', 'soon', 'expired'].map(o).join('')}</optgroup>`
      + `<optgroup label="Voronka">${['reg_no_m0', 'm0_stalled', 'm0_done', 'checkout_left', 'no_tg'].map(o).join('')}</optgroup>`
      + labs.map((c) => `<option value="lab:${esc(c.slug)}">M0 ochganlar: ${esc(c.title || c.slug)}</option>`).join('')
    b.innerHTML = `<div class="ch"><h2>Xabar yuborish</h2></div>
      <details class="ms-note"><summary>ⓘ Qoidalar</summary>
      <p><b>Xizmat xabari</b>: hisob, toʻlov, Telegram ulash kabi xabar. Telegram ulanganlarga va emaili tasdiqlanganlarga ketadi. Sotuv matni yozilmaydi.</p>
      <p><b>Marketing</b>: dastur, M0 ga qaytish, taklif. Email faqat rozilik belgisini qoʻyganlarga (20.11 qarori). Bir odamga haftada bittadan koʻp emas, bir segment xabari 14 kunda bir marta, "Kerak emas" deganlarga yoʻq.</p>
      <p>Avval "Faqat oʻzimga" bilan sinab koʻring. <code>{ism}</code> oʻrniga talabaning ismi qoʻyiladi, ism boʻlmasa olib tashlanadi. Matnni amaldagi yoki yangi alifboda yozish mumkin: yuborishda yangi alifboga oʻtadi.</p></details>
      <div class="ms-f">
        <div><label for="msKind">Turi</label><select id="msKind" onchange="MS.prev()"><option value="service">Xizmat xabari</option><option value="marketing">Marketing</option></select></div>
        <div class="w2"><label for="msSeg">Kimga</label><select id="msSeg" onchange="MS.tpl();MS.prev()">${segOpts}</select></div>
        <div><label for="msCh">Kanal</label><select id="msCh" onchange="MS.prev()"><option value="both">Telegram, boʻlmasa email</option><option value="telegram">Faqat Telegram</option><option value="email">Faqat email</option></select></div>
        <div class="w4"><label for="msSub">Email mavzusi</label><input id="msSub" maxlength="120" placeholder="Masalan: Kompas Lab xabarlari Telegramda"></div>
        <div class="w4"><label for="msBodyT">Matn</label><textarea id="msBodyT" maxlength="3500" placeholder="Salom, {ism}!"></textarea></div>
      </div>
      <div class="ms-act" style="padding:0 20px">
        <button class="btn bs" onclick="MS.tpl(true)">Andozani qoʻyish</button>
        <button class="btn bs" onclick="MS.prev()">Kimga ketishini koʻrish</button>
        <button class="btn bs" onclick="MS.go2(true)">Faqat oʻzimga sinov</button>
        <button class="btn bp" onclick="MS.go2(false)">Yuborish</button>
      </div>
      <div class="ms-prev" id="msPrev"></div>
      <div class="ch" style="border-top:1px solid var(--border)"><h2>Yuborilgan eʼlonlar</h2></div>
      <div id="msBc"></div>`
    if (preSeg && $('msSeg').querySelector(`option[value="${preSeg}"]`)) { $('msSeg').value = preSeg; preSeg = null; tpl(true) } else tpl()
    prev(); bcList()
  }
  function tpl(force) {
    const t = TPL[$('msSeg').value]
    if (!t) return
    if (force || !$('msBodyT').value.trim()) {
      const cv = (x) => (window.KAlifbo && KAlifbo.conv ? KAlifbo.conv(x) : x)
      $('msKind').value = t.kind; $('msCh').value = t.channel; $('msSub').value = cv(t.subject); $('msBodyT').value = cv(t.body)
    }
  }
  async function prev() {
    const p = $('msPrev'); if (!p) return
    p.textContent = 'Hisoblanmoqda…'
    try {
      const rows = await rpc('kompas_admin_segment', { p_segment: $('msSeg').value, p_channel: $('msCh').value, p_kind: $('msKind').value })
      cache.prev = rows
      const ok = rows.filter((r) => !r.skip), tgN = ok.filter((r) => r.channel === 'telegram').length
      p.innerHTML = `<b>${ok.length}</b> kishiga ketadi (Telegram ${tgN}, email ${ok.length - tgN}), <b>${rows.length - ok.length}</b> tasi oʻtkaziladi.
        <details style="margin-top:6px"><summary>Roʻyxat</summary><div class="tbl-scroll"><table class="tbl"><tbody>
        ${rows.map((r) => `<tr><td>${esc(r.name)}</td><td>${r.skip ? `<span class="no">${esc(r.skip)}</span>` : `<span class="ok">${r.channel === 'telegram' ? 'Telegram' : 'Email'}</span>`}</td></tr>`).join('') || '<tr><td>Bu segmentda hech kim yoʻq.</td></tr>'}
        </tbody></table></div></details>`
    } catch (e) { p.innerHTML = err(e) }
  }
  async function go2(test) {
    const body = $('msBodyT').value.trim(), sub = $('msSub').value.trim(), ch = $('msCh').value, kind = $('msKind').value, seg = $('msSeg').value
    if (!body) return toast('Matn boʻsh')
    if (ch !== 'telegram' && !sub) return toast('Email mavzusini yozing')
    if (cache.st && !cache.st.email && ch === 'email') return toast('Email ulanmagan: Supabase secrets ga RESEND_API_KEY kerak')
    if (!test) {
      const n = (cache.prev || []).filter((r) => !r.skip).length
      if (!n) return toast('Bu sozlamada hech kimga ketmaydi')
      if (!confirm(`${n} kishiga yuborilsinmi? Qaytarib boʻlmaydi.\n\nKimga: ${SEG[seg] || seg}\nTuri: ${kind === 'service' ? 'xizmat xabari' : 'marketing'}`)) return
    }
    try {
      const id = await rpc('kompas_admin_broadcast_create', { p_kind: kind, p_segment: seg, p_channel: ch, p_subject: sub, p_body: body, p_test_only: !!test })
      const r = await fn({ action: 'broadcast_send', id })
      if (!r.ok) throw new Error(r.error)
      toast(`Yetdi: ${r.sent}, xato: ${r.failed}`); bcList(); prev(); kpi()
    } catch (e) { toast('Xatolik: ' + e.message) }
  }
  async function bcList() {
    const el = $('msBc'); if (!el) return
    try {
      const rows = await rpc('kompas_admin_broadcasts', { p_limit: 30 })
      el.innerHTML = `<div class="tbl-scroll"><table class="tbl"><thead><tr><th>Qachon</th><th>Kimga</th><th>Kanal</th><th>Matn</th><th>Natija</th></tr></thead><tbody>
        ${rows.length ? rows.map((r) => `<tr><td>${esc(dt(r.sent_at || r.created_at))}${r.test_only ? '<br><span class="tag tg">sinov</span>' : ''}</td>
          <td>${esc(SEG[r.segment] || r.segment)}<br><span style="font-size:11px;color:var(--muted)">${r.kind === 'service' ? 'xizmat' : 'marketing'}</span></td>
          <td>${esc(r.channel)}</td><td><div class="ms-txt" onclick="this.classList.toggle('open')">${esc((r.subject ? r.subject + '\n' : '') + r.body)}</div></td>
          <td>${stTag(r.status)} ${r.sent} yetdi${r.failed ? ', ' + r.failed + ' xato' : ''}${r.skipped ? ', ' + r.skipped + ' oʻtkazildi' : ''}</td></tr>`).join('')
          : '<tr><td colspan="5" style="padding:16px">Hali yoʻq.</td></tr>'}</tbody></table></div>`
    } catch (e) { el.innerHTML = err(e) }
  }

  // ── Tarix ──
  async function history(b) {
    const rows = await rpc('kompas_admin_msg_history', { p_days: 60 })
    const SRC = { outreach: 'Murojaat', tg_outbox: 'Bot', broadcast: 'Eʼlon', mail: 'Email' }
    b.innerHTML = `<div class="ch"><h2>Xabarlar tarixi</h2><span style="display:flex;gap:8px">
        <input class="srch" id="msHq" placeholder="🔍 Ism..." oninput="MS.hf()" autocomplete="off"><button class="btn bs bsm" onclick="MS.go('history')">🔄</button></span></div>
      <details class="ms-note"><summary>ⓘ Nima kiradi</summary><p>Oxirgi 60 kun: murojaat kartalari (yuborilgan, qoʻlda, xato), talabalar botidan ketgan toʻlov va muddat xabarlari, eʼlonlar va emaillar. Admin botiga ketgan hisobotlar kirmaydi. "Javob" ustunida talaba bosgan tugma.</p></details>
      <div class="tbl-scroll"><table class="tbl"><thead><tr><th>Qachon</th><th>Kimga</th><th>Nima</th><th>Kanal</th><th>Matn</th><th>Holat</th><th>Javob</th></tr></thead><tbody id="msHr">
      ${rows.length ? rows.map((r) => `<tr data-n="${esc((r.name || '').toLowerCase())}"><td>${esc(dt(r.at))}</td><td>${r.user_id ? who(r) : esc(r.name || '—')}</td>
        <td>${esc(SRC[r.src] || r.src)}<br><span style="font-size:11px;color:var(--muted)">${esc(SEG[r.what] || KIND[r.what] || r.what || '')}</span></td>
        <td>${esc(r.channel)}</td><td><div class="ms-txt" onclick="this.classList.toggle('open')">${esc(r.text || '')}</div></td>
        <td>${stTag(r.status)}${r.error && r.status !== 'sent' ? `<br><span style="font-size:11px;color:var(--muted)">${esc(r.error)}</span>` : ''}</td>
        <td>${r.reply ? esc(REPLY[r.reply] || r.reply) : ''}</td></tr>`).join('')
        : '<tr><td colspan="7" style="padding:16px">Hali yoʻq.</td></tr>'}</tbody></table></div>`
  }
  function hf() {
    const q = ($('msHq').value || '').toLowerCase()
    document.querySelectorAll('#msHr tr[data-n]').forEach((tr) => { tr.style.display = !q || tr.dataset.n.includes(q) ? '' : 'none' })
  }

  // ── Bot sozlamalari ──
  async function bot(b) {
    const [jobs, adm] = await Promise.all([rpc('kompas_admin_bot_jobs'), rpc('kompas_admin_tg_admins')])
    const st = cache.st
    b.innerHTML = `<div class="ch"><h2>Kanallar</h2></div>
      <div class="ms-note">
        Talabalar boti <b>@yordam_klab_bot</b>: ${st ? (st.telegram ? 'ulangan' : 'token yoʻq') : 'tekshirib boʻlmadi'}.
        Email: ${st ? (st.email ? `ulangan, joʻnatuvchi ${esc(st.from)}` : '<b>ulanmagan</b>: Supabase → Edge Functions → Secrets ga <code>RESEND_API_KEY</code> kiriting (Resend da mail.kompaslab.uz domeni tasdiqlangan boʻlishi kerak)') : 'tekshirib boʻlmadi'}.
      </div>
      <div class="ch" style="border-top:1px solid var(--border)"><h2>Avtomatik ishlar</h2></div>
      <details class="ms-note"><summary>ⓘ Oʻchirsa nima boʻladi</summary><p>Ish oʻchirilsa, shu xabarlar navbatga tushmaydi. Toʻlov tasdigʻi (Telegram va email) trigger bilan ketadi, bu yerdan oʻchmaydi: u tranzaksion xabar. Texnik ishlar (qayta yuborish) faqat koʻrinadi.</p></details>
      <div class="tbl-scroll"><table class="tbl"><thead><tr><th>Ish</th><th>Jadval</th><th>Oxirgi ishga tushish</th><th>Holat</th><th></th></tr></thead><tbody>
      ${jobs.map((j) => { const m = JOB[j.job] || [j.job, j.schedule]; const tech = /flush/.test(j.job); return `<tr><td><b>${esc(m[0])}</b><br><code style="font-size:11px;color:var(--muted)">${esc(j.job)}</code></td>
        <td>${esc(m[1])}</td><td>${esc(dt(j.last_at))} ${j.last_status ? (j.last_status === 'succeeded' ? '<span class="tag tgr">OK</span>' : `<span class="tag trd">${esc(j.last_status)}</span>`) : ''}</td>
        <td>${j.active ? '<span class="tag tgr">Yoqilgan</span>' : '<span class="tag tg">Oʻchiq</span>'}</td>
        <td>${tech ? '' : `<button class="btn bs bsm" onclick="MS.job('${esc(j.job)}',${!j.active})">${j.active ? 'Oʻchirish' : 'Yoqish'}</button>`}</td></tr>` }).join('')}
      </tbody></table></div>
      <div class="ch" style="border-top:1px solid var(--border)"><h2>Telegram adminlar</h2></div>
      <details class="ms-note"><summary>ⓘ Yangi admin qanday qoʻshiladi</summary><p>Yangi admin talabalar botiga (@yordam_klab_bot) oddiy matn yozadi. Xabar sizga "yordam soʻrovi" boʻlib keladi, undagi chat raqamini shu yerga kiriting. Karta, yordam soʻrovi, toʻlov va kunlik hisobot har faol adminga boradi. Asoschi hisobi oʻchirilmaydi.</p></details>
      <div class="tbl-scroll"><table class="tbl"><thead><tr><th>Nomi</th><th>Chat raqami</th><th>Qoʻshilgan</th><th>Holat</th><th></th></tr></thead><tbody>
      ${adm.map((a) => `<tr><td>${esc(a.label)}${a.owner ? ' <span class="tag tg">asoschi</span>' : ''}</td><td><code>${esc(a.chat_id)}</code></td><td>${esc(dt(a.added_at))}</td>
        <td>${a.active ? '<span class="tag tgr">Faol</span>' : '<span class="tag tg">Oʻchiq</span>'}</td>
        <td>${a.owner ? '' : `<button class="btn bs bsm" onclick="MS.adm('${esc(a.chat_id)}','${esc(a.label)}',${!a.active})">${a.active ? 'Oʻchirish' : 'Yoqish'}</button>`}</td></tr>`).join('')}
      </tbody></table></div>
      <div class="ms-f" style="padding:12px 20px 20px">
        <div><label for="msAc">Chat raqami</label><input id="msAc" inputmode="numeric" placeholder="123456789"></div>
        <div class="w2"><label for="msAl">Nomi</label><input id="msAl" maxlength="60" placeholder="masalan, Ibrohim"></div>
        <div style="align-self:end"><button class="btn bp" onclick="MS.adm($('msAc').value,$('msAl').value,true)">Qoʻshish</button></div>
      </div>`
  }
  async function job(name, on) {
    if (!confirm(`"${(JOB[name] || [name])[0]}" ${on ? 'yoqilsinmi' : 'oʻchirilsinmi'}?`)) return
    try { await rpc('kompas_admin_bot_job_set', { p_job: name, p_active: on }); toast('Saqlandi'); render() } catch (e) { toast('Xatolik: ' + e.message) }
  }
  async function adm(chat, label, on) {
    const c = String(chat || '').trim()
    if (!/^\d{5,15}$/.test(c)) return toast('Chat raqami notoʻgʻri')
    try { await rpc('kompas_admin_tg_admin_set', { p_chat: +c, p_label: label || '', p_active: on }); toast('Saqlandi'); render() } catch (e) { toast('Xatolik: ' + e.message) }
  }

  // ── Bloklanganlar ──
  async function blocked(b) {
    const rows = await rpc('kompas_admin_msg_blocked')
    b.innerHTML = `<div class="ch"><h2>Bloklanganlar va oʻchirganlar</h2><button class="btn bs bsm" onclick="MS.go('blocked')">🔄 Yangilash</button></div>
      <details class="ms-note"><summary>ⓘ Bu roʻyxatdagilarga nima ketmaydi</summary>
      <p>Botni bloklagan: Telegramga hech narsa ketmaydi (bot 403 olsa oʻzi belgilaydi). /toxtat bosgan: marketing va eslatma ketmaydi, toʻlov tasdigʻi ketadi. Email xatlarini oʻchirgan: marketing xati ketmaydi. "Kerak emas" degan: murojaat kartasi va marketing chiqmaydi.</p>
      <p>Odam botni qayta ochgan boʻlsa, "Blokni olish" ni bosing.</p></details>
      <div class="tbl-scroll"><table class="tbl"><thead><tr><th>Kim</th><th>Nima</th><th>Qachon</th><th></th></tr></thead><tbody>
      ${rows.length ? rows.map((r) => `<tr><td>${who(r)}${r.tg_user ? ' @' + esc(r.tg_user) : ''}</td><td>${esc(r.what)}</td><td>${esc(dt(r.at))}</td>
        <td>${r.what === 'Botni bloklagan' ? `<button class="btn bs bsm" onclick="MS.unb('${esc(r.user_id)}')">Blokni olish</button>` : ''}</td></tr>`).join('')
        : '<tr><td colspan="4" style="padding:16px">Hozircha hech kim yoʻq.</td></tr>'}</tbody></table></div>`
  }
  async function unb(uid) {
    try { await rpc('kompas_admin_msg_unblock', { p_user: uid, p_what: 'tg' }); toast('Olib tashlandi'); kpi(); render() } catch (e) { toast('Xatolik: ' + e.message) }
  }

  function open() {
    if (!built) build()
    kpi(); render()
  }
  // Menyu belgisi sahifa ochilishida
  setTimeout(() => { supabase.rpc('kompas_admin_msg_overview').then(({ data }) => { const p = $('pMsg'); if (p && data) p.textContent = (data.cards || 0) + (data.checkouts7 || 0) }) }, 1500)

  let preSeg = null
  function preset(t, seg) { tab = t; preSeg = seg || null }

  return { open, preset, go, qsend, qcopy, qmark, tpl, prev, go2, hf, job, adm, unb }
})()
