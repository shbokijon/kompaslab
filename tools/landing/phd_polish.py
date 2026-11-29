# PhD dasturi sahifasi alohida shablondan qurilgan (phd_source.html).
# Bu skript unga umumiy dizayn qatlami, narx, qaytarish qoidasi va jonli maʼlumotni qoʻllaydi.
import re
from render import six_card, calc_html, MONTHLY_EXTRA, BASE_CSS, EXTRA_CSS, POLISH_CSS, ROOT, HERE, WHO_CARD, REFUND, FOOTER, LIVE_JS, pay_faq, faq_items, HONEST_NOTE, icon, polish, uz_fix, fmt

Y, M = 1499000, 149000

def R(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:70], c)
    return s.replace(a, b)

def build():
    s = (HERE / "phd_source.html").read_text(encoding="utf-8")
    s = re.sub(r"<style>.*?</style>", lambda m: "<style>" + BASE_CSS + EXTRA_CSS + POLISH_CSS + "</style>", s, count=1, flags=re.S)
    s = s.replace("family=Outfit:wght@300;400;500;600;700;800;900&family=Caladea:ital,wght@0,400;0,700;1,400;1,700&family=JetBrains+Mono:wght@400;600", "family=Outfit:wght@400;500;600;700;800;900&family=Caladea:ital,wght@0,400;0,700;1,400;1,700&family=JetBrains+Mono:wght@400;600;700;800")
    s = R(s, '<div class="logo-m">🧭</div><span class="logo-t">Kompas Lab <span>· PhD</span></span>', '<div class="logo-m"><img src="img/3d/compass.webp" alt="" width="34" height="34"></div><span class="logo-t">Kompas Lab <span>PhD</span></span>')
    s = R(s, '<a href="#asoschi">Asoschi</a>', '<a href="#qanday">Qanday tuzilgan</a>')
    # "Ochiq gap": natija va kafolat boʻyicha umumiy izoh (render.HONEST_NOTE)
    s = R(s, "<li>\"PhD kafolati\" izlayotganlar: bunday kafolat yoʻq</li>\n        </ul>\n      </div>\n    </div>",
          "<li>\"PhD kafolati\" izlayotganlar: bunday kafolat yoʻq</li>\n        </ul>\n      </div>\n    </div>\n    <p class=\"honest\">" + HONEST_NOTE + "</p>")
    s = s.replace('<button type="button" class="btn btn-p btn-sm" data-wl>🔔 Kutish roʻyxati</button>', '<a href="register.html" class="btn btn-p btn-sm" data-kl-start>Boshlash</a>')
    s = s.replace("🔔 Kutish roʻyxati", "Kutish roʻyxati").replace("Ochilganda xabar</button>", "Ochilganda xabar bering</button>")
    s = R(s, '<div class="badge">⚗️ PhD dasturi · v3.1</div>', icon("phd", "hero-i float", "PhD dasturi"))
    s = R(s, '<div class="facts">', '<div class="facts">', 1)
    # asoschi boʻlimi: ism va EYUF olib tashlanadi, jadval qoladi
    a = s.index('<section class="alt" id="asoschi">')
    b = s.index("<!-- NARX -->")
    sec = s[a:b]
    sec = re.sub(r'<div class="f-card reveal">.*?</ul>\s*</div>', WHO_CARD, sec, count=1, flags=re.S)
    sec = sec.replace('id="asoschi"', 'id="qanday"').replace('class="wrap founder"', 'class="wrap method"')
    sec = R(sec, "<h2>Faqat oʻzim oʻtgan <em>yoʻlni oʻrgataman.</em></h2>", "<h2>Shaxsiy tajriba qayerda bor va qayerda yoʻq</h2>")
    sec = R(sec, "Men hozir PhDʼning birinchi yilidaman. Shuning uchun dastur qamrovi tajribam bilan chegaralangan va bu ochiq yoziladi.", "Asoschi hozir PhDʼning birinchi yilida. Shuning uchun dastur qamrovi uning tajribasi bilan chegaralangan va bu ochiq yoziladi.")
    sec = R(sec, "<tr><td>El-yurt umidi tanlovi va intervyusi</td><td class=\"y\">Ha</td><td>Toʻliq; raqamlar rasmiy manbadan</td></tr>\n", "")
    s = s[:a] + sec + s[b:]
    s = R(s, "Darsda asoschining 2025-yil 2-tanlov tajribasi; yosh, til va kvota faqat rasmiy sahifadan.", "Yosh, til va kvota faqat rasmiy sahifadan.")
    # narx
    s = R(s, "<h2>Obuna asosida. <em>M0 bepul.</em></h2>", "<h2>Obuna: 1 ta bosqich yoki Toʻliq dastur. M0 bepul.</h2>")
    s = R(s, '<div class="price">129 000</div><div class="per">soʻm · har oy uzaytiriladi</div>', f'<div class="price" data-pm="phd-lab">{fmt(M)}</div><div class="per">soʻm, 1 ta bosqich (30 kun)</div>')
    s = R(s, '<div class="price">0</div><div class="per">soʻm · muddatsiz</div>', '<div class="price">0</div><div class="per">soʻm, muddatsiz</div>')
    s = s.replace("<li>Istalgan oy bekor qilinadi</li>", "<li>Istalgan oy toʻxtatiladi</li>")
    # Tartib: M0, 1 ta bosqich, Toʻliq dastur (asosiy, narx bazada boʻlsa). Yillik tarif 2026-11-06 dan yoʻq.
    a = s.index('      <div class="plan reveal">\n        <h3>1 ta bosqich</h3>')
    e = s.index('    </div>\n    <div class="calc', a)
    m_card = s[a:e]
    m_card = m_card.replace("<li>Barcha modullar, obuna faol ekan</li>", "<li>Navbatdagi bitta bosqich (2 modul), 30 kun</li>").replace("</ul>", "".join(f"<li>{x}</li>" for x in MONTHLY_EXTRA) + "<li>Bosqichlar: I M1–M2, II M3–M4, III M5–M6, IV M7–M8</li></ul>", 1)
    # Oylik tugma: sotuvda (phd_sale.py data-buy tugmasini Click havolasiga aylantiradi)
    m_card = m_card.replace('<button type="button" class="btn btn-g" data-wl>Kutish roʻyxati</button>', '<button type="button" class="btn btn-g" data-wl data-buy="phd-lab|monthly">Kutish roʻyxati</button>')
    # 2026-11-17: kartada 3 qator (takrorlar olib tashlandi)
    m_card = re.sub(r"<ul>.*?</ul>", "<ul><li>Bosqichlar: I M1–M2, II M3–M4, III M5–M6, IV M7–M8</li>" + "".join(f"<li>{x}</li>" for x in MONTHLY_EXTRA) + "</ul>", m_card, count=1, flags=re.S)
    s_card = "      " + six_card("phd-lab", "Kutish roʻyxati", "plan main reveal") + "\n"
    s = s[:a] + m_card + s_card + s[e:]
    calc = calc_html(Y, M, "phd-lab")
    s = re.sub(r'<div class="calc reveal">.*?</div>\s*</div>', '<div class="calc">' + calc + "</div>\n    <div class=\"refund\">" + REFUND + "</div>", s, count=1, flags=re.S)
    s = R(s, "<div><b>Bekor qilish</b>Obuna istalgan vaqtda bekor qilinadi; toʻlangan davr oxirigacha kirish saqlanadi. Qaytarish shartlari toʻlovdan oldin toʻliq matnda koʻrsatiladi.</div>",
          "<div><b>Bekor qilish</b>Avtomatik yechish yoʻq: har davr uchun oʻzingiz toʻlaysiz. Toʻlamasangiz, toʻlangan davr tugashi bilan kirish yopiladi.</div>")
    # PhD sikli 12–18 oy: 6 oylik obuna butun siklni qamramaydi
    s = s.replace("<li>Bitta ariza siklini qamraydi: 6 oy</li>", "<li>6 oy davomida hamma modullarga kirish</li>").replace('<p class="desc">Bitta ariza sikli uchun: 6 oy</p>', '<p class="desc">Hamma bosqich bitta toʻlovda</p>')
    k = s.index("<!-- SAVOLLAR -->"); k = s.rindex("</section>", 0, k)
    s = s[:k] + '  <script src="js/checkout.js" defer></script>\n' + s[k:]
    # savollar (2026-11-29): «Nega Lab?» olib tashlandi; oxirida hamma dasturdagi 3 ta toʻlov savoli
    i = s.index('<div class="faq')
    j = s.index("</div>", s.rindex("</details>", i, s.index("</section>", i)))
    s = s[:j] + faq_items(pay_faq("phd-lab")) + "\n    " + s[j:]
    # footer
    s = re.sub(r"<footer>.*?</footer>", FOOTER, s, count=1, flags=re.S)
    # CTA tugmalari
    s = s.replace("💬 Telegramʼda soʻrash", "Telegramda savol berish").replace("💬 Telegram'da so'rash", "Telegramda savol berish")
    # jonli narx va kutish roʻyxati
    s = R(s, "</body>", "<script>\n(function () {\n" + LIVE_JS + "})();\n</script>\n</body>")
    s = s.replace('<div class="facts">', '<div class="facts">', 1)
    k = s.index("</div>", s.index('<div class="facts">'))
    s = s[:k + 6] + '\n      <div class="live" data-live-wl="phd-lab"><i></i><span></span></div>' + s[k + 6:]
    s = s.replace(' class="reveal"', "").replace(" reveal\"", "\"")
    out = uz_fix(polish(s))
    (ROOT / "phd-lab.html").write_text(out, encoding="utf-8")
    print("phd-lab.html", len(out))

if __name__ == "__main__":
    build()
