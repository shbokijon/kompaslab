# Kompas Lab — dastur sahifalari generatori (umumiy qism)
# Ishga tushirish: python3 tools/landing/build.py  (repo ildizidan)
import re, json, html as H
from pathlib import Path
from labs_data import ON_SALE

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BASE_CSS = (HERE / "base.css").read_text(encoding="utf-8")

EXTRA_CSS = """
.trk-h{margin:26px 0 10px;font-size:16px;font-weight:800;color:var(--accent);}
.tk{display:inline-block;font-size:12.5px;font-weight:700;padding:1px 6px;border-radius:5px;background:var(--accent-lit);color:var(--accent);margin-left:6px;vertical-align:1px;}
.banner{display:flex;gap:12px;align-items:flex-start;border-radius:14px;padding:14px 18px;font-size:16px;margin-bottom:22px;}
.banner.warn{background:var(--gold-lit);border:1px solid #e8d48a;}
.banner.red{background:var(--red-lit);border:1px solid #f3c3bd;}
.banner.green{background:var(--green-lit);border:1px solid #bfe3cd;}
.cmp{width:100%;border-collapse:collapse;background:var(--surface);border:1px solid var(--border);font-size:16px;margin-top:18px;}
.cmp th,.cmp td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--border);vertical-align:top;}
.cmp th{background:var(--accent);color:#fff;font-size:15px;}
.cmp tr:last-child td{border-bottom:none;}
.tblwrap{overflow-x:auto;border-radius:14px;max-width:100%;-webkit-overflow-scrolling:touch;}
.help{background:var(--surface);border:1px solid var(--border);border-left:4px solid var(--red);border-radius:12px;padding:14px 18px;font-size:16px;margin-top:18px;}
.soon{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:24px;max-width:760px;}
.soon p{color:var(--muted);margin-bottom:14px;}
.phases.c4{grid-template-columns:repeat(4,minmax(0,1fr));}
.ab{display:grid;grid-template-columns:1fr auto 1fr;gap:12px;align-items:stretch;margin-bottom:18px;}
.ab-c{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:18px 22px;}
.ab-c.b{border-color:var(--accent);box-shadow:inset 4px 0 0 var(--accent);}
.ab-c small{display:block;font-size:13.5px;font-weight:800;color:var(--accent2);margin-bottom:6px;}
.ab-c p{font-size:16px;line-height:1.55;}
.ab-arrow{display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:800;color:var(--accent);}
.ab-arrow::before{content:"→";}
.honest{margin-top:18px;background:var(--surface);border:1px solid var(--border);border-left:4px solid var(--accent2);border-radius:12px;padding:14px 18px;font-size:16px;color:var(--text);}
@media(max-width:720px){.ab{grid-template-columns:minmax(0,1fr);}.ab-arrow{justify-content:center;transform:rotate(90deg);}}
@media(max-width:1000px){.phases.c4,.phases.c5{grid-template-columns:repeat(2,minmax(0,1fr));}}
@media(max-width:720px){.phases.c4,.phases.c5{grid-template-columns:minmax(0,1fr);}.cmp{min-width:520px;}}
"""

# AI-shablon belgilarini olib tashlaydigan va mobil muammolarni yopadigan qatlam
POLISH_CSS = """
:root{--bg:#f4f3ef;--border:#e2ded3;--surface:#fffefb;--gold:#8a6a10;--gold-lit:#f8f0d6;}
body{background:var(--bg);-webkit-text-size-adjust:100%;}
.nav{background:rgba(244,243,239,.94);}
h1 em,h2 em{font-style:normal;color:inherit;}
h1{letter-spacing:-.5px;}
.label{display:none;}
.badge{font-family:"Outfit","IBM Plex Sans",sans-serif;font-size:15px;letter-spacing:0;}
.fact b,.packet li::before,.mod-n,.mod-c,.mod li .num,.tl-when,.chk,.price,.calc b,.score-n,.tk,.lc-p,.lc-t,.st::before{font-family:"Outfit","IBM Plex Sans",sans-serif;font-variant-numeric:tabular-nums;letter-spacing:0;}
.packet-top small,.phase small,.art small,.plan.main .tag-top{font-family:"Outfit","IBM Plex Sans",sans-serif;letter-spacing:0;text-transform:none;font-size:14px;}
.phase small{color:var(--accent2);font-weight:700;}
.price{font-weight:800;letter-spacing:-.5px;}
.reveal{opacity:1;transform:none;transition:none;}
input,select,textarea{font-size:16px;}
.q select,.mdl input,.mdl select{font-size:16px;min-height:46px;}
.btn{min-height:44px;}
.btn-sm{min-height:40px;}
.nav .btn-p{white-space:nowrap;}
.logo-m{background:none;width:36px;height:36px;}
.logo-m img{width:34px;height:34px;display:block;}
.i3d{width:64px;height:64px;display:block;}
.hero-i{width:76px;height:76px;margin-bottom:10px;}
@media (prefers-reduced-motion: no-preference){
  .float{animation:float 6s ease-in-out infinite;}
  @keyframes float{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-6px) rotate(-3deg)}}
}
.live{display:none;align-items:center;gap:8px;font-size:15px;color:var(--muted);margin-top:12px;}
.live.on{display:flex;}
.live i{width:8px;height:8px;border-radius:50%;background:var(--green);box-shadow:0 0 0 0 rgba(26,122,74,.5);}
@media (prefers-reduced-motion: no-preference){.live i{animation:pulse 2s infinite;}@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(26,122,74,.45)}70%{box-shadow:0 0 0 8px rgba(26,122,74,0)}100%{box-shadow:0 0 0 0 rgba(26,122,74,0)}}}
.method{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:36px;align-items:start;}
.who{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:22px;}
.who h3{font-size:16px;font-weight:800;margin-bottom:10px;}
.who ul{list-style:none;display:grid;gap:8px;}
.who li{font-size:16px;padding-left:18px;position:relative;}
.who li::before{content:"";position:absolute;left:0;top:9px;width:7px;height:7px;border-radius:2px;background:var(--accent2);}
.why-lab{background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:16px 18px;font-size:16px;margin-top:18px;display:flex;gap:14px;align-items:flex-start;}
.why-lab img{width:44px;height:44px;flex-shrink:0;}
.plan .per{min-height:18px;}
.pro-plan{margin-top:18px;background:var(--surface);border:1px dashed var(--border);border-radius:14px;padding:16px 18px;font-size:16px;color:var(--muted);}
.pro-plan .tag-plan{display:inline-block;background:var(--gold-lit);color:var(--gold);font-size:13.5px;font-weight:700;padding:3px 10px;border-radius:99px;margin-right:8px;}
.pro-plan b{color:var(--text);}
.pro-plan p{margin:8px 0 6px;}
.pro-plan ul{margin:0;padding-left:20px;}
.pro-plan li{margin:3px 0;}
.refund{margin-top:18px;background:var(--surface);border:1px solid var(--border);border-left:4px solid var(--accent2);border-radius:12px;padding:14px 18px;font-size:16px;}
footer .wrap > div:last-child{color:rgba(255,255,255,.55);}
@media(max-width:1000px){.method{grid-template-columns:minmax(0,1fr);}}
@media(max-width:720px){
  .logo-t span{display:none;}
  .hero{padding:96px 0 48px;}
  h1{font-size:34px;}
  .lead{font-size:16px;}
  .packet li{font-size:16px;}
  .packet li span{font-size:14px;}
  .mod li small{font-size:15px;}
  .src p,.rules div,.calc div,.fit-col li{font-size:16px;}
  .nav .btn-p{padding:8px 12px;font-size:15px;}
  .cta-row .btn{width:100%;}
}
"""

ICONS = {"Bachelor": "bachelor", "Master": "master", "PhD": "phd", "GKS": "gks", "USA": "usa", "DAAD": "daad", "TT": "tt", "Musofir": "musofir"}

def esc(s):
    return H.escape(s, quote=False)

def attr(s):
    return s.replace('"', "&quot;")

def icon(name, cls="i3d", alt=""):
    return f'<img class="{cls}" src="img/3d/{name}.webp" width="160" height="160" alt="{alt}" loading="lazy" decoding="async">'

KEEP_CAPS = {"I", "II", "III", "IV", "U", "M", "D", "B", "M0", "GKS", "AQSh"}
def smallcase(s):
    s = s.replace(" · ", ", ")
    words = [w if w in KEEP_CAPS else w.lower() for w in s.split(" ")]
    out = " ".join(words)
    return out[:1].upper() + out[1:]

def fmt(n):
    return f"{n:,}".replace(",", "\u00a0")

def nav(lab):
    links = "".join(f'<a href="#{a}">{t}</a>' for a, t in lab["nav"])
    return f'''<nav class="nav">
  <div class="wrap">
    <a href="index.html" class="logo"><div class="logo-m"><img src="img/3d/compass.webp" alt="" width="34" height="34"></div><span class="logo-t">Kompas Lab <span>{lab["short"]}</span></span></a>
    <div class="nav-links">{links}</div>
    <a href="register.html" class="btn btn-p btn-sm" data-kl-start>Boshlash</a>
  </div>
</nav>'''

def hero(lab):
    facts = "".join(f'<span class="fact">{f}</span>' for f in lab["facts"])
    pk = "".join(f"<li><div>{esc(a)}<span>{esc(b)}</span></div></li>" for a, b in lab["packet"])
    banner = ""
    if lab.get("hero_banner"):
        kind, txt = lab["hero_banner"]
        banner = f'<div class="banner {kind}" style="margin-top:4px"><span>{"⚠️" if kind != "green" else "🛡"}</span><span>{txt}</span></div>'
    return f'''<header class="hero">
  <div class="wrap hero-grid">
    <div>
      <div class="crumb"><a href="index.html#labs">Dasturlar</a> / {lab["axis"]} / {lab["name"]}</div>
      {icon(ICONS[lab["key"]], "hero-i float", lab["name"])}
      <h1>{lab["h1"]}</h1>
      <p class="lead">{lab["lead"]}</p>
      {banner}
      <div class="cta-row">
        <a href="#{lab["cta_anchor"]}" class="btn btn-p">{lab["cta_text"]}</a>
        <a href="#dastur" class="btn btn-g">Dasturni koʻrish</a>
      </div>
      <div class="facts">{facts}</div>
      <div class="live" data-live-wl="{lab["slug"]}"><i></i><span></span></div>
    </div>
    <aside class="packet" aria-label="{attr(lab["packet_title"])}">
      <div class="packet-top"><small>{smallcase(lab["packet_kicker"])}</small><strong>{lab["packet_title"]}</strong></div>
      <ol>{pk}</ol>
      <div class="packet-foot">{lab["packet_foot"]}</div>
    </aside>
  </div>
</header>'''

def dark_block(lab):
    d = lab["dark"]
    paras = "".join(f"<p>{p}</p>" for p in d["paras"])
    cards = "".join(f'<div class="model{" bad" if bad else ""}"><b>{esc(t)}</b><span>{esc(s)}</span></div>' for t, s, bad in d["cards"])
    sid = f' id="{lab["dark_id"]}"' if lab.get("dark_id") else ""
    return f'''<section class="dark"{sid}>
  <div class="wrap rule-box">
    <div>
      <h2>{d["title"]}</h2>
      {paras}
    </div>
    <div class="model-list">{cards}</div>
  </div>
</section>'''

HONEST_NOTE = ("<b>Ochiq gap.</b> Kompas Lab yangi platforma: bitiruvchilar natijasi hali yoʻq, shuning uchun sahifada natija raqami ham, sharh ham yoʻq. "
               "Natijangiz faqat sizning yozma roziligingiz bilan eʼlon qilinadi; natijalar bilan birga maqsadga yetmagan holatlar ulushi ham koʻrsatiladi. "
               "Hech bir dastur qabul, stipendiya yoki viza kafolatini bermaydi.")

def ab_strip(lab):
    a = lab.get("point_a")
    if not a:
        return ""
    b = f"{esc(lab['packet_title'])}: {len(lab['packet'])} ta hujjat va jadval, roʻyxati Umumiy sahifada. Hujjatlarni oʻzingiz yozasiz: har biriga tuzilma va baholash mezoni bor."
    return f'''<div class="ab">
      <div class="ab-c"><small>Hozir</small><p>{a}</p></div>
      <div class="ab-arrow" aria-hidden="true"></div>
      <div class="ab-c b"><small>Dastur oxirida</small><p>{b}</p></div>
    </div>'''

def fit(lab):
    y = "".join(f"<li>{x}</li>" for x in lab["fit_yes"])
    n = "".join(f"<li>{x}</li>" for x in lab["fit_no"])
    return f'''<section>
  <div class="wrap">
    <div class="head">
      <h2>Kimga mos va qaysi holatlarda boshqa yoʻl kerak?</h2>
      <p class="sub">Toʻlashdan oldin ochiq yozamiz. Mos kelmasangiz, toʻgʻri dastur yoki keyingi qadamni koʻrsatamiz.</p>
    </div>
    {ab_strip(lab)}
    <div class="fit">
      <div class="fit-col yes"><h3>Mos keladi</h3><ul>{y}</ul></div>
      <div class="fit-col no"><h3>Mos emas</h3><ul>{n}</ul></div>
    </div>
    <p class="honest">{lab.get("honest_note", HONEST_NOTE)}</p>
  </div>
</section>'''

def module_html(m, free_ids=("M0",), show_trek=False, extra_tag=None):
    free = m["id"] in free_ids
    meta = m.get("meta", "")
    core = "Core" in meta
    tags = ('<span class="tag tag-free">Bepul</span>' if free else "") + ('<span class="tag tag-core">Asosiy</span>' if core else "")
    if extra_tag and not free:
        tags += f'<span class="tag tag-core">{extra_tag}</span>'
    info = m.get("info", "")
    art = ""
    mm = re.search(r"(?:Artefakt|Natija):\s*(.*?)(?:\s*Dasturlar tafsiloti.*)?$", info.strip())
    if mm:
        art = mm.group(1).strip().rstrip(".")
    if m.get("art"):
        art = m["art"]
    sub = f'<div class="mod-a">Natija: {esc(art)}</div>' if art else ""
    lis = []
    for l in m["lessons"]:
        tk = ""
        if show_trek and l.get("trek"):
            tk = "".join(f'<span class="tk">{esc(t.strip())}</span>' for t in re.split(r"[,/ ]+", l["trek"]) if t.strip())
        small = f'<small>{esc(l["content"])}</small>' if l.get("content") else ""
        lis.append(f'<li><span class="num">{esc(l["num"])}</span>{esc(l["title"])}{tk}{small}</li>')
    return f'''<details class="mod{" free" if free else ""}"{" open" if m["id"] == "M0" else ""}>
  <summary><div class="mod-n">{esc(m["id"])}</div><div><div class="mod-t">{esc(m["title"])}</div>{sub}</div><div class="mod-c">{len(m["lessons"])} {"qadam" if "qadam" in m.get("meta", "") else "dars"}{tags}</div></summary>
  <ol>{"".join(lis)}</ol>
</details>'''

def program(lab, mods):
    ph = "".join(f'<div class="phase"><small>{smallcase(a)}</small><b>{esc(b)}</b><span>{esc(c.replace(" · ", ", "))}</span></div>' for a, b, c in lab["phases"])
    cols = min(len(lab["phases"]), 5)
    groups = lab.get("groups")
    kw = dict(show_trek=lab.get("show_trek", False), extra_tag=lab.get("mod_tag"))
    if groups:
        body = ""
        for title, ids in groups:
            body += f'<div class="trk-h">{title}</div><div class="mods">' + "".join(module_html(m, **kw) for m in mods if m["id"] in ids) + "</div>"
    else:
        body = '<div class="mods">' + "".join(module_html(m, **kw) for m in mods) + "</div>"
    note = f'<p class="note">{lab["program_note"]}</p>' if lab.get("program_note") else ""
    return f'''<section class="alt" id="dastur">
  <div class="wrap">
    <div class="head">
      <h2>{lab["program_title"]}</h2>
      <p class="sub">{lab["program_sub"]}</p>
    </div>
    <div class="phases c{cols}">{ph}</div>
    {body}
    {note}
  </div>
</section>'''

def facts_section(lab):
    f = lab["facts_sec"]
    cards = []
    for c in f["cards"]:
        title, status, kind, text, link = c
        a = f'<a class="s" href="{link[1]}" target="_blank" rel="noopener">{esc(link[0])}</a>' if link else ""
        cards.append(f'<div class="src"><div class="src-h"><b>{esc(title)}</b><span class="chk {kind}">{esc(status)}</span></div><p>{text}</p>{a}</div>')
    excl = f'<div class="excl">{f["excl"]}</div>' if f.get("excl") else ""
    return f'''<section class="alt" id="faktlar">
  <div class="wrap">
    <div class="head">
      <h2>{f["title"]}</h2>
      <p class="sub">{f["sub"]}</p>
    </div>
    <div class="atlas">{"".join(cards)}</div>
    {excl}
    {f.get("extra", "")}
  </div>
</section>'''

def quiz(lab):
    q = lab.get("quiz")
    if not q:
        return ""
    rows = []
    for i, it in enumerate(q["items"]):
        opts = "".join(f'<option value="{v}">{esc(t)}</option>' for t, v in it["options"])
        rows.append(f'<div class="q"><label for="q{i}">{i+1}. {esc(it["label"])} <small>({it["max"]} ball)</small></label><select id="q{i}" data-q><option value="">Tanlang</option>{opts}</select></div>')
    data = {"names": [it["label"] for it in q["items"]], "max": [it["max"] for it in q["items"]], "blockText": q.get("blockText", ""), "warn": q.get("warn", [])}
    warns = "".join(f'<div class="warn" id="w{k}">{esc(w["text"])}</div>' for k, w in enumerate(q.get("warn", [])))
    return f'''<section id="test">
  <div class="wrap">
    <div class="head">
      <h2>Tayyorgarlik darajasi (Readiness Score)</h2>
      <p class="sub">{len(q["items"])} savol, 100 ball. Bu oʻzingizni oʻzingiz baholash, qabul ehtimoli emas. Javoblar hech qayerga yuborilmaydi va saqlanmaydi.</p>
    </div>
    <div class="quiz">
      <form id="rs" autocomplete="off">{"".join(rows)}</form>
      <div class="score" aria-live="polite">
        <div class="score-n"><span id="sN">0</span><small>/100</small></div>
        <div class="bar"><i id="sB"></i></div>
        <div class="verdict" id="sV">Savollarga javob bering</div>
        <div class="verdict-t" id="sT">Natija javoblaringiz boʻyicha shu yerda hisoblanadi.</div>
        <ul class="gaps" id="sG"></ul>
        <p class="verdict-t" id="sNx" style="margin-top:10px" hidden></p>
        {warns}
        <button type="button" class="btn btn-p" style="width:100%;margin-top:14px" data-wl>M0 ochilganda xabar bering</button>
      </div>
    </div>
  </div>
  <script type="application/json" id="rsData">{json.dumps(data, ensure_ascii=False)}</script>
</section>'''

WHO_CARD = '''<div class="who">
      <h3>Dasturlarni kim tuzadi</h3>
      <ul>
        <li>Asoschi geofizik, Buyuk Britaniyada (University of Leeds) doktorantura oʻqiydi</li>
        <li>Janubiy Koreyada oʻqigan</li>
        <li>Oʻzbekistonda universitetda dars bergan</li>
        <li>Oʻzi oʻtmagan bosqichlar boʻyicha tajriba daʼvo qilinmaydi</li>
      </ul>
    </div>'''

def method(lab):
    f = lab.get("founder")
    if not f:
        return ""
    paras = "".join(f'<p class="sub" style="margin-bottom:14px">{p}</p>' for p in f["paras"])
    return f'''<section class="alt" id="qanday">
  <div class="wrap method">
    {WHO_CARD}
    <div>
      <h2>{f["title"]}</h2>
      {paras}
    </div>
  </div>
</section>'''

def maker(lab):
    m = lab.get("maker")
    if not m:
        return ""
    paras = "".join(f"<p>{p}</p>" for p in m["paras"])
    return f'''<section class="alt" id="qanday">
  <div class="wrap">
    <div class="soon">
      <h2 style="font-size:28px">{m["title"]}</h2>
      {paras}
    </div>
  </div>
</section>'''

def info(t, body):
    """Qisqa sarlavha koʻrinadi, tafsilot bosganda ochiladi (2026-11-17, asoschi): <details>, JS siz ishlaydi."""
    return (f'<details class="kl-info"><summary><b>{t}</b><span class="kl-i" aria-hidden="true">i</span></summary>'
            f'<p>{body}</p></details>')

CHOOSE = ("Har bosqichni 30 kun ichida tugatsangiz, 1 ta bosqichdan toʻlash umumiy hisobda arzonroq tushadi. "
          "Toʻliq dastur hamma bosqichni birdaniga 6 oyga ochadi: oʻz tezligingizda oʻqiysiz va har bosqich uchun alohida toʻlamaysiz.")

def calc_html(y, m, slug):
    """2026-11-17: "6 marta 1 ta bosqichdan" taqqoslashi va kartadagi narx takrori olib tashlandi; faqat tanlov izohi."""
    return info("Qaysi birini tanlash kerak?", CHOOSE)

# Bazadagi 6 oylik narx (2026-11-06); sahifada zaxira, jonli qiymat kompas_public_stats dan
PR6 = {"bachelor-lab": 499000, "master-lab": 499000, "usa-lab": 499000, "gks-lab": 499000, "daad-lab": 499000,
       "phd-lab": 849000, "tadbirkor-talaba": 149000, "miggo": 249000}

REFUND_T = "Toʻlov qaytarilmaydi"
REFUND_B = "Shuning uchun har dasturning M0 qismi bepul: toʻlashdan oldin dastur sizga mosligini tekshirasiz. Istisno faqat texnik xato: pul ikki marta yechilgan, 72 soatda kirish ochilmagan yoki summa notoʻgʻri."
REFUND = info(REFUND_T, REFUND_B)

# 6 oylik narx bazada (courses.price_6m), admin har dastur uchun kiritadi; boʻsh boʻlsa karta yashirin
SIX_ITEMS = ["Barcha modullar birdaniga ochiladi", "Bitta ariza siklini qamraydi: 6 oy", "Har bosqich uchun alohida toʻlash kerak emas"]

def six_card(slug, btn="Kutish roʻyxatiga yozilish", cls="plan main"):
    sale = slug in ON_SALE
    v = PR6.get(slug)
    hid = "" if v else " hidden"
    act = (f'<a class="btn btn-p" href="tolov.html?lab={slug}&amp;plan=6m" data-buy="{slug}|6m" data-snd="nav">Toʻliq dasturni toʻlash</a>' if sale
           else f'<button type="button" class="btn btn-p" data-wl data-buy="{slug}|6m">{btn}</button>')
    return f'''<div class="{cls}" data-p6box="{slug}"{hid}>
        <span class="tag-top">Asosiy reja</span>
        <h3>Toʻliq dastur</h3><p class="desc">Barcha bosqichlar birdaniga, 6 oy</p>
        <div class="price" data-p6v="{slug}">{fmt(v) if v else "—"}</div><div class="per">soʻm, 6 oy uchun</div>
        <ul>{"".join(f"<li>{x}</li>" for x in SIX_ITEMS)}</ul>
        {act}
      </div>'''
MONTHLY_EXTRA = ["Erta tugatsangiz, keyingi bosqichni yangi toʻlov bilan darhol ochasiz", "Obuna tugasa, modullar yopiladi; javoblaringiz hisobingizda qoladi"]

def month_items(m_items):
    """2026-11-17: "1 ta bosqich" kartasida 3 qator: bosqich tarkibi + 2 qoida (takrorlar olib tashlandi)."""
    first = m_items[0] if m_items else ""
    mm = re.search(r"\(([^)]*)\)", first)
    unit = []
    if mm:
        t = mm.group(1)
        unit = [t if t.startswith(("I ", "Bosqich")) else f"Bir bosqich: {t}"]
    return unit + MONTHLY_EXTRA

PAY_OPEN_T = "Toʻlov Click orqali"
PAY_OPEN_B = "Toʻlov sahifasida tarif, aniq summa va ochiladigan modullar koʻrsatiladi; kirish toʻlov tasdiqlangan zahoti ochiladi."
PAY_OPEN = info(PAY_OPEN_T, PAY_OPEN_B)
PAY_WAIT = "<b>Bu dastur uchun toʻlov hali ochilmagan.</b> Kutish roʻyxatiga yozilsangiz, ochilganda xabar beramiz."

def pricing(lab):
    p = lab["pricing"]
    slug = lab["slug"]
    y, mo = p["yearly"], p["monthly"]
    sale = slug in ON_SALE
    month_btn = (f'<a class="btn btn-p" href="tolov.html?lab={slug}&amp;plan=monthly" data-buy="{slug}|monthly" data-snd="nav">1 ta bosqichni toʻlash</a>' if sale
                 else f'<button type="button" class="btn btn-g" data-wl data-buy="{slug}|monthly">Kutish roʻyxatiga yozilish</button>')
    plans = f'''<div class="plans">
      <div class="plan">
        <h3>M0, qaror moduli</h3><p class="desc">{p["m0_desc"]}</p>
        <div class="price">0</div><div class="per">soʻm, muddatsiz</div>
        <ul>{"".join(f"<li>{x}</li>" for x in p["m0_items"])}</ul>
        <button type="button" class="btn btn-g" data-wl>Ochilganda xabar bering</button>
      </div>
      <div class="plan">
        <h3>1 ta bosqich</h3><p class="desc">Navbatdagi bitta bosqich, 30 kun</p>
        <div class="price" data-pm="{slug}">{fmt(mo)}</div><div class="per">soʻm, 1 ta bosqich (30 kun)</div>
        <ul>{"".join(f"<li>{x}</li>" for x in month_items(p["m_items"]))}</ul>
        {month_btn}
      </div>
      {six_card(slug)}
    </div>
    <div class="kl-infos">{calc_html(y, mo, slug)}</div>'''
    if p.get("pre_html"):
        plans = p["pre_html"] + plans
    rules = "".join(info(a, b) for a, b in p["rules"])
    status = (PAY_OPEN if sale else p.get("status", PAY_WAIT))
    ico = "💳" if sale else "⏳"
    return f'''<section id="narx">
  <div class="wrap">
    <div class="head">
      <h2>Obuna: 1 ta bosqich yoki Toʻliq dastur. M0 bepul.</h2>
      <p class="sub">{p["sub"]}</p>
    </div>
    <div class="pay-status"><span>{ico}</span><span data-paystatus="{slug}">{status}</span></div>
    {plans}
    <div class="kl-infos">{REFUND}{rules}</div>
  </div>
  <script src="js/checkout.js" defer></script>
</section>'''

# 2026-11-29 (asoschi): "Nega platforma nomida Lab bor?" savoli olib tashlandi ("Lab" emas "dastur" qarori).
# Hamma dasturda oxirgi 3 savol bir xil: bosqich, obuna tugashi, toʻlov qaytarilishi (raqam va narx yoʻq).
def pay_faq(stem, has_m0=True):
    narx = f'<a href="{stem}-narxlar.html" data-snd="nav">Narxlar</a>'
    why = "Yoʻq, chunki M0 bepul: toʻlashdan oldin dastur sizga mos kelishini tekshirasiz. " if has_m0 else "Yoʻq. "
    return [
        ("“1 ta bosqich” nimani ochadi?",
         f"Navbatdagi bitta bosqich modullarini 30 kunga ochadi. Bosqichni erta tugatsangiz, keyingisini yangi toʻlov bilan darhol ochasiz. Hamma bosqichni bitta toʻlovda olmoqchi boʻlsangiz, sizga <b>Toʻliq dastur</b> qulay: hamma modul 6 oyga ochiladi. Tarkibi va narxi: {narx}."),
        ("Obuna tugasa nima boʻladi?",
         "Ochilgan modullar yopiladi, <b>javoblaringiz hisobingizda qoladi</b>. Avtomatik yechish yoʻq: keyingi davr uchun oʻzingiz toʻlaysiz va davom etasiz."),
        ("Toʻlov qaytariladimi?",
         why + "Istisno faqat <b>texnik xato</b>: pul ikki marta yechilgan, 72 soatda kirish ochilmagan yoki summa notoʻgʻri. Bunday holatda buyurtma raqami va Click chekini <a href=\"mailto:kompaslab.uz@gmail.com\" translate=\"no\">kompaslab.uz@gmail.com</a> ga yuboring: 5 ish kuni ichida koʻrib chiqiladi (<a href=\"oferta.html\">ommaviy oferta</a>)."),
    ]

def faq_items(pairs):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in pairs)

def faq(lab):
    stem = lab["file"].replace(".html", "")
    has_m0 = (ROOT / (stem + "-m0.html")).exists()
    items = faq_items([(esc(q), a) for q, a in lab["faq"]] + pay_faq(stem, has_m0))
    src = ", ".join(f'<a href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in lab.get("sources", []))
    srcp = f'<p class="sources" style="text-align:center">Manbalar: {src}</p>' if src else ""
    return f'''<section id="savollar">
  <div class="wrap">
    <div class="head" style="text-align:center">
      <h2>Koʻp soʻraladigan savollar</h2>
    </div>
    <div class="faq">{items}</div>
    {srcp}
  </div>
</section>'''

FOOTER = '''<footer>
  <div class="wrap">
    <div><a href="index.html">Kompas Lab</a><a href="index.html#labs">Dasturlar</a><a href="login.html">Kirish</a><a href="mailto:kompaslab.uz@gmail.com" translate="no">kompaslab.uz@gmail.com</a><a href="https://t.me/kompaslab" target="_blank" rel="noopener">Telegram</a><a href="maxfiylik.html">Maxfiylik siyosati</a><a href="qollab-quvvatlash.html">Qoʻllab-quvvatlash</a></div>
    <div>© 2026 Kompas Lab, Oʻzbekiston</div>
  </div>
</footer>'''

def _cta_buttons(lab):
    m0 = lab["file"].replace(".html", "-m0.html")
    if (ROOT / m0).exists():
        if lab["slug"] in ON_SALE:
            return f'<a href="{m0}" class="btn btn-p">Bepul M0 ni ochish</a><a href="{lab["file"].replace(".html", "-narxlar.html")}" class="btn btn-g" data-snd="nav">Narx va obuna</a>'
        return f'<a href="{m0}" class="btn btn-p">Bepul M0 ni ochish</a><button type="button" class="btn btn-g" data-wl>Kutish roʻyxati</button>'
    return '<button type="button" class="btn btn-p" data-wl>Kutish roʻyxatiga yozilish</button>'

def cta(lab):
    return f'''<section class="dark cta">
  <div class="wrap">
    <h2>{lab["cta_title"]}</h2>
    <p class="sub">{lab["cta_sub"]}</p>
    <div class="cta-row" style="justify-content:center">
      {_cta_buttons(lab)}
      <a href="https://t.me/kompaslab" class="btn btn-g" target="_blank" rel="noopener">Telegramda savol berish</a>
    </div>
  </div>
</section>
{FOOTER}'''

def modal(lab):
    return f'''<div class="ovl" id="wl" role="dialog" aria-modal="true" aria-labelledby="wlT">
  <div class="mdl">
    <button type="button" class="x" id="wlX" aria-label="Yopish">×</button>
    {icon(ICONS[lab["key"]], "i3d", "")}
    <h3 id="wlT" style="margin-top:6px">{lab["name"]}: kutish roʻyxati</h3>
    <p>{lab["wl_text"]} Email boshqa maqsadda ishlatilmaydi (<a href="maxfiylik.html">maxfiylik siyosati</a>).</p>
    <input type="email" id="wlE" placeholder="email@gmail.com" aria-label="Email" autocomplete="email" inputmode="email">
    <div id="wlMsg"></div>
    <button type="button" class="btn btn-p" id="wlB">Roʻyxatga yozilish</button>
  </div>
</div>'''

# Jonli narx va kutish roʻyxati soni: Supabase kompas_public_stats() dan.
# Ulanish boʻlmasa, sahifadagi statik qiymatlar qoladi.
LIVE_JS = '''
  var LIVE_MIN = 10;
  function nf(n) { return String(Math.round(n)).replace(/\\B(?=(\\d{3})+(?!\\d))/g, "\\u00a0"); }
  function applyStats(d) {
    var pr = d.prices || {};
    document.querySelectorAll("[data-pm]").forEach(function (el) { var p = pr[el.getAttribute("data-pm")]; if (p && p.m) el.textContent = nf(p.m); });
    // 6 oylik: narx bazada boʻlsagina karta va taqqoslash qatori ochiladi
    function s6(sl) { var p = pr[sl]; return p && p.s6 > 0 ? p.s6 : 0; }
    document.querySelectorAll("[data-p6v]").forEach(function (el) { var v = s6(el.getAttribute("data-p6v")); if (v) el.textContent = nf(v); });
    document.querySelectorAll("[data-p6x2]").forEach(function (el) { var v = s6(el.getAttribute("data-p6x2")); if (v) el.textContent = nf(2 * v); });
    document.querySelectorAll("[data-p6box]").forEach(function (el) { el.hidden = !s6(el.getAttribute("data-p6box")); });
    var wl = d.waitlist_by_lab || {};
    document.querySelectorAll("[data-live-wl]").forEach(function (el) {
      var n = wl[el.getAttribute("data-live-wl")] || 0;
      if (n >= LIVE_MIN) { el.querySelector("span").textContent = "Kutish roʻyxatida " + nf(n) + " kishi"; el.classList.add("on"); }
    });
    if (window.onKompasStats) window.onKompasStats(d);
  }
  if (window.supabase && typeof window.supabase.rpc === "function") {
    window.supabase.rpc("kompas_public_stats").then(function (r) { if (!r.error && r.data) applyStats(r.data); });
  }
'''

WL_JS = '''
  var ovl = document.getElementById("wl"), sel = document.getElementById("wlL"), inp = document.getElementById("wlE"), msg = document.getElementById("wlMsg"), btn = document.getElementById("wlB");
  var BTN = "Roʻyxatga yozilish";
  function openWl(slug) {
    if (sel) sel.value = slug || "";
    inp.value = ""; msg.textContent = ""; btn.disabled = false; btn.textContent = BTN;
    ovl.classList.add("open"); document.body.style.overflow = "hidden";
    setTimeout(function () { (sel && !sel.value ? sel : inp).focus(); }, 120);
  }
  function closeWl() { ovl.classList.remove("open"); document.body.style.overflow = ""; }
  document.querySelectorAll("[data-wl]").forEach(function (b) { b.addEventListener("click", function () { openWl(b.getAttribute("data-wl")); }); });
  document.getElementById("wlX").addEventListener("click", closeWl);
  ovl.addEventListener("click", function (e) { if (e.target === ovl) closeWl(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeWl(); });
  inp.addEventListener("keydown", function (e) { if (e.key === "Enter") submit(); });
  btn.addEventListener("click", submit);
  function submit() {
    var slug = sel ? sel.value : SLUG, email = inp.value.trim();
    if (!slug) { msg.style.color = "var(--red)"; msg.textContent = "Dasturni tanlang"; return; }
    if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) { msg.style.color = "var(--red)"; msg.textContent = "Email manzilni tekshiring: masalan, ism@gmail.com"; return; }
    if (!window.supabase || typeof window.supabase.from !== "function") { msg.style.color = "var(--red)"; msg.textContent = "Ulanib boʻlmadi. Telegram orqali yozing: t.me/kompaslab"; return; }
    btn.disabled = true; btn.textContent = "Saqlanmoqda...";
    window.supabase.from("waitlist")
      .upsert({ email: email, course_slug: slug, source: SOURCE }, { onConflict: "email,course_slug", ignoreDuplicates: true })
      .then(function (r) {
        if (r.error && r.error.code !== "23505") throw r.error;
        msg.style.color = "var(--green)"; msg.textContent = "Yozildingiz. Dastur ochilganda shu emailga xabar beramiz.";
        btn.textContent = "Yozildingiz"; setTimeout(closeWl, 2400);
      })
      .catch(function () { msg.style.color = "var(--red)"; msg.textContent = "Saqlanmadi. Internetni tekshirib, qayta urinib koʻring."; btn.disabled = false; btn.textContent = BTN; });
  }
'''

QUIZ_JS = '''
  var dataEl = document.getElementById("rsData");
  if (dataEl) {
    var D = JSON.parse(dataEl.textContent);
    var sels = Array.prototype.slice.call(document.querySelectorAll("select[data-q]"));
    var shown = 0, raf = null;
    function animateTo(n) {
      var el = document.getElementById("sN"), from = shown, t0 = null;
      if (raf) cancelAnimationFrame(raf);
      if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) { el.textContent = n; shown = n; return; }
      function step(ts) { if (!t0) t0 = ts; var k = Math.min(1, (ts - t0) / 400); shown = Math.round(from + (n - from) * k); el.textContent = shown; if (k < 1) raf = requestAnimationFrame(step); }
      raf = requestAnimationFrame(step);
    }
    var calc = function () {
      var total = 0, answered = 0, gaps = [], blocked = false;
      sels.forEach(function (s, i) {
        if (s.value === "") return;
        answered++;
        if (s.value === "x") { blocked = true; gaps.push(D.names[i]); return; }
        var v = parseInt(s.value, 10); total += v;
        if (v < D.max[i] * 0.5) gaps.push(D.names[i]);
      });
      var bar = document.getElementById("sB"), V = document.getElementById("sV"), T = document.getElementById("sT"), G = document.getElementById("sG");
      animateTo(total);
      bar.style.width = total + "%"; G.innerHTML = ""; V.style.color = "";
      if (blocked) {
        V.textContent = "Bu siklda topshira olmaysiz"; V.style.color = "var(--red)";
        T.textContent = D.blockText; bar.style.background = "var(--red)";
      } else if (answered < sels.length) {
        V.textContent = "Javoblar: " + answered + " / " + sels.length;
        T.textContent = "Barcha savollarga javob bering."; bar.style.background = "var(--muted2)";
      } else if (total >= 70) {
        V.textContent = "Hozir boshlash mumkin"; V.style.color = "var(--green)";
        T.textContent = "Asosiy yoʻnalishlar yetarli. M0 da shaxsiy vaqt chizigʻingizni tuzasiz."; bar.style.background = "var(--green)";
      } else if (total >= 45) {
        V.textContent = "Avval boʻshliqlarni yoping"; V.style.color = "var(--gold)";
        T.textContent = "Boshlash mumkin, lekin quyidagi yoʻnalishlarga reja kerak:"; bar.style.background = "var(--gold)";
      } else {
        V.textContent = "Bu siklga erta"; V.style.color = "var(--red)";
        T.textContent = "Hozir toʻlash tavsiya etilmaydi. Avval quyidagi boʻshliqlarni yoping:"; bar.style.background = "var(--red)";
      }
      if (answered === sels.length && (blocked || total < 70)) {
        gaps.forEach(function (g) { var li = document.createElement("li"); li.textContent = g; G.appendChild(li); });
      }
      var NX = document.getElementById("sNx");
      if (NX) {
        var nx = "";
        if (answered === sels.length) {
          if (blocked) nx = "Keyingi qadam: majburiy talabni rasmiy eʼlondan tekshiring. Hozir toʻlamang.";
          else if (total >= 70) nx = "Keyingi qadam: bepul M0 ni boshlang. M0 dan keyin butun dastur kerak boʻlsa, Toʻliq dastur arzonroq.";
          else if (total >= 45) nx = "Keyingi qadam: bepul M0 ni boshlang va yuqoridagi boʻshliqlar uchun reja tuzing. Keyin 1 ta bosqichdan boshlash mumkin.";
          else nx = "Keyingi qadam: hozir toʻlamang. Bepul M0 dan boshlang va boʻshliqlarni yoping.";
        }
        NX.textContent = nx; NX.hidden = !nx;
      }
      (D.warn || []).forEach(function (w, k) {
        var el = document.getElementById("w" + k);
        if (el) el.style.display = (sels[w.q] && sels[w.q].value === w.v) ? "block" : "none";
      });
    };
    sels.forEach(function (s) { s.addEventListener("change", calc); });
  }
'''


# Faqat Magistratura dasturi: tayyorgarlik balli qabul prognozi yoki toʻlovga ruxsat emas.
MASTER_QUIZ_JS = (QUIZ_JS
    .replace("Bu siklda topshira olmaysiz", "Majburiy talabni tekshiring")
    .replace("Hozir boshlash mumkin", "Tayyorgarlik: yuqoriroq")
    .replace("Avval boʻshliqlarni yoping", "Tayyorgarlik: oʻrtacha")
    .replace("Bu siklga erta", "Tayyorgarlik: rivojlantirish kerak")
    .replace("Asosiy yoʻnalishlar yetarli. M0 da shaxsiy vaqt chizigʻingizni tuzasiz.", "Bu taxminiy ball. M0 da dastur talablarini va tayyorgarlik rejasini tekshiring.")
    .replace("Boshlash mumkin, lekin quyidagi yoʻnalishlarga reja kerak:", "Quyidagi yoʻnalishlar uchun amaliy reja tuzing:")
    .replace("Hozir toʻlash tavsiya etilmaydi. Avval quyidagi boʻshliqlarni yoping:", "Ballga qarab toʻlov yoki qabul qarorini chiqarmang. Quyidagi yoʻnalishlarni tekshiring:")
    .replace("if (answered === sels.length && (blocked || total < 70))", "if (answered === sels.length && (blocked || total < 100))")
    .replace('var NX = document.getElementById("sNx");', "var NX = null;")
)

def script(slug, source):
    return ('<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.min.js"></script>\n'
            '<script src="js/config.js"></script>\n<script>\n(function () {\n'
            f'  var SLUG = "{slug}", SOURCE = "{source}";\n' + (MASTER_QUIZ_JS if slug == "master-lab" else QUIZ_JS) + WL_JS + LIVE_JS + '})();\n</script>')

# ── Matn qatlami: oʻzbek tili qoidalari va AI-shablonlarni tozalash ──
TERMS = [  # (inglizcha atama, oʻzbekcha izoh) — matnda birinchi oʻzbekcha, keyin qavsda inglizcha
    ("Readiness Score", "tayyorgarlik darajasi"),
]

def _term_fix(text):
    for en, uz in TERMS:
        def rep(m):
            start = m.start()
            before = text[max(0, start - 40):start]
            if before.rstrip().endswith("(") or uz.lower() in before.lower():
                return m.group(0)
            cap = start == 0 or re.search(r"[.!?:]\s*$|^\s*$", text[:start]) is not None
            u = uz[:1].upper() + uz[1:] if cap else uz
            return f"{u} ({en})"
        text = re.sub(re.escape(en), rep, text)
    return text

def polish(html):
    # 1) eyebrow yorliqlarini olib tashlash
    html = re.sub(r'\s*<div class="label"[^>]*>.*?</div>', "", html)
    # 2) sarlavhalardagi alohida urgʻu (em) ni olib tashlash
    def unem(m):
        return re.sub(r"</?em>", "", m.group(0)).replace(" — ", ": ")
    html = re.sub(r"<h[12][^>]*>.*?</h[12]>|<title>.*?</title>", unem, html, flags=re.S)
    # 3) faqat koʻrinadigan matnda: tugmadagi strelka, " · " ajratgich, atamalar
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", html, flags=re.S)
    for i in range(0, len(parts), 2):
        src = parts[i]
        def txt(m, src=src):
            t = m.group(1)
            # tugmadagi oxirgi strelka olinadi; keyin havola kelsa (masalan "… → Magistratura dasturi"), strelka qoladi
            t = re.sub(r"\s*→\s*$", " → " if src.startswith("<a", m.end() - 1) else "", t)
            t = t.replace(" · ", ", ")
            if len(t.strip()) <= 48 or "qoldiring — " in t or "yoziling — " in t:
                t = t.replace(" — ", ": ")
            t = _term_fix(t)
            return ">" + t + "<"
        parts[i] = re.sub(r">([^<>]+)<", txt, parts[i])
    return "".join(parts)

def uz_fix(s):
    # kod faqat qoʻsh qoʻshtirnoq ishlatadi; har ASCII bitta qoʻshtirnoq — oʻzbekcha matn
    s = s.replace("&#x27;", "'")
    s = re.sub(r"([oOgG])['\u2018\u2019\u02BC`]", "\\1\u02BB", s)
    return s.replace("'", "\u02BC").replace("\u2019", "\u02BC")

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800;900&family=Caladea:ital,wght@0,400;0,700;1,400;1,700&family=JetBrains+Mono:wght@400;600;700;800&display=swap" rel="stylesheet">\n<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&family=Playfair+Display:wght@400;700&text=%CA%BB%CA%BC%C3%96%C3%B6%C4%9E%C4%9F%C5%9E%C5%9F%C3%87%C3%A7&display=swap" rel="stylesheet"><script src="js/alifbo.js"></script>'

def head(title, meta, og_title, css):
    return f'''<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#2d4a3e">
<title>{title}</title>
<meta name="description" content="{attr(meta)}">
<meta property="og:title" content="{attr(og_title)}">
<meta property="og:description" content="{attr(meta)}">
<meta property="og:type" content="website">
<link rel="icon" href="img/3d/compass.webp" type="image/webp">
{FONTS}
<style>{css}</style>
</head>
<body>
'''

def page(lab, mods):
    body = "\n".join([
        nav(lab), hero(lab), dark_block(lab), fit(lab), program(lab, mods),
        lab.get("extra_after_program", ""), facts_section(lab), quiz(lab),
        method(lab), maker(lab), pricing(lab), faq(lab), cta(lab), modal(lab),
        script(lab["slug"], lab["source"]),
    ])
    h = head(lab["title"], lab["meta"], lab["name"] + " | Kompas Lab", BASE_CSS + EXTRA_CSS + POLISH_CSS)
    return uz_fix(polish(h + body + "\n</body>\n</html>\n"))


RULE_DIV = re.compile(r'<div><b>([^<]+)</b>(.*?)</div>', re.S)
def infoize(html):
    """PhD (manba HTML) uchun: .rules ichidagi <div><b>T</b>B</div> larni info() ga aylantiradi. Takror chaqirilsa ham xavfsiz."""
    def blk(m):
        return '<div class="kl-infos">' + RULE_DIV.sub(lambda r: info(r.group(1).strip().rstrip("."), r.group(2).strip()), m.group(1)) + '</div>'
    html = re.sub(r'<div class="rules[^"]*">((?:\s*<div><b>[^<]+</b>.*?</div>)+)\s*</div>', blk, html, count=1, flags=re.S)
    html = re.sub(r'<div class="calc">(.*?)</div>\s*<div class="refund">(.*?)</div>', lambda m: '<div class="kl-infos">' + m.group(1) + m.group(2) + '</div>', html, count=1, flags=re.S)
    return html
