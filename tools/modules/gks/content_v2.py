# GKS v2 matni (2026-11-28, asoschi: "M1 ni namuna sifatida qayta yozing").
# YANGI alifboda yoziladi (ö, ğ, ş, ç, ʼ); engine.old() manba alifbosiga (oʻ, gʻ, sh, ch) oʻtkazadi.
# [[x]] → <i lang="en">x</i>. Faktlar oʻzgarmagan: 31.10.2026 holatidagi yoʻriqnomalardan.
# Eski dars matni (body) ⓘ "Batafsil va manbalar" ostida qoladi. Quiz, ph, vositalar mods/*.py da.
# Hazil yoʻq: GKS da hujjat va muddat boʻlimlarida hazil ishlatilmaydi (kompas-kayfiyat).

NOT_DO = """<ul><li>Hujjatlaringizni siz uçun töldirmaydi va tekşirmaydi.</li>
<li>Tavsiya xatini yozib bermaydi.</li>
<li>Yöriqnomaning örnini bosmaydi. Faktlar 31.10.2026 holatiga; topşirişdan oldin öz siklingiz yöriqnomasini öqing.</li></ul>"""

# Eski matndagi LLM izlari (ⓘ ostida qolgan qism uchun), manba alifbosida
FIXES = [
    ("<b>Bitta haqiqat manbai.</b> Hujjatlar roʻyxatini xotirada emas, jadvalda yuriting:", "<b>Hamma hujjat bitta jadvalda.</b> Jadvalda yozing:"),
]

MODULES = {
    "m1": dict(
        lead="Sizning GKS arizangiz bir neçta turdagi hujjatdan iborat. Bu modulda ularni bitta jadvalga tuşirasiz, apostil zanjirini rejalaysiz, tavsiya beruvçini tanlaysiz va til rejasini tuzasiz. Uç trek uçun umumiy.",
        weeks="1–2",
        lessons=[
            dict(min=10, kind="Jadval",
                 hook="Ariza vaqtida yuborildi, lekin attestatga apostil qöyilmagan edi. Bunday ariza mazmuni öqilmasdan qaytarilişi mumkin. <b>Bu darsda</b> yöriqnomadagi har hujjatni bitta jadvalga tuşirasiz.",
                 main="""<p>GKS hujjatlari ikki guruhga bölinadi:</p>
<ol><li><b>Formalar</b>: ariza, şaxsiy bayonot, öquv rejasi, tavsiya xati, GKS kelişuvi, tibbiy anketa, maʼlumotlarga rozilik. Ularni siz töldirasiz, apostilsiz topşiriladi.</li>
<li><b>Rasmiy guvohnomalar</b>: fuqarolik, diplom yoki attestat, transkript. Ular apostil yoki konsullik tasdiği bilan topşiriladi.</li></ol>
<p>Hamma hujjatni bitta jadvalda yuriting: nomi, kim beradi, holati, muddati, nusxa soni. Jadval yöriqnomadagi röyxat bilan bandma-band mos bölsin.</p>""",
                 take="<b>Formalar</b> apostilsiz, <b>guvohnomalar</b> apostil bilan. Röyxatni yöriqnomadan bandma-band köçiring.",
                 task=["Öz trekingiz yöriqnomasidagi hujjatlar röyxatini jadvalga köçiring.",
                       "Har hujjat yoniga kim berişini, hozir bor-yöqligini va qaçon tayyor bölişini yozing."]),
            dict(min=12, kind="Yöl xaritasi",
                 hook="Diplomning notarial nusxasi tayyor, lekin GKS yöriqnomasi oddiy va notarial nusxani qabul qilmaydi. Buni muddatga bir hafta qolganda bilsangiz, apostilga vaqt yetmasligi mumkin. <b>Bu darsda</b> har guvohnoma uçun tayyorlaş zanjirini tuzasiz.",
                 main="""<div class="tbl"><table><thead><tr><th>Qadam</th><th>Nima qilinadi</th><th>Xavf</th></tr></thead><tbody>
<tr><td>1. Asl hujjat</td><td>Ism pasport bilan harfma-harf mosligini tekşiring</td><td>Transliteratsiya farqi</td></tr>
<tr><td>2. Tarjima</td><td>Ingliz tiliga tasdiqlangan tarjima: fan nomi, baho şkalasi, daraja nomi</td><td>Fan va daraja nomi xato</td></tr>
<tr><td>3. Apostil</td><td>my.gov.uz yoki Davlat xizmatlari markazi</td><td>Keç boşlaş</td></tr>
<tr><td>4. Nusxa</td><td>Neçta asl va nusxa kerakligini yöriqnomadan aniqlang</td><td>Asl örniga nusxa yuboriş</td></tr>
</tbody></table></div>
<p>Apostilning özi tez, undan oldingi qadamlar haftalab çözilişi mumkin. <b>Ariza oynasidan kamida 2 oy oldin</b> boşlang.</p>""",
                 take="Har guvohnoma: asl → tarjima → <b>apostil</b>. Oddiy va notarial nusxa ötmaydi.",
                 task=["Har rasmiy hujjat uçun zanjir yozing: asl → tarjima → apostil → nusxa soni.",
                       "Har qadamga sana qöying."]),
            dict(min=12, kind="Yutuqlar varaqasi",
                 hook="GKS da tavsiya xati bitta. Uni sizni kam taniydigan dekan yozsa, xat umumiy çiqadi va komissiyaga sizning işingiz körinmaydi. <b>Bu darsda</b> tavsiya beruvçini tanlab, unga yutuqlar varaqasini ([[brag sheet]]) tayyorlaysiz.",
                 main="""<p>Tavsiya beruvçini tört savol bilan tekşiring:</p>
<ol><li><b>Yaqinlik</b>: sizni qança vaqt va qaysi işda kuzatgan?</li>
<li><b>Aniq dalil</b>: sizning bitta aniq işingizni misol qila oladimi?</li>
<li><b>Tegişlilik</b>: uning fani sizning yönalişingizga yaqinmi?</li>
<li><b>Işonçlilik</b>: forma va muddatga rioya qila oladimi?</li></ol>
<p>Ariza oynasidan <b>6–8 hafta oldin</b> söraşni boşlang. Rozilik olgaç, varaqa, forma va muddatni bitta xatda yuboring.</p>""",
                 take="Tavsiya beruvçini lavozimiga qarab tanlamang. Sizni yaqindan biladigan va <b>aniq misol</b> keltira oladigan odamni tanlang.",
                 task=["3 ta nomzodni tört savol böyiça 0–3 ball bilan baholang.",
                       "Eng yuqori ball olganiga 1 sahifalik yutuqlar varaqasini yozing."]),
            dict(min=10, kind="Til rejasi",
                 hook="Koreys tilini bilmasangiz ham GKS ga topşira olasiz: stipendiyaga bir yillik til kursi kiradi. TOPIK esa ball qöşadi va til yilini qisqartirişi mumkin. <b>Bu darsda</b> qaysi tilga kuç berişni hal qilasiz.",
                 main="""<div class="tbl"><table><thead><tr><th>Holatingiz</th><th>Sizga</th></tr></thead><tbody>
<tr><td>Ariza oynasigaça 6 oydan köp vaqt bor</td><td>TOPIK 3 ni nişon qiling</td></tr>
<tr><td>STEM, ingliz tilidagi dastur, ingliz tili kuçli</td><td>IELTS yoki TOEFL ni mustahkamlang, koreys tilini til yilida</td></tr>
<tr><td>Ikkalasi ham yöq, vaqt kam</td><td>Bitta tilni tanlang</td></tr>
</tbody></table></div>
<p>Ariza kuni sertifikat <b>amal qilişini</b> tekşiring.</p>""",
                 take="Bitta tilni tanlang va unga <b>imtihon sanasini</b> qöying.",
                 task=["Joriy koreys va ingliz tili darajangizni yozing.",
                       "Maqsad sertifikat va imtihon sanasini belgilang."]),
        ],
        next="""<h2>Keyingi qadam</h2>
<div class="mv-k"><b>Sizda tayyor:</b> hujjatlar nazorat jadvali. Bu jadval M2 da universitet tanlovini tekşirişda kerak böladi.</div>
<p>M2 da 3 ta universitetni tanlab, har biriga moslik dalilini yozasiz. Universitet tanlovi tavsiya beruvçi va til rejangizga ham taʼsir qiladi.</p>
<ul class="mv-lock"><li>2.1 GKS universitetlari tizimi</li><li>2.2 Saralangan röyxat</li><li>2.3 Ilmiy moslik</li><li>2.4 Köp uçraydigan xatolar</li></ul>
<div class="mv-row"><a class="btn btn-p" href="gks-lab-o.html?m=m2">M2 ga ötiş →</a></div>
<p class="mv-small">M1 va M2 bitta bosqiçda: “1 ta bosqiç” tarifida ikkalasi ham oçiq.</p>""",
        prev=("gks-lab-m0.html", "M0"), nextmod=("gks-lab-o.html?m=m2", "M2"),
    ),
    "m2": dict(
        lead="Sizning universitet tanlovingiz GKS qoidalari bilan çeklangan: qaysi yöl, neçta universitet, qaysi turdan. Bu modulda şu qoidalar içida 3 ta tanlov qilib, har birini dalil bilan asoslaysiz. Uç trek uçun umumiy; M3 dan boşlab öz trekingizga ötasiz.",
        weeks="2–3",
        lessons=[
            dict(min=10, kind="Yöl tanlovi",
                 hook="Nomzod 3 ta universitet tanladi, lekin uçalasi ham A turidan edi. Elçixona yölida kamida bittasi B turidan bölişi kerak, şuning uçun bunday tanlov qoidaga mos kelmaydi. <b>Bu darsda</b> ikki ariza yöli va A/B turlarini örganasiz.",
                 main="""<div class="tbl"><table><thead><tr><th></th><th>Elçixona yöli</th><th>Universitet yöli</th></tr></thead><tbody>
<tr><td>Birinçi baholovçi</td><td>Koreya elçixonasi</td><td>Universitet</td></tr>
<tr><td>Universitetlar</td><td>3 tagaça, kamida bittasi B turidan</td><td>Bitta universitet, bitta yönaliş</td></tr>
<tr><td>Kimga qulay</td><td>Universitet tanlovi hali oçiq bölsa</td><td>Universitet (M va D trekida professor ham) aniq bölsa</td></tr>
</tbody></table></div>
<p>B turiga asosan poytaxt hududidan taşqaridagi universitetlar kiradi. Tanlovni fakultet va dastur mazmuniga qarab qiling. Tur röyxatini <b>har yili</b> yangi yöriqnoma ilovasidan oling.</p>""",
                 take="Avval <b>yölni</b> tanlang, keyin universitetlarni şu yöl qoidasi bilan saralang.",
                 task=["Ikki yöldan birini tanlang va sababini bir jumlada yozing.",
                       "Yöriqnoma ilovasidan sohangiz böyiça 6–8 universitetni yozing, har birining turini (A yoki B) belgilang."]),
            dict(min=12, kind="Baholaş jadvali",
                 hook="Ikki nomzod bir xil universitetni tanladi: biri reytingga qarab, ikkinçisi dastur fanlari va öqitiş tiliga qarab. Bayonotda nega aynan şu universitet ekanini faqat ikkinçisi dalil bilan yoza oladi. <b>Bu darsda</b> röyxatingizni 5 mezon bilan baholab, 3 tasini qoldirasiz.",
                 main="""<p>Har universitetni 5 mezon böyiça baholang:</p>
<ol><li><b>Ilmiy moslik</b> (0–3): dastur yoki laboratoriya sizning tajribangizga boğliqmi?</li>
<li><b>Til</b> (0–2): öqitiş tili va sertifikatingiz mos keladimi?</li>
<li><b>Qoida</b> (0 yoki 2): turi va yöl qoidasiga mos keladimi? 0 bölsa, universitet röyxatdan çiqadi.</li>
<li><b>Hayot</b> (0–1): şahar, xarajat va iqlim sizga töğri keladimi?</li>
<li><b>Dalil</b> (0–2): mosligingizni bitta tekşiriladigan jumlada ayta olasizmi?</li></ol>
<p>Ball teng bölsa, ilmiy moslik ustun. Bu jadval Kompas tahlili; rasmiy baholaş mezonlari yöriqnomada.</p>""",
                 take="Qoida mezonidan 0 olgan universitet çiqadi. Qolganidan <b>ilmiy mosligi kuçli</b> 3 tasini oling, kamida bittasi B turidan.",
                 task=["6–8 universitetni 5 mezon böyiça baholang.",
                       "Eng yuqori ball olgan 3 tasini yozing va kamida bittasi B turidan ekanini tekşiring."]),
            dict(min=12, kind="Moslik dalili",
                 hook="“Bu universitet kuçli, şuning uçun tanladim” jumlasini istalgan nomzod yoza oladi. Fakultetdagi aniq fan yoki laboratoriyani nomlagan jumlani esa dasturni öqigan odamgina yozadi. <b>Bu darsda</b> har tanlovingizga bitta tekşiriladigan moslik dalilini yozasiz.",
                 main="""<p>Har universitet uçun uçta manbani öqing:</p>
<ol><li><b>Yöriqnoma ilovasi</b>: GKS uçun oçiq yönalişlar, öqitiş tili, maxsus talablar.</li>
<li><b>Fakultet sahifasi</b>: fanlar röyxati, bitiruv talablari.</li>
<li><b>Treklar böyiça</b>: U trekida 1–2-kurs fanlari; M va D trekida laboratoriya va professorlarning sönggi 3 yildagi maqolalari.</li></ol>
<p>Keyin bitta jumla yozing: <b>“Fakultetdagi X laboratoriyasi (yoki fani) Y bilan şuğullanadi; mening Z tajribam şunga yaqin.”</b> Jumlada havola, fan yoki maqola nomi bölsin.</p>""",
                 take="Moslik dalili <b>tekşiriladigan</b> bölsin: havola, fan yoki maqola nomi bilan.",
                 task=["Uç tanlovingizning har biri uçun uçta manbani öqing.",
                       "Har biriga bitta jumlalik moslik dalilini havolasi bilan yozing."]),
            dict(min=10, kind="Filtr", t="Koʻp uchraydigan xatolar", short="Xatolar",
                 hook="Bayonotdagi universitet nomi almaştirilgan, lekin bir jumlada eski universitet nomi qolib ketgan. Bitta şunday xato arizaning qolgan mazmuniga ham işonçni kamaytiradi. <b>Bu darsda</b> uç tanlovingizni 6 ta xato böyiça tekşirasiz.",
                 main="""<div class="tbl"><table><thead><tr><th>Xato</th><th>Tuzatiş</th></tr></thead><tbody>
<tr><td>Şablon matn</td><td>Har tanlovga alohida moslik dalili (2.3)</td></tr>
<tr><td>Mubolağa</td><td>Sifat örniga fakt yozing</td></tr>
<tr><td>Dalilsiz daʼvo</td><td>Har raqam yoniga hujjat</td></tr>
<tr><td>Format xatosi</td><td>Forma şablonida yozing, hajmni yöriqnoma bilan soliştiring</td></tr>
<tr><td>Keç hujjat</td><td>M1 jadvalidagi sanalarga amal qiling</td></tr>
<tr><td>Yönaliş uzilişi</td><td>Diplom, dastur va maqsad bir-biriga ulansin</td></tr>
</tbody></table></div>
<p>Jadval Kompas tahlili: NIIED rad sabablari röyxatini eʼlon qilmaydi. Har band yöriqnoma talabiga boğliq.</p>""",
                 take="Har hujjat topşirişdan oldin <b>6 xato filtridan</b> ötadi.",
                 task=["Uç tanlovingizni filtrdan ötkazing: har biri uçun bitta xavf va uning oldini oliş yölini yozing."]),
        ],
        next="""<h2>Keyingi qadam</h2>
<div class="mv-k"><b>Sizda tayyor:</b> hujjatlar nazorat jadvali (M1) va universitet tanlovingiz (M2<span data-ucount></span>). I bosqiç şu bilan tugadi.</div>
<p>II bosqiçda trekingizning M3 moduli oçiladi. Unda tanlagan universitetlaringizga mos keladigan dalillaringizni yiğasiz.</p>
<p data-mine hidden><b>M0 dagi javobingiz böyiça sizning trekingiz oçiq turibdi.</b></p>
<details class="mv-trk" data-trk="u"><summary>Trek U: Bakalavr · M3-U Nomzod profili</summary>
<ul class="mv-lock"><li>3.1 Potensial qanday isbotlanadi?</li><li>3.2 Qiziqişning kelib çiqişi</li><li>3.3 Baholarni taqdim etiş</li><li>3.4 Zaif tomonlarni boşqariş</li></ul>
<div class="mv-row"><a class="btn btn-p" href="gks-lab-o.html?m=m3-u">M3-U ga ötiş →</a></div></details>
<details class="mv-trk" data-trk="m"><summary>Trek M: Magistratura · M3-M Maqsad va tajriba</summary>
<ul class="mv-lock"><li>3.1 Bakalavrdan magistraturaga</li><li>3.2 Dalillar inventari</li><li>3.3 Akademik CV</li><li>3.4 Yönaliş özgarişini asoslaş</li></ul>
<div class="mv-row"><a class="btn btn-p" href="gks-lab-o.html?m=m3-m">M3-M ga ötiş →</a></div></details>
<details class="mv-trk" data-trk="d"><summary>Trek D: PhD · M3-D Ilmiy yönaliş</summary>
<ul class="mv-lock"><li>3.1 PhD nomzodi nimani taklif qiladi?</li><li>3.2 Ilmiy portfel auditi</li><li>3.3 PhD darajasidagi CV</li><li>3.4 Magistrlik işidan doktorlik yönalişiga</li></ul>
<div class="mv-row"><a class="btn btn-p" href="gks-lab-o.html?m=m3-d">M3-D ga ötiş →</a></div></details>
<p class="mv-small">“1 ta bosqiç” tarifida II bosqiç yangi tölov bilan 30 kunga oçiladi. “Töliq dastur”da hamma modul oçiq.</p>
<script>(function(){
function ucount(){var n=(window.KG&&KG.S&&KG.S.notes)||{};if(!window.KG){try{n=(JSON.parse(localStorage.getItem("kompas_gks_m2_v1")||"{}").notes)||{};}catch(e){}}
var c=0;["u1","u2","u3"].forEach(function(k){if(n[k]&&String(n[k]).trim())c++;});var el=document.querySelector("#keyingi [data-ucount]");if(el)el.textContent=c?": "+c+" / 3 ta yozilgan":"";}
try{var a=JSON.parse(localStorage.getItem("kompas_gks_m0_v1")||"{}");var d=(a.ans||{}).deg;var el=d&&document.querySelector("#keyingi [data-trk="+JSON.stringify(d)+"]");
if(el){el.classList.add("mv-mine");el.setAttribute("open","");var m=document.querySelector("#keyingi [data-mine]");if(m)m.hidden=false;}}catch(e){}
ucount();document.addEventListener("input",function(){setTimeout(ucount,500);});document.addEventListener("change",function(){setTimeout(ucount,500);});
})();</script>""",
        prev=("gks-lab-o.html?m=m1", "M1"), nextmod=("#keyingi", "Trekingiz: M3"),
    ),
}


# ── M3 v2 (2026-11-29): II bosqich, uch trek ──
NEXT_JS = """<script>(function(){
var K=%KEY%,F=%F%;function c(){var n=(window.KG&&KG.S&&KG.S.notes)||{};if(!window.KG){try{n=(JSON.parse(localStorage.getItem(K)||"{}").notes)||{};}catch(e){}}
var k=0;F.forEach(function(f){if(n[f]&&String(n[f]).trim())k++;});var el=document.querySelector("#keyingi [data-fcount]");if(el)el.textContent=k+" / "+F.length;}
c();document.addEventListener("input",function(){setTimeout(c,500);});document.addEventListener("change",function(){setTimeout(c,500);});
})();</script>"""

def nxt(key, fields, have, m4_name, m4_lessons, m4_href, m4_label):
    lis = "".join(f"<li>{x}</li>" for x in m4_lessons)
    js = NEXT_JS.replace("%KEY%", '"' + key + '"').replace("%F%", "[" + ",".join('"%s"' % f for f in fields) + "]")
    return f"""<h2>Keyingi qadam</h2>
<div class="mv-k"><b>Sizda tayyor:</b> {have} Vositada töldirilgan maydonlar: <span data-fcount></span>. II bosqiç şu bilan tugadi.</div>
<p>III bosqiçda <b>{m4_name}</b> oçiladi. Unda şu modulda yiğgan dalillaringizdan asosiy hujjatni yozasiz.</p>
<ul class="mv-lock">{lis}</ul>
<div class="mv-row"><a class="btn btn-p" href="{m4_href}">{m4_label} ga ötiş →</a></div>
<p class="mv-small">“1 ta bosqiç” tarifida III bosqiç yangi tölov bilan 30 kunga oçiladi. “Töliq dastur”da hamma modul oçiq. Trekni almaştirmoqçi bölsangiz, <a href="https://t.me/yordam_klab_bot" target="_blank" rel="noopener">Telegram orqali</a> yozing: admin almaştirib beradi.</p>
{js}"""

STAR_MAIN = """<div class="tbl"><table><thead><tr><th>Qism</th><th>Savol</th></tr></thead><tbody>
<tr><td><b>Vaziyat</b></td><td>Qayerda, qaçon, qanday şaroitda?</td></tr>
<tr><td><b>Vazifa</b></td><td>Sizdan nima talab qilingan?</td></tr>
<tr><td><b>Harakat</b></td><td>Aynan siz nima qildingiz?</td></tr>
<tr><td><b>Natija</b></td><td>Nima özgardi: raqam, mukofot, mahsulot?</td></tr>
</tbody></table></div>
<p>Harakatni “men” bilan yozing: jamoa işida ham sizning hissangiz körinsin. Natija tekşiriladigan bölsin: sertifikat, havola yoki rahbar tasdiği bilan.</p>"""

M3 = {
 "m3-u": dict(
  lead="Bakalavr nomzodidan tadqiqot kutilmaydi, lekin ösiş va qiziqiş dalili kutiladi. Bu modulda sizning şaxsiy bayonotingiz uçun material yiğasiz: nima qilgansiz, qiziqiş qayerdan kelgan, baholaringiz nimani körsatadi.",
  weeks="2",
  lessons=[
   dict(min=10, kind="STAR yozuvi", t="Potensial qanday isbotlanadi?",
        hook="“Men masʼuliyatli va tirişqoqman” jumlasini deyarli har nomzod yozadi. Bitta aniq voqea, raqam va natija esa komissiya esida qoladi. <b>Bu darsda</b> tajribalaringizni tekşiriladigan dalilga aylantirasiz.",
        main=STAR_MAIN.replace("</p>", " Dalilni olimpiada, mustaqil loyiha, onlayn kurs, jamoaviy taşabbus yoki oilaviy masʼuliyatdan izlang.</p>"),
        take="Har tajriba: <b>Vaziyat → Vazifa → Harakat → Natija</b>. Natija tekşiriladigan bölsin.",
        task=["Kamida 3 ta tajribangizni STAR şaklida yozing.", "Har biri yoniga tasdiqlovçi hujjatni qöşing: sertifikat, havola yoki rahbar."]),
   dict(min=12, kind="Profil izohi",
        hook="Baholovçi sizning yölingizni körişi kerak: qayerdan qayerga ketyapsiz va bu yöl Koreyadagi dasturga qanday ulanadi? <b>Bu darsda</b> şu yölni bitta paragrafga yozasiz.",
        main="""<p>Profil izohi tört qismdan iborat:</p>
<ol><li><b>Bugungi nuqta</b>: daraja, soha, eng kuçli dalilingiz.</li>
<li><b>Yöl</b>: 2–3 bosqiç, har birida nima örgangansiz.</li>
<li><b>Böşliq</b>: hali nimani bilmaysiz yoki qila olmaysiz.</li>
<li><b>Keyingi qadam</b>: Koreyadagi dastur şu böşliqni qanday yopadi.</li></ol>
<p>Qiziqiş qayerdan kelganini “kuzatuv → savol → harakat” zanjiri bilan körsating. “Bolaligimdan orzu qilardim” kabi umumiy boşlanişdan qoçing.</p>""",
        take="Şaxsiy bayonot va öquv rejasi şu paragrafga <b>tayanadi</b>. Har jumlasi dalil bilan bölsin.",
        task=["Profil izohini 120–180 sözda yozing.", "Har jumla yoniga uni tasdiqlaydigan dalilni belgilang."]),
   dict(min=12, kind="Mini-test",
        hook="Baholovçi Özbekiston baholaş tizimini bilmasligi mumkin. Şkalasi körsatilmagan “4.6” raqami eng kuçli dalilingizni noaniq qilib qöyadi. <b>Bu darsda</b> bahoingizni GKS talabi bilan soliştirasiz.",
        main="""<p>2027 GKS-U va 2026 GKS-G yöriqnomalarida quyidagilardan bittasi talab qilinadi:</p>
<ol><li>100 ballik şkalada <b>80</b> va undan yuqori;</li>
<li>sinf (kurs) böyiça <b>yuqori 20 foiz</b> içida;</li>
<li>CGPA kamida <b>2.64/4.0</b>, 2.80/4.3, 2.91/4.5 yoki 3.23/5.0.</li></ol>
<p>Bahoni asl şkalada yozing: “4.6/5.0”. Özingiz boşqa şkalaga aylantirmang: konvertatsiyani taʼlim muassasasi tasdiqlaydi.</p>""",
        take="Talabning <b>bitta</b> şartiga mos kelişingiz kerak. Baho asl şkalada, konvertatsiya muassasa tasdiği bilan.",
        task=["Qaysi şart bilan talabga javob berasiz (80/100, 20 foiz yoki CGPA)?", "Buni qaysi hujjat tasdiqlaşini yozing."]),
   dict(min=10, kind="Zaif tomon",
        hook="Past baho, böş yil yoki yönaliş özgarişini yaşirsangiz, komissiya uni hujjatlardan baribir köradi va özi izoh topadi. <b>Bu darsda</b> zaif tomoningizga qisqa va halol javob yozasiz.",
        main="""<p>Zaif tomonga uç qadamli javob:</p>
<ol><li><b>Fakt</b>: nima bölgan, qisqa va aniq.</li>
<li><b>Tuzatiş</b>: nima qildingiz va qanday natija bilan.</li>
<li><b>Hozirgi dalil</b>: muammo takrorlanmasligini körsatadigan yangi fakt.</li></ol>
<p>Masalan: “Oiladagi vaziyat sababli bir semestr baholarim pasaygan; keyingi 3 semestr örtaçasi tiklangan (transkript).” Bayonotda bunga bir-ikki jumla yetadi.</p>""",
        take="Zaif tomon: <b>fakt → tuzatiş → hozirgi dalil</b>. Yaşirmang, lekin markazga ham qöymang.",
        task=["Profilingizdagi bitta zaif nuqtani aniqlang.", "Uç qadamli javobini 60–100 sözda yozing."]),
  ],
  next=nxt("kompas_gks_m3u_v1", ["tl", "weak", "prof"], "faoliyat vaqt çiziği, profil izohi va zaif tomon javobi.",
           "M4-U Şaxsiy bayonot",
           ["4.1 GKS şaxsiy bayonoti formasi", "4.2 Şaxsiy tajriba → Dalil → Maqsad → Dasturga moslik", "4.3 Birinçi qoralama", "4.4 Tahrir", "4.5 Özaro tahrir va yakuniy versiya"],
           "gks-lab-o.html?m=m4-u", "M4-U"),
  prev=("gks-lab-o.html?m=m2", "M2"), nextmod=("#keyingi", "Keyingi: M4-U"),
 ),
 "m3-m": dict(
  lead="Magistratura nomzodi öquv rejasi bilan baholanadi, öquv rejasi esa sizning tajribangizga tayanadi. Bu modulda yönalişingizni bir jumlada yozasiz, dalillaringizni yiğasiz va akademik CV tayyorlaysiz.",
  weeks="2",
  lessons=[
   dict(min=12, kind="Yönaliş bayoni",
        hook="“Koreyada magistraturada öqimoqçiman” deb yozadigan nomzod köp. Komissiya esa boşqa savolga javob izlaydi: aynan nimani örganmoqçisiz va nega hozir? <b>Bu darsda</b> javobni bakalavr işlaringizdan topasiz.",
        main="""<p>Bakalavr yillaringizdagi işlarni yonma-yon qöying: kurs işlari, bitiruv işi, amaliyot, işdagi loyihalar. Bir mavzu yoki usul 2–3 marta qaytadimi? Şu takror sizning yönalişingizning eng işonçli dalili.</p>
<p>Keyin bitta jumla yozing:</p>
<p><b>“Men [soha] böyiça [aniq yönaliş]ni örganmoqçiman, çunki [bakalavrdagi iş] davomida [oçiq qolgan savol]ga duç keldim; [dastur] uni [fan yoki laboratoriya] orqali yopadi.”</b></p>
<p>Qavslarni öz faktlaringiz bilan töldiring.</p>""",
        take="Magistratura arizasi “<b>nimani örganaman va nega hozir</b>” savoliga javob beradi.",
        task=["Bakalavr işlaringizni röyxat qiling va takrorlanuvçi mavzuni toping.", "Yönaliş bayonini bir jumlada yozing."]),
   dict(min=10, kind="STAR yozuvi",
        hook="Kurs işi, bitiruv işi va amaliyotingiz bor, lekin ular arizada “qatnaşganman” degan bir qator bölib qolsa, komissiya sizning hissangizni körmaydi. <b>Bu darsda</b> har tajribani tekşiriladigan dalilga aylantirasiz.",
        main=STAR_MAIN.replace("</p>", " Dalilni kurs işi, bitiruv işi, laboratoriya, amaliyot va taqdimotlardan izlang.</p>"),
        take="Har tajriba: <b>Vaziyat → Vazifa → Harakat → Natija</b>. Natija tekşiriladigan bölsin.",
        task=["Kamida 3 ta tajribangizni STAR şaklida yozing.", "Har biri yoniga tasdiqlovçi hujjatni qöşing."]),
   dict(min=12, kind="Mini-test",
        hook="Komissiya CV ni oçganda taʼlim pastda, bitiruv işi umuman yöq bölsa, asosiy savolga javob topa olmaydi: bu odam magistraturaga tayyormi? <b>Bu darsda</b> iş rezyumesini akademik CV ([[academic CV]]) ga aylantirasiz.",
        main="""<p>Akademik CV böyimlari tartibi:</p>
<ol><li><b>Taʼlim</b>: daraja, universitet, yillar, baho asl şkalada, bitiruv işi va rahbar, 4–6 tegişli kurs.</li>
<li><b>Tadqiqot va loyiha tajribasi</b>: STAR yozuvlaringizdan, natija raqam bilan.</li>
<li><b>Naşr va taqdimotlar</b> (bölsa).</li>
<li><b>Mukofotlar</b>.</li>
<li><b>Könikma va tillar</b>: sertifikat ball va sana bilan.</li></ol>
<p>Hajm odatda 2 sahifagaça. CV dagi har maʼlumot GKS formalaridagi maʼlumot bilan bir xil bölsin.</p>""",
        take="Akademik CV <b>taʼlimdan</b> boşlanadi va har qatori tekşiriladigan dalil.",
        task=["Vositada CV ning taʼlim va tajriba böyimlarini ingliz tilida yozing."]),
   dict(min=10, kind="Köprik",
        hook="Geologiyadan maʼlumotlar fani magistraturasiga ötmoqçimisiz? Komissiya avval “bu odam yangi sohani uddalaydimi?” deb söraydi. <b>Bu darsda</b> javobni oldindan yozib qöyasiz.",
        main="""<p>Yönaliş özgarişini uç qism bilan asoslang:</p>
<ol><li><b>Olib keladigan könikma</b>: eski sohadan yangisiga ötadigan aniq bilim yoki usul.</li>
<li><b>Böşliq</b>: yangi soha uçun hali yetişmaydigan asos.</li>
<li><b>Qilingan qadamlar</b>: böşliqni yopiş uçun ötgan kurs, sertifikat yoki loyiha.</li></ol>
<p>Yönaliş özgarmagan bölsa, “çuqurlaştiriş” bayonini yozing: bakalavrda nima örgandingiz va magistraturada qaysi qismini çuqurlaştirasiz.</p>""",
        take="Köprik: <b>könikma, böşliq, qilingan qadamlar</b>. Dalil yöq bölsa, avval dalil yarating.",
        task=["Yönaliş özgarişini asoslaydigan yoki çuqurlaştiriş bayonini 80–120 sözda yozing."]),
  ],
  next=nxt("kompas_gks_m3m_v1", ["s1", "s2", "bridge"], "yönaliş bayoni, STAR dalillari va akademik CV.",
           "M4-M Öquv rejasi",
           ["4.1 Nega öquv rejasi markaziy hujjat", "4.2 Tadqiqot savolini şakllantiriş", "4.3 Adabiyot bilan işlaş minimumi", "4.4 Töliq öquv rejasi", "4.5 Tahrir va özaro tahrir"],
           "gks-lab-o.html?m=m4-m", "M4-M"),
  prev=("gks-lab-o.html?m=m2", "M2"), nextmod=("#keyingi", "Keyingi: M4-M"),
 ),
 "m3-d": dict(
  lead="PhD trekida sizni kiçik tadqiqotçi sifatida baholaşadi. Bu modulda ilmiy portfelingizni tekşirasiz, PhD darajasidagi CV yozasiz va magistrlik işingizdan doktorlik savollarini çiqarasiz.",
  weeks="2–3",
  lessons=[
   dict(min=10, kind="Qiymat", t="PhD nomzodi nimani taklif qiladi?",
        hook="Magistratura nomzodi “örganmoqçiman” deydi. PhD nomzodidan professor boşqa narsani kutadi: laboratoriyaga qanday usul, maʼlumot va iş qobiliyati olib kelasiz? <b>Bu darsda</b> şu savolga javob yozasiz.",
        main="""<p>Laboratoriyaga olib keladigan qiymatingiz uç band böyiça:</p>
<ol><li><b>Usul</b>: mustaqil bajara oladigan aniq usul yoki vosita.</li>
<li><b>Maʼlumot yoki hudud</b>: laboratoriyada yöq, lekin sizda rasmiy kiriş imkoni bor maʼlumot.</li>
<li><b>Mustaqillik</b>: öz savolingizni qöyib, loyihani oxirigaça yetkazganingiz dalili.</li></ol>
<p>2026 GKS-G da PhD 1 yil til kursi va 3 yil öqişdan iborat. Har bandni hujjat yoki naşr bilan isbotlay olmasangiz, uni yozmang: suhbatda texnik savollar beriladi.</p>""",
        take="PhD nomzodi laboratoriyaga <b>usul, maʼlumot va mustaqillik</b> olib keladi. Har band dalil bilan.",
        task=["Qiymatingizni uç band böyiça yozing.", "Har bandga dalil qöşing: naşr, kod, sertifikat yoki rahbar."]),
   dict(min=12, kind="Mini-test",
        hook="Naşrlaringiz bor, lekin ular CV da holati va hissangiz körsatilmagan holda tartibsiz tursa, kuçli iş ham körinmay qoladi. <b>Bu darsda</b> ilmiy portfelingizni bitta jadvalga keltirasiz.",
        main="""<p>Har element uçun: nima, qaçon, qanday holatda va sizning hissangiz.</p>
<ol><li><b>Naşrlar</b>: mualliflar, yil, sarlavha, jurnal, DOI; holati: çop etilgan, qabul qilingan yoki körib çiqilmoqda.</li>
<li><b>Konferensiyalar</b>: faqat haqiqatda taqdim etilgani.</li>
<li><b>Preprint</b>: taqriz qilinmagani aniq aytiladi.</li>
<li><b>Magistrlik işi</b>: mavzu, rahbar, asosiy natija.</li>
<li><b>Kod va maʼlumotlar</b>: hissangiz aniq bölganlari.</li></ol>
<p>Naşr bölmasa ham topşiriş mumkin: unda magistrlik işi va ilmiy reja sifati oğirroq vazn oladi.</p>""",
        take="Portfelda har element <b>holati va hissangiz</b> bilan. “Körib çiqilmoqda”ni “çop etilgan” deb yozmang.",
        task=["Portfel jadvalini töldiring: element, maʼlumot, holat, sizning hissangiz."]),
   dict(min=10, kind="CV",
        hook="PhD CV sida naşr va usullar birinçi sahifada körinişi kerak. Ular ikkinçi sahifaning oxirida qolsa, professor ularga yetib bormasligi mumkin. <b>Bu darsda</b> CV böyimlarini PhD tartibida joylaysiz.",
        main="""<p>PhD CV böyimlari tartibi:</p>
<ol><li><b>Taʼlim</b>: magistratura (dissertatsiya, rahbar), bakalavr; baho asl şkalada.</li>
<li><b>Tadqiqot qiziqişlari</b>: 2–3 qator, ilmiy rejangiz atamalarida.</li>
<li><b>Naşrlar</b>: bitta iqtibos uslubida, ismingiz qalin, holati bilan.</li>
<li><b>Konferensiyalar</b>.</li>
<li><b>Tadqiqot tajribasi</b>: loyiha, rol, usul, natija.</li>
<li><b>Metodik könikmalar</b>: “mustaqil işlataman” yoki “tanişman” darajasi bilan.</li></ol>
<p>CV dagi har naşr va könikma ilmiy reja va tavsiya xati bilan bir xil bölsin. Buni M5-D da tekşirasiz.</p>""",
        take="PhD CV: taʼlim, qiziqişlar, <b>naşrlar</b>, konferensiyalar, tajriba, <b>metodik könikmalar</b>.",
        task=["Vositada CV ning naşrlar va metodik könikmalar böyimlarini yozing."]),
   dict(min=12, kind="Savollar",
        hook="Eng işonçli doktorlik savoli köpinça magistrlik işingiz tugagan joydan boşlanadi: siz javob bera olmagan savol yoki işingizdagi çeklov. <b>Bu darsda</b> 3 ta potensial doktorlik savolini yozasiz.",
        main="""<p>Magistrlik işingizni tört yöl bilan kengaytiring:</p>
<ol><li><b>Çeklov</b>: işingizda nima ölçanmadi yoki soddalaştirildi?</li>
<li><b>Javobsiz savol</b>: natijalar qaysi yangi savolni tuğdirdi?</li>
<li><b>Kölam</b>: natija boşqa hudud, vaqt yoki maʼlumotda işlaydimi?</li>
<li><b>Usul</b>: yangi usul natijani yaxşilaydimi?</li></ol>
<p>Har savolga kerakli maʼlumot va usulni, Koreyadagi qaysi laboratoriya şu usulda işlaşini (M2 dan) yozing. Bittasini asosiy deb tanlang, qolganlari professor bilan suhbat uçun.</p>""",
        take="Doktorlik savoli magistrlik işining <b>çeklovi, savoli, kölami yoki usulidan</b> çiqadi. Uçta savol, bittasi asosiy.",
        task=["3 ta potensial doktorlik savolini yozing va har birining manbasini belgilang.", "Bittasini asosiy deb tanlang."]),
  ],
  next=nxt("kompas_gks_m3d_v1", ["val", "port", "qs"], "laboratoriyaga qiymatingiz, portfel auditi va 3 ta doktorlik savoli.",
           "M4-D Ilmiy reja",
           ["4.1 Tuzilma: Muammo → Yeçim → Yangilik → Taʼsir", "4.2 Muammo va adabiyotdagi böşliq", "4.3 Metodologiya", "4.4 Yangilik va taʼsir", "4.5 Vaqt va resurs rejasi", "4.6 Tahrir va özaro tahrir"],
           "gks-lab-o.html?m=m4-d", "M4-D"),
  prev=("gks-lab-o.html?m=m2", "M2"), nextmod=("#keyingi", "Keyingi: M4-D"),
 ),
}

MODULES.update(M3)
