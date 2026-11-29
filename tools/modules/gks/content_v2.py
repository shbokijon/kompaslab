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
<div class="mv-k"><b>Bu modul natijasi:</b> {have} Vositada töldirilgan maydonlar: <span data-fcount></span>. II bosqiç şu bilan tugadi.</div>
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


# ── M4 v2 (2026-11-29): III bosqich, uch trek ──
def nxt_p(key, fields, have, done, nextph, mname, mdesc, lessons, href, label):
    lis = "".join(f"<li>{x}</li>" for x in lessons)
    js = NEXT_JS.replace("%KEY%", '"' + key + '"').replace("%F%", "[" + ",".join('"%s"' % f for f in fields) + "]")
    return f"""<h2>Keyingi qadam</h2>
<div class="mv-k"><b>Bu modul natijasi:</b> {have} Vositada töldirilgan maydonlar: <span data-fcount></span>. {done} bosqiç şu bilan tugadi.</div>
<p>{nextph} bosqiçda <b>{mname}</b> oçiladi. {mdesc}</p>
<ul class="mv-lock">{lis}</ul>
<div class="mv-row"><a class="btn btn-p" href="{href}">{label} ga ötiş →</a></div>
<p class="mv-small">“1 ta bosqiç” tarifida {nextph} bosqiç yangi tölov bilan 30 kunga oçiladi. “Töliq dastur”da hamma modul oçiq.</p>
{js}"""

RUBRIC_NOTE = "Tahrirçi har mezonga ball va bitta izoh beradi, matnni qayta yozmaydi. Izohni qabul qilasizmi yoki yöqmi, sababini tahrir qaydiga yozasiz."

M4 = {
 "m4-u": dict(
  lead="Bakalavr trekida komissiya sizni asosan şaxsiy bayonot orqali taniydi. Bu modulda sizning bayonotingizni M3-U dagi dalillardan qurasiz va baholaş mezoni bilan tahrir qilasiz.",
  weeks="3",
  lessons=[
   dict(min=10, kind="Forma",
        hook="Köp nomzod bayonotni erkin insho kabi yozadi va formadagi savollarning yarmiga javob bermaydi. Baholovçi esa aynan şu savollar böyiça öqiydi. <b>Bu darsda</b> forma bandlarini dalillaringizga bölib çiqasiz.",
        main="""<ol><li>Şaxsiy bayonot GKS formalaridan biri: 2027 GKS-U da <b>2-forma</b>.</li>
<li>2027 GKS-U yöriqnomasiga köra ingliz yoki koreys tilida yoziladi.</li>
<li>Bandlar va hajm çegarasi forma şablonining özida. Avval şablonni yuklab oling.</li></ol>
<p>Har bosqiçda (elçixona, NIIED, universitet) baholovçi bitta savolga javob izlaydi: bu odam Koreyada öqişni uddalaydimi va stipendiyani maqsadiga işlatadimi?</p>""",
        take="Bayonot <b>forma savollariga</b> javob beradi. Şablon va hajm çegarasini avval öqing.",
        task=["Forma şablonidagi bandlarni köçiring.", "Har bandga M3-U dagi qaysi dalil javob berişini yozing."]),
   dict(min=12, kind="Tuzilma",
        hook="Tuzilmasiz bayonot xotiralar röyxatiga aylanadi va baholovçi asosiy fikrni topa olmaydi. <b>Bu darsda</b> bayonotni tört qismga bölib, har qismga material tanlaysiz.",
        main="""<div class="tbl"><table><thead><tr><th>Qism</th><th>Savol</th><th>Material</th></tr></thead><tbody>
<tr><td>Şaxsiy tajriba</td><td>Siz kimsiz, qaysi savol sizni harakatga keltiradi?</td><td>M3 profil izohi</td></tr>
<tr><td>Dalil</td><td>Buni nima isbotlaydi?</td><td>2–3 STAR yozuvi</td></tr>
<tr><td>Maqsad</td><td>Öqişdan keyin nima qilasiz?</td><td>Aniq soha yoki lavozim</td></tr>
<tr><td>Dasturga moslik</td><td>Nega Koreya, nega şu dastur?</td><td>M2 moslik dalili</td></tr>
</tbody></table></div>
<p>“Nega Koreya” savoliga sohadagi aniq fakt, dasturdagi aniq fan va qaytgandan keyingi reja bilan javob bering. Madaniy qiziqişga bir jumla yetadi.</p>""",
        take="Tört qism: <b>şaxsiy tajriba, dalil, maqsad, dasturga moslik</b>. Har qism dalilga tayanadi.",
        task=["Har qism uçun 2–3 jumlalik skelet yozing.", "Har jumla yoniga qaysi dalilga tayanişini qavsda belgilang."]),
   dict(min=15, kind="Qoralama",
        hook="Birinçi qoralamaning vazifasi töliq bölişi: tahrir faqat bor matn ustida işlaydi. <b>Bu darsda</b> skeletni töliq matnga aylantirasiz.",
        main="""<ol><li>Har qismni bitta paragrafga aylantiring, birinçi jumla qismning asosiy fikri.</li>
<li>Har paragrafda kamida bitta aniq fakt: raqam, nom yoki sana.</li>
<li>Paragraflarni ulang: oldingi dalil keyingi maqsadga qanday olib keladi?</li>
<li>Bir ötirişda yozing, tahrirni ertaga qoldiring.</li></ol>
<p>Iqtibos, luğat taʼrifi yoki “bolaligimdan” bilan boşlamang. Boşlaniş sizning savolingiz yoki aniq voqea bölsin. Matnning mazmuni va voqealari sizniki bölişi şart: intervyuda ular haqida söraşadi.</p>""",
        take="Qoralama: har qism bir paragraf, har paragrafda <b>bitta aniq fakt</b>. Avval töliq, keyin yaxşi.",
        task=["Vositadagi bayonot quruvçida töliq birinçi qoralamani yozing.", "Forma hajm çegarasini tekşiring."]),
   dict(min=12, kind="Mini-test",
        hook="“Juda”, “eng”, “katta iştiyoq” sözlaridan baholovçi siz haqingizda hech narsa bilib olmaydi. <b>Bu darsda</b> har sifat örniga fakt qöyasiz.",
        main="""<p>Tahrirni uç marta, har safar bitta maqsad bilan qiling:</p>
<ol><li><b>Mazmun</b>: har paragraf forma bandiga javob beradimi? Dalilsiz daʼvo bormi?</li>
<li><b>Aniqlik</b>: sifat va umumiy iboralarni faktga almaştiring.</li>
<li><b>Til</b>: grammatika, uzun jumlalar, takrorlar. Ovoz çiqarib öqing.</li></ol>
<p>Masalan: “I am extremely passionate about energy” örniga “I built a solar dryer for my family harvest and measured a 30% shorter drying time.”</p>""",
        take="Tahrir: <b>mazmun, aniqlik, til</b>. Tekşirib bölmaydigan daʼvoni öçiring.",
        task=["Qoralamangizdan 5 ta sifat yoki umumiy iborani toping.", "Har birini faktga almaştirib, “oldin → keyin” şaklida yozing."]),
   dict(min=12, kind="Rubrika",
        hook="Siz öz matningizni xotiradan öqiysiz, boşqa odam esa sahifadan. Özaro tahrir siz körmagan böşliqlarni körsatadi. <b>Bu darsda</b> bayonotni 5 mezon bilan baholab, yakuniy versiyaga keltirasiz.",
        main="""<p>Har mezon 0–4 ball:</p>
<ol><li><b>Formaga javob</b>: har bandga aniq javob bor.</li>
<li><b>Dalil</b>: har asosiy daʼvo tekşiriladigan fakt bilan.</li>
<li><b>Izçillik</b>: şaxsiy tajriba → dalil → maqsad → dasturga moslik zanjiri.</li>
<li><b>Dasturga moslik</b>: “nega Koreya, nega şu dastur” aniq.</li>
<li><b>Til</b>: tuşunarli, xatosiz, mubolağasiz.</li></ol>
<p>""" + RUBRIC_NOTE + "</p>",
        take="Yakuniy versiya <b>5 mezon</b> bilan baholanadi. Matnni faqat siz özgartirasiz.",
        task=["Bayonotingizni 5 mezon böyiça özingiz baholang.", "Bitta odamga özaro tahrirga bering va tahrir qaydini yozing."]),
  ],
  next=nxt_p("kompas_gks_m4u_v1", ["b1", "b2", "b3", "b4", "full"], "şaxsiy bayonotning tört qismi va töliq matni.", "III", "IV",
             "M5-U Öquv rejasi, topşiriş va intervyu", "Unda öquv rejasini yozasiz, paketni yiğasiz va intervyuga tayyorlanasiz.",
             ["5.1 Bakalavr öquv rejasi", "5.2 Paketni yiğiş va nazorat", "5.3 Intervyu", "5.4 Natijadan keyin"],
             "gks-lab-o.html?m=m5-u", "M5-U"),
  prev=("gks-lab-o.html?m=m3-u", "M3-U"), nextmod=("#keyingi", "Keyingi: M5-U"),
 ),
 "m4-m": dict(
  lead="Magistratura trekida komissiya sizni asosan öquv rejasi orqali baholaydi. Bu modulda tadqiqot savolini toraytirasiz, adabiyotdan böşliqni topasiz va til yili bilan birga semestrlar böyiça sizning rejangizni yozasiz.",
  weeks="3–4",
  lessons=[
   dict(min=10, kind="Forma", t="Nega o'quv rejasi markaziy hujjat?",
        hook="Şaxsiy bayonot “nega” savoliga javob beradi, öquv rejasi “qanday” savoliga. Baholovçi rejaga qarab sizning uddalaşingizni tasavvur qiladi. <b>Bu darsda</b> reja formasidagi bandlarni tekşirasiz.",
        main="""<div class="tbl"><table><thead><tr><th>Kuçsiz</th><th>Kuçli</th></tr></thead><tbody>
<tr><td>“Koreys tilini örganaman”</td><td>Til yilida qaysi daraja va qaçon (TOPIK sanasi)</td></tr>
<tr><td>Fanlarni umumiy sanaş</td><td>Dasturdan aniq fanlar va ular nimaga kerak</td></tr>
<tr><td>“Ilmiy iş qilaman”</td><td>Savol, usul, laboratoriya, semestr böyiça bosqiç</td></tr>
<tr><td>“Vatanimga xizmat qilaman”</td><td>Qaysi sohada, qanday lavozimda, qanday loyiha bilan</td></tr>
</tbody></table></div>""",
        take="Öquv rejasi “<b>qanday</b>” savoliga javob beradi: aniq vaqt, aniq fan, aniq keyingi qadam.",
        task=["Öquv rejasi formasidagi bandlarni köçiring.", "Har band yoniga javobingiz bor-yöqligini belgilang: ha, qisman yoki yöq."]),
   dict(min=12, kind="Savol",
        hook="“Sunʼiy intellektni örganmoqçiman” degan jumla mavzuni aytadi, lekin savolni aytmaydi. Komissiya javob beriladigan savolni körmoqçi. <b>Bu darsda</b> mavzudan aniq savolga ötasiz.",
        main="""<p>Zanjir: soha → mavzu → savol. Masalan:</p>
<ol><li><b>Soha</b>: gidrogeologiya.</li>
<li><b>Mavzu</b>: yer osti suvlarining şörlaniși.</li>
<li><b>Savol</b>: Sirdaryo havzasida yer osti suvi şörlanişini mavjud kuzatuv maʼlumotlari bilan qaysi usul eng aniq bashorat qiladi?</li></ol>
<p>Yaxşi savol <b>ölçanadigan</b>, dastur muddatida <b>javob beriladigan</b> va kimgadir <b>foydali</b>. Rejada uni “dastlabki yönaliş” deb körsating: u laboratoriya bilan muloqotda aniqlaşadi.</p>""",
        take="Mavzudan <b>ölçanadigan savolga</b>: soha → mavzu → savol.",
        task=["Soha → mavzu → savol zanjirini yozing.", "Savolingiz uçta şartga (ölçanadi, javob beriladi, foydali) mos kelişini tekşiring."]),
   dict(min=15, kind="Adabiyot",
        hook="“Bu sohada tadqiqot kam” deb yoziş oson, isbotlaş qiyin. Böşliqni körsatiş uçun kamida 10–15 manbani öqigan bölişingiz kerak. <b>Bu darsda</b> 12 manbali röyxatni boşlaysiz.",
        main="""<ol><li><b>Qidiruv</b>: Google Scholar, universitet kutubxonasi, oçiq bazalar, tanlagan laboratoriyaning naşrlari. Kalit söz: mavzu + usul + hudud.</li>
<li><b>Tez öqiş</b> (15–20 daqiqa): annotatsiya, rasm va jadvallar, xulosadagi çeklovlar.</li>
<li><b>Röyxat</b>: har manbaga savol, usul, natija, çeklov va sizning savolingizga aloqasi, bir jumladan.</li></ol>
<p>Böşliqni 2–3 manbaga tayanib bir jumlada yozing. Har manbani DOI yoki rasmiy sahifa orqali tekşiring: AI vositalari baʼzan mavjud bölmagan maqolani “topadi”.</p>""",
        take="10–15 manba, har biri <b>tekşirilgan</b>; böşliq 2–3 manbaga tayanadi.",
        task=["Vositada kamida 12 manbali annotatsiyalangan röyxatni boşlang.", "Böşliqni bir jumlada, 2–3 manbaga tayanib yozing."]),
   dict(min=15, kind="Mini-test",
        hook="Reja boşlanğiç nuqtadan manzilgaça yöl. Ikkalasi aniq bölmasa, oradagi qadamlar havoda qoladi. <b>Bu darsda</b> töliq öquv rejasini tört qism bilan yozasiz.",
        main="""<ol><li><b>Hozirgi holat</b>: bugun nimani bilasiz va qila olasiz (M3 dalillari).</li>
<li><b>Böşliq</b>: maqsadga yetiş uçun nima yetişmaydi.</li>
<li><b>Strategiya</b>: dasturdagi qaysi fan yoki laboratoriya böşliqni yopadi (M2 dalili).</li>
<li><b>Vaqt</b>: til yili va har semestrda nima qilinadi.</li></ol>
<p>2026 GKS-G da magistratura <b>1 yil til + 2 yil</b>. TOPIK 5 yoki 6 bilan til kursidan ozod bölasiz. Rejadagi fan va laboratoriyalar universitetning rasmiy öquv rejasidan bölsin.</p>""",
        take="<b>Hozirgi holat → Böşliq → Strategiya → Vaqt</b>: har qism oldingisidan kelib çiqadi.",
        task=["Vositada töliq öquv rejasini yozing: fon, savol, metod, semestrlar, natija, uzoq muddatli maqsad."]),
   dict(min=12, kind="Rubrika",
        hook="Öquv rejasini birinçi bölib sohangizni bilmaydigan elçixona xodimi öqişi mumkin. U tuşunmasa, reja keyingi bosqiçdagi mutaxassisga yetib bormasligi mumkin. <b>Bu darsda</b> rejani ikki xil öquvçi bilan sinaysiz.",
        main="""<p>Sohangizni bilmaydigan odamga rejani öqitib, uç savol bering: nimani örganmoqçiman, nega, qanday? Javob bera olmasa, matnda atama köp yoki zanjir uzilgan.</p>
<p>Keyin 5 mezon böyiça 0–4 ball qöying:</p>
<ol><li><b>Forma</b>: har bandga javob, hajm içida.</li>
<li><b>Savol</b>: ölçanadigan va muddatida javob beriladigan.</li>
<li><b>Dasturga moslik</b>: aniq fan yoki laboratoriya nomi bilan.</li>
<li><b>Vaqt jadvali</b>: har davrga ölçanadigan natija.</li>
<li><b>Tuşunarlilik</b>: mutaxassis bölmagan öquvçi uç savolga javob beradi.</li></ol>""",
        take="Mutaxassis bölmagan öquvçi testi va <b>5 mezonli</b> baholaş. Matnni faqat siz özgartirasiz.",
        task=["Rejani 5 mezon böyiça özingiz baholang.", "Bitta odamga özaro tahrirga bering va tahrir qaydini yozing."]),
  ],
  next=nxt_p("kompas_gks_m4m_v1", ["p1", "p2", "p4", "lit", "pfull"], "öquv rejasi bloklari, semestrlar jadvali va adabiyotlar röyxati.", "III", "IV",
             "M5-M Professor, paket va intervyu", "Unda professorlarni tanlab, ularga xat yozasiz, bayonotni yakunlaysiz va intervyuga tayyorlanasiz.",
             ["5.1 Professorni tanlaş", "5.2 Professorga dastlabki xat", "5.3 GKS-G şaxsiy bayonoti", "5.4 Hujjatlar izçilligini tekşiriş", "5.5 Intervyu va keyingi bosqiç"],
             "gks-lab-o.html?m=m5-m", "M5-M"),
  prev=("gks-lab-o.html?m=m3-m", "M3-M"), nextmod=("#keyingi", "Keyingi: M5-M"),
 ),
 "m4-d": dict(
  lead="PhD trekida asosiy hujjat ilmiy reja, u GKS ning öquv rejasi formasi içida beriladi. Bu modulda sizning rejangizni tört blokda qurasiz, böşliqni manbalar bilan isbotlaysiz va til yilini hisobga olgan vaqt jadvalini tuzasiz.",
  weeks="4–5",
  lessons=[
   dict(min=12, kind="Mini-test",
        hook="GKS formasining bandlari bir tartibni söraydi, ilmiy mantiq esa boşqa tartibni. Ikkalasini moslaştirmasangiz, kuçli ğoya ham bandlar orasida yöqolib qoladi. <b>Bu darsda</b> ilmiy rejani tört blokda formaga joylaysiz.",
        main="""<div class="tbl"><table><thead><tr><th>Blok</th><th>Savol</th><th>Taxminiy uluş</th></tr></thead><tbody>
<tr><td>Muammo</td><td>Nima nomaʼlum va bu kimga muhim?</td><td>~25%</td></tr>
<tr><td>Yeçim</td><td>Qaysi savol, maʼlumot va usul bilan?</td><td>~40%</td></tr>
<tr><td>Yangilik</td><td>Mavjud işlardan nima bilan farq qiladi?</td><td>~15%</td></tr>
<tr><td>Taʼsir</td><td>Natija fan va amaliyotga nima beradi?</td><td>~20%</td></tr>
</tbody></table></div>
<p>Uluşlar Kompas tavsiyasi. Har forma bandiga qaysi blok javob berişini belgilang; forma talabi ustun.</p>""",
        take="Ilmiy reja <b>tört blokdan</b> iborat; bloklar forma bandlariga joylanadi.",
        task=["Forma bandlari va tört blok xaritasini tuzing."]),
   dict(min=15, kind="Adabiyot",
        hook="Doktorlik böşliği “menga qiziq” degan fikrdan boşlanmaydi: uni adabiyot körsatişi kerak. Buning uçun 25–40 manbali baza kerak. <b>Bu darsda</b> bazani boşlab, böşliqni manbalar bilan yozasiz.",
        main="""<p>Baza uç qatlamdan:</p>
<ol><li><b>5–8 ta</b> şarh maqolasi ([[review]]);</li>
<li><b>15–25 ta</b> asosiy iş;</li>
<li><b>5–8 ta</b> sönggi 2 yildagi iş.</li></ol>
<p>Böşliq turlari: boşqa hudud yoki maʼlumot, boşqa usul, qarama-qarşi natija, mualliflar özi aytgan çeklov. “Topilmadi” deyişdan oldin qidiruv sözlaringiz va bazalaringizni yozib qöying. Har manbani DOI orqali tekşiring.</p>""",
        take="25–40 manba <b>uç qatlamda</b>; böşliq turi va uni körsatadigan manbalar aniq.",
        task=["Vositadagi manbalar bazasini boşlang: hozir kamida 15 tasi.", "Böşliqni 2–3 jumlada, manbalarga tayanib yozing."]),
   dict(min=15, kind="Metod",
        hook="Professor ilmiy rejaning metod qismini alohida öqiydi. Savol qiziq bölsa ham, uni amalda qanday bajarişingiz aniq bölmasa, reja işlamaydi. <b>Bu darsda</b> metod qismini besh bandda yozasiz.",
        main="""<ol><li><b>Maʼlumot</b>: qayerdan, qança, qanday ruxsat bilan.</li>
<li><b>Usul</b>: asosiy usul va uni bir-ikki muqobil bilan soliştiriş.</li>
<li><b>Vositalar</b>: dasturlar, asboblar, hisoblaş resurslari.</li>
<li><b>Tekşiriş</b>: natija töğriligini qanday sinaysiz.</li>
<li><b>Xavf va çeklov</b>: nima işlamasligi mumkin va zaxira rejangiz.</li></ol>
<p>Metod laboratoriyaning resurslariga tayansin: kamida bitta aniq asbob yoki maʼlumotni nomi bilan körsating.</p>""",
        take="Metod: <b>maʼlumot, usul, vositalar, tekşiriş, xavf</b>; hammasi laboratoriya resurslariga mos.",
        task=["Metod qismini besh band böyiça yozing.", "Laboratoriyaning kamida bitta aniq resursini nomi bilan körsating."]),
   dict(min=12, kind="Yangilik",
        hook="“Bu iş mamlakatimiz rivojiga katta hissa qöşadi” jumlasini köp reja yozadi va u hech narsani isbotlamaydi. <b>Bu darsda</b> yangilik va taʼsirni aniq va tekşiriladigan qilib yozasiz.",
        main="""<p>Yangilik turini tanlang:</p>
<ol><li><b>Yangi maʼlumot yoki hudud</b>;</li>
<li><b>Yangi usul</b>;</li>
<li><b>Yangi boğlaniş</b>: ikki sohani birlaştiriş;</li>
<li><b>Yangi kölam</b>: kiçik tadqiqotni katta maʼlumotga kengaytiriş.</li></ol>
<p>Yangilikni bir jumlada ayting: “X va Y işlaridan farqli ravişda, bu tadqiqot …”. Taʼsirda kim va qanday foydalanişini yozing. Özbekiston va Koreya aloqasini faqat dalil bilan yozing.</p>""",
        take="Yangilik: tur va 2–3 manba bilan farq. Taʼsir: <b>kim va qanday</b> foydalanadi.",
        task=["Yangilik jumlasini yozing.", "Taʼsir paragrafini yozing: fanga va amaliyotga."]),
   dict(min=12, kind="Gantt",
        hook="PhD 3 yil davom etadi, undan oldin 1 yil til kursi. Vaqt jadvali bölmasa, reja istaklar röyxatiga öxşab qoladi. <b>Bu darsda</b> 4 yillik vaqt jadvalini ([[Gantt chart]]) tuzasiz.",
        main="""<div class="tbl"><table><thead><tr><th>Davr</th><th>Iş</th><th>Natija</th></tr></thead><tbody>
<tr><td>Til yili</td><td>Koreys tili, adabiyot, laboratoriya bilan taniş</td><td>TOPIK maqsadi, şarh qoralamasi</td></tr>
<tr><td>1-yil</td><td>Majburiy kurslar, usulni sinaş</td><td>Pilot natija</td></tr>
<tr><td>2-yil</td><td>Asosiy maʼlumot va tahlil</td><td>Konferensiya, 1-maqola qoralamasi</td></tr>
<tr><td>3-yil</td><td>Yakuniy tahlil, dissertatsiya</td><td>Maqola, himoya</td></tr>
</tbody></table></div>
<p>2026 GKS-G da PhD <b>1 yil til + 3 yil</b>. Universitetning doktorantura talablarini (kurslar, malaka imtihoni, naşr) universitet sahifasidan qöşing.</p>""",
        take="Vaqt jadvali: til yili + 3 yil, har davrda <b>ölçanadigan natija</b> va xavf.",
        task=["Vositada 4 yillik vaqt jadvalini yozing: davr, iş, natija, xavf."]),
   dict(min=12, kind="Rubrika",
        hook="Ilmiy rejani avval sohangizni bilmaydigan odam, keyin mutaxassis öqiydi. Ikkalasiga ham tuşunarli bölişi kerak. <b>Bu darsda</b> rejani 6 mezon bilan baholaysiz.",
        main="""<p>Har mezon 0–4 ball:</p>
<ol><li><b>Forma</b>: har bandga javob, hajm içida.</li>
<li><b>Böşliq</b>: manbalar bilan isbotlangan.</li>
<li><b>Metod</b>: bajariladigan, laboratoriyaga mos, xavf körsatilgan.</li>
<li><b>Vaqt</b>: real, ölçanadigan natijalar bilan.</li>
<li><b>Atamalar</b>: izçil, birinçi uçraşda izohlangan.</li>
<li><b>Iqtiboslar</b>: bitta uslub, har manba tekşirilgan.</li></ol>
<p>""" + RUBRIC_NOTE + "</p>",
        take="<b>6 mezonli</b> baholaş, ikki xil öquvçi, tahrir qaydi. Reja sizniki: suhbatda har jumlasini himoya qilasiz.",
        task=["Rejani 6 mezon böyiça baholang.", "Bitta mutaxassisga özaro tahrirga bering va tahrir qaydini yozing."]),
  ],
  next=nxt_p("kompas_gks_m4d_v1", ["b1", "b2", "b3", "b4", "lit", "gantt"], "ilmiy rejaning tört bloki, manbalar bazasi va vaqt jadvali.", "III", "IV",
             "M5-D Professor bilan muloqot va yakunlaş", "Unda professorga ilmiy xat yozasiz, onlayn suhbatga tayyorlanasiz va yakuniy paketni yiğasiz.",
             ["5.1 Professor tahlili va ilmiy xat", "5.2 Onlayn ilmiy suhbat", "5.3 Şaxsiy bayonot va hujjatlar izçilligini tekşiriş", "5.4 Intervyu, natija va jönaş"],
             "gks-lab-o.html?m=m5-d", "M5-D"),
  prev=("gks-lab-o.html?m=m3-d", "M3-D"), nextmod=("#keyingi", "Keyingi: M5-D"),
 ),
}
MODULES.update(M4)


# ── M5 v2 (2026-11-29): IV bosqich, dastur yakuni ──
def fin(key, fields, have, back):
    js = NEXT_JS.replace("%KEY%", '"' + key + '"').replace("%F%", "[" + ",".join('"%s"' % f for f in fields) + "]")
    return f"""<h2>Dastur yakuni</h2>
<div class="mv-k"><b>Bu modul natijasi:</b> {have} Vositada töldirilgan maydonlar: <span data-fcount></span>.</div>
<p>Topşirişdan oldin oxirgi tekşiruv:</p>
<ol><li>M1 dagi hujjatlar nazorat jadvali: har hujjat tayyor va apostil qöyilgan.</li>
<li>M2 dagi 6 xato filtri: uç tanlovingiz qoidaga mos.</li>
<li>{back}</li></ol>
<p>Bu siklda topşira olmasangiz yoki rad javobi kelsa, yangi sikl yöriqnomasi çiqqanda M0 ni qayta öting: yoş va daraja şartlari özgarişi mumkin.</p>
<div class="mv-row"><a class="btn btn-p" href="dashboard.html">Mening kabinetim →</a></div>
<p class="mv-small">Savolingiz bölsa, <a href="https://t.me/yordam_klab_bot" target="_blank" rel="noopener">Telegram orqali</a> yozing.</p>
{js}"""

INTERVIEW = """<p>Komissiya intervyuda tört narsani tekşiradi:</p>
<ol><li><b>Mualliflik</b>: hujjatlaringizdagi voqealarni öz sözingiz bilan tuşuntira olasizmi?</li>
<li><b>Aniqlik</b>: nega şu soha, dastur va universitet?</li>
<li><b>Uddalaş</b>: til yili va öqişni qanday ötkazasiz?</li>
<li><b>Maqsad</b>: bitiruvdan keyin bilimni qayerda işlatasiz?</li></ol>
<p>Har javob: birinçi jumlada javob, keyin bitta aniq misol, oxirida dasturga boğlaş. Javobni yodlamang: har savolga 3 ta kalit söz va bitta misolni esda tuting.</p>"""

M5 = {
 "m5-u": dict(
  lead="Oxirgi modulda sizning öquv rejangizni yozasiz, paketni yöriqnoma tartibida yiğasiz, intervyuga tayyorlanasiz va natijadan keyingi yölni rejalaysiz.",
  weeks="3",
  lessons=[
   dict(min=12, kind="Jadval",
        hook="Bakalavr öquv rejasida tadqiqot savoli talab qilinmaydi, lekin “yaxşi öqiyman” jumlasi ham yetmaydi. Komissiya til yilidan bitiruvgaça yölingizni körmoqçi. <b>Bu darsda</b> şu yölni kurslar böyiça yozasiz.",
        main="""<p>Öquv rejasi (2027 GKS-U da <b>3-forma</b>) tört qismdan iborat:</p>
<ol><li><b>Hozirgi holat</b>: kuçli fanlaringiz, til darajangiz, M3-U dagi eng kuçli dalil.</li>
<li><b>Böşliq</b>: maqsadingiz uçun hali yetişmaydigan bilim.</li>
<li><b>Strategiya</b>: dasturdagi aniq fan, töğarak yoki amaliyot bu böşliqni qanday yopadi.</li>
<li><b>Vaqt</b>: til yili va har kurs uçun reja.</li></ol>
<p>2027 GKS-U: <b>1 yil til</b>, keyin yönalişga qarab 4–6 yil bakalavr. Fanlarni universitetning rasmiy öquv rejasidan oling.</p>""",
        take="Reja: <b>hozirgi holat → böşliq → strategiya → vaqt</b>. Fan nomlari rasmiy öquv rejasidan.",
        task=["Vositada öquv rejasi bloklarini töldiring.", "Dasturdan 4–6 fanni nomi bilan yozing va har biri maqsadingizga qanday xizmat qilişini bir jumlada ayting."]),
   dict(min=12, kind="Mini-test",
        hook="Fayllar tartibsiz nomlangan bölsa, tekşiruvçi kerakli hujjatni qidirib vaqt yöqotadi. Tartibli paket ham arizaning bir qismi. <b>Bu darsda</b> paketni yöriqnoma tartibida yiğib, ikkinçi odamga tekşirtirasiz.",
        main="""<ol><li><b>Tartib</b>: yöriqnomadagi raqamlaş böyiça, 1-formadan boşlab.</li>
<li><b>Fayl nomi</b>: Raqam_Familiya_Hujjat, masalan 03_Karimov_StudyPlan.pdf.</li>
<li><b>Skan</b>: aniq, töliq sahifa, muhr körinadi.</li>
<li><b>Imzo va sana</b>: talab qilingan har formada.</li>
<li><b>Asl va nusxa</b>: qaysi biri asl ekanini M1 jadvalidan tekşiring.</li></ol>
<p>Sanalar Koreya vaqtida (KST) beriladi: KST 18:00 Toşkentda 14:00. 2027 GKS-U sanalari ⓘ ostida.</p>""",
        take="Paket <b>yöriqnoma tartibida</b>, fayl nomlari bir xil, har imzo joyida. Topşirişdan oldin ikkinçi odam tekşiradi.",
        task=["Paket röyxatini yozing: raqam, fayl nomi, asl yoki nusxa, holat.", "Ikkinçi tekşiruvçini va sanani belgilang."]),
   dict(min=12, kind="Mashq",
        hook="Tayyorlanmagan javob uzun va aylanma bölib qoladi. Tuzilmali javob 60–90 soniyada asosiy fikr, misol va xulosani beradi. <b>Bu darsda</b> 5 ta asosiy savolga javob tayyorlaysiz.",
        main=INTERVIEW,
        take="Javob: <b>javob → misol → dasturga boğlaş</b>. Yodlamang, kalit sözlar bilan maşq qiling.",
        task=["Vositada 5 asosiy savolga kartoçka yozing.", "Kamida 3 tasini ovoz yozib maşq qiling va nimani özgartirganingizni yozing."]),
   dict(min=10, kind="Reja",
        hook="Bir neçta universitet qabul qilsa, tanlov uçun bir neçta kun beriladi. Oldindan qaror qilmagan nomzod muddatni ötkazib yuborişi mumkin. <b>Bu darsda</b> natija sanalari va jönaş rejasini tuzasiz.",
        main="""<ol><li><b>Sanalar</b>: natija va universitet tanlovi muddatini Toşkent vaqtiga ögirib taqvimga qöying (2027 GKS-U sanalari ⓘ ostida).</li>
<li><b>Tanlov</b>: bir neçta qabul bölsa, M2 dagi baholaş jadvalingizni qayta köring. Tanlovdan keyin özgartiriş odatda mumkin bölmaydi.</li>
<li><b>Jönaş</b>: taklifnoma, viza, tibbiy hujjat, birinçi haftalar uçun zaxira mablağ.</li>
<li><b>B-reja</b>: rad javobi kelsa, qaysi bosqiçda töxtaganingizni aniqlang va keyingi siklga nima özgarişini yozing.</li></ol>""",
        take="Natija sanalari taqvimda, tanlov mezoni tayyor, <b>B-reja</b> yozilgan.",
        task=["Natija va universitet tanlovi sanalarini Toşkent vaqtiga ögirib yozing.", "Jönaş oldi röyxatini va B-rejangizni yozing."]),
  ],
  next=fin("kompas_gks_m5u_v1", ["p1", "p2", "p3", "pk", "q2"], "öquv rejasi, paket röyxati va intervyu javoblari.",
           "M4-U dagi şaxsiy bayonot va şu moduldagi öquv rejasi bir-biriga zid emasligi tekşirilgan."),
  prev=("gks-lab-o.html?m=m4-u", "M4-U"), nextmod=("dashboard.html", "Kabinet"),
 ),
 "m5-m": dict(
  lead="Oxirgi modulda sizning hujjatlaringiz bir-biriga ulanadi: professorga xat, öquv rejasini takrorlamaydigan şaxsiy bayonot, hamma hujjatda bir xil faktlar va intervyu uçun 60 soniyalik taqdimot.",
  weeks="3",
  lessons=[
   dict(min=12, kind="Tahlil", t="Professorni tanlash",
        hook="Universitet tanlangan, lekin magistraturada kunlaringiz aniq bitta laboratoriyada ötadi. Professorni ismiga qarab tanlasangiz, mavzu sizga mos kelmasligi mumkin. <b>Bu darsda</b> 3–5 professor nomzodini işiga qarab saralaysiz.",
        main="""<p>Har professor uçun tört savol:</p>
<ol><li><b>Laboratoriya sahifasi</b>: hozir qaysi mavzular ustida işlaydi?</li>
<li><b>Sönggi 3 yil naşrlari</b>: qaysi usullar takrorlanadi, sizning savolingizga eng yaqin maqola qaysi?</li>
<li><b>Loyihalar</b>: magistrant uçun joy bölişi mumkinmi?</li>
<li><b>Guruh</b>: xalqaro talabalar bormi, qaysi tilda işlaşadi?</li></ol>
<p>Har universitetdan 1–2 professor, jami 3–5 nomzod. 2026 GKS-G yöriqnomasi professor bilan oldindan aloqani majburiy qilmaydi.</p>""",
        take="Professorni <b>sönggi işlariga</b> qarab tanlang: har nomzodda bitta aniq aloqa nuqtasi bölsin.",
        task=["3–5 professorni jadvalga yozing: universitet, laboratoriya, eng yaqin maqola, aloqa nuqtasi."]),
   dict(min=12, kind="Mini-test",
        hook="Professor köp xat oladi. Uning işini öqimagan nomzodning xati javobsiz qolişi mumkin, aniq maqolasiga tayangan xat esa öqiladi. <b>Bu darsda</b> ikki professorga alohida xat yozasiz.",
        main="""<p>Xat 120–200 söz, beş qismdan:</p>
<ol><li><b>Mavzu qatori</b>: aniq, masalan “Prospective GKS-G applicant: groundwater modelling”.</li>
<li><b>Kimsiz</b>: bir jumla.</li>
<li><b>Nega u</b>: uning bitta aniq maqolasi va sizning qiziqişingiz.</li>
<li><b>Dalil</b>: eng kuçli tegişli tajribangiz.</li>
<li><b>Savol</b>: laboratoriyada şu sikl uçun örin bormi?</li></ol>
<p>Javob bölmasa, 7–10 iş kunidan keyin bitta eslatma yuboring. Qabul yoki stipendiya vaʼdasini sörmang: qarorni komissiya qiladi.</p>""",
        take="Har professorga <b>alohida xat</b>, uning aniq işiga tayanib. Bitta eslatmadan keyin töxtang.",
        task=["2 professor uçun alohida xat qoralamasini ingliz tilida yozing (120–200 söz)."]),
   dict(min=12, kind="Bayonot",
        hook="Magistratura nomzodi köpinça öquv rejasini bayonotda qayta yozadi va bayonotning asosiy savoliga javob qolmaydi. <b>Bu darsda</b> öquv rejasini takrorlamaydigan bayonot yozasiz.",
        main="""<div class="tbl"><table><thead><tr><th>Şaxsiy bayonot</th><th>Öquv rejasi</th></tr></thead><tbody>
<tr><td>Kim va nega: motivatsiya, dalil, Koreya tanlovi</td><td>Nima va qanday: öqiş va tadqiqot rejasi</td></tr>
<tr><td>Ötmiş va hozirgi kun</td><td>Kelajak</td></tr>
</tbody></table></div>
<p>Bayonotni tört qismda yozing: şaxsiy tajriba, dalil, maqsad, dasturga moslik (M4-U andozasi). Forma bandlari va hajm çegarasi şablonda.</p>""",
        take="Bayonot öquv rejasini <b>takrorlamaydi</b> va unga zid ham kelmaydi.",
        task=["Bayonotning tört qismi uçun skelet yozing va töliq matnni vositaga kiriting.", "Öquv rejasi bilan takrorlanayotgan joylarni belgilang va olib taşlang."]),
   dict(min=10, kind="Tekşiruv",
        hook="Bayonotda “tadqiqotçi bölaman”, öquv rejasida “xalqaro kompaniyada menejer” deb yozilsa, komissiya ikkalasiga ham işonmaydi. <b>Bu darsda</b> hamma hujjatlaringizdagi faktlarni soliştirasiz.",
        main="""<div class="tbl"><table><thead><tr><th>Fakt</th><th>Qayerda tekşiriladi</th></tr></thead><tbody>
<tr><td>Ism, sana, baho, daraja nomi</td><td>Ariza formasi, CV, transkript, tavsiya xati</td></tr>
<tr><td>Soha, yönaliş, dastur nomi</td><td>Bayonot, öquv rejasi, professorga xat</td></tr>
<tr><td>Tajriba va yutuqlar</td><td>CV, bayonot, yutuqlar varaqasi</td></tr>
<tr><td>Bitiruvdan keyingi maqsad</td><td>Bayonot, öquv rejasi, intervyu taqdimoti</td></tr>
</tbody></table></div>
<p>Hujjatlarni yonma-yon qöyib, har faktni bir rang bilan belgilang. Farq bölsa, bittasini tuzating.</p>""",
        take="Har fakt hamma hujjatda <b>bir xil</b>. Maqsad bitta, asosiy va zaxira variant bilan.",
        task=["Tekşiruv jadvalini töldiring: har fakt qaysi hujjatlarda bor va mos keladimi."]),
   dict(min=12, kind="Taqdimot",
        hook="Magistratura intervyusida birinçi savol köpinça şu böladi: “Tadqiqotingizni qisqaça tuşuntiring.” Javobni bir daqiqaga sığdira olmasangiz, keyingi savollarga vaqt qolmaydi. <b>Bu darsda</b> 60 soniyalik taqdimot tayyorlaysiz.",
        main="""<p>60 soniya tört qismga bölinadi:</p>
<ol><li><b>Muammo</b> (15 s): nima nomaʼlum.</li>
<li><b>Savol va usul</b> (20 s): aniq savolingiz va yondaşuvingiz.</li>
<li><b>Nega şu dastur</b> (15 s): laboratoriya yoki fan nomi bilan.</li>
<li><b>Keyin</b> (10 s): natija kimga foyda beradi.</li></ol>
<p>Boşqa savollarga ham şu tartib: javob, bitta misol, dasturga boğlaş. Rad javobi kelsa, qaysi bosqiçda töxtaganingizni aniqlab, keyingi sikl uçun B-reja yozing.</p>""",
        take="Taqdimot <b>60 soniya</b>: muammo, savol, nega şu dastur, natija. B-reja yozilgan.",
        task=["60 soniyalik taqdimotni yozing va ovoz yozib maşq qiling.", "B-rejangizni yozing."]),
  ],
  next=fin("kompas_gks_m5m_v1", ["mail1", "mail2", "full", "audit", "pitch"], "professorlarga xatlar, şaxsiy bayonot, hujjatlar tekşiruvi va 60 soniyalik taqdimot.",
           "Bayonot, öquv rejasi va professorga xatlardagi faktlar bir xil."),
  prev=("gks-lab-o.html?m=m4-m", "M4-M"), nextmod=("dashboard.html", "Kabinet"),
 ),
 "m5-d": dict(
  lead="Oxirgi modulda professor bilan aloqa, şaxsiy bayonot va yakuniy paket birlaşadi. Sizning hamma hujjatlaringizdagi faktlar bir xil bölişi va suhbatda har jumlani himoya qila olişingiz kerak.",
  weeks="3",
  lessons=[
   dict(min=15, kind="Xat",
        hook="PhD da professor sizning kundalik rahbaringiz böladi. Xatingiz uning işini texnik darajada öqiganingizni körsatişi kerak. <b>Bu darsda</b> professorlarni tahlil qilib, birinçisiga ilmiy xat yozasiz.",
        main="""<p>Avval professor tahlili: naşr mavzusi qayerga siljiyapti, guruhda neçta doktorant bor, laboratoriyada oçiq örin yoki loyiha bormi.</p>
<p>Keyin ilmiy xat, 150–250 söz:</p>
<ol><li><b>Kimsiz</b>: magistr, dissertatsiya mavzusi, asosiy natija.</li>
<li><b>Texnik izoh</b>: uning aniq maqolasiga bitta mazmunli savol yoki izoh.</li>
<li><b>Hamkorlik nuqtasi</b>: sizning usulingiz şu savolga qanday qöşiladi.</li>
<li><b>Sörov</b>: örin bormi, qisqa onlayn suhbat mumkinmi.</li></ol>
<p>Ilova: PhD CV va 1 sahifalik reja konspekti. 3 ta professor, har biriga alohida xat.</p>""",
        take="Xatda professorning <b>aniq maqolasiga</b> texnik izoh va sizning hamkorlik nuqtangiz bölsin.",
        task=["3 professor tahlilini jadvalga yozing.", "Birinçi professorga xat qoralamasini vositada yozing."]),
   dict(min=12, kind="Maşq",
        hook="Professor javob berib, qisqa onlayn suhbat taklif qildi. 20–30 daqiqada u siz bilan 3–4 yil işlay olişini baholaydi. <b>Bu darsda</b> şu suhbatga tayyorlanasiz.",
        main="""<ol><li><b>Uning işlari</b>: sönggi 3 maqolasini qayta öqing, har biridan bitta savol tayyorlang.</li>
<li><b>5 daqiqalik bayon</b>: muammo → savol → usul → nega şu laboratoriya.</li>
<li><b>Tanqidga javob</b>: savolni qayta ayting, javob bering yoki “buni … orqali tekşirgan bölardim” deng.</li>
<li><b>Sizning savollaringiz</b>: doktorantning odatiy haftasi, guruhdagi iş tili, til yilida laboratoriyaga qöşiliş.</li></ol>
<p>Koreya vaqti Toşkentdan 4 soat oldinda. Suhbatdan keyin 24 soat içida qisqa rahmat xati yuboring.</p>""",
        take="Suhbatga <b>uning işlari</b>, 5 daqiqalik bayon va öz savollaringiz bilan boring.",
        task=["5 daqiqalik bayonni yozing va ovoz yozib maşq qiling.", "Professorga beradigan 3 ta savolingizni yozing."]),
   dict(min=12, kind="Tekşiruv",
        hook="PhD nomzodining hujjatlari köp: CV, ilmiy reja, bayonot, tavsiya beruvçiga berilgan varaqa. Ularning birida naşr “çop etilgan”, boşqasida “körib çiqilmoqda” deb yozilsa, işonç yöqoladi. <b>Bu darsda</b> bayonotni yozib, hamma hujjatni soliştirasiz.",
        main="""<p>Bayonot ilmiy rejani takrorlamaydi: u kim va nega degan savolga javob beradi, reja esa nima va qanday degan savolga.</p>
<p>Keyin uçta faktni hamma hujjatda tekşiring:</p>
<ol><li><b>Naşr va holati</b>: CV, ilmiy reja, bayonot.</li>
<li><b>Usul va könikmalar</b>: CV, ilmiy reja, professorga xat.</li>
<li><b>Bitiruvdan keyingi maqsad</b>: bayonot, ilmiy reja, suhbat bayoni.</li></ol>
<p>Farq bölsa, bittasini tuzating: suhbatda har jumlani himoya qilasiz.</p>""",
        take="Bayonot rejani <b>takrorlamaydi</b>; naşr, usul va maqsad hamma hujjatda bir xil.",
        task=["Bayonot skeletini yozing va töliq matnni vositaga kiriting.", "CV, ilmiy reja, bayonot va tavsiya varaqasidagi faktlarni soliştiring."]),
   dict(min=12, kind="Mini-test",
        hook="Bir neçta universitet qabul qilsa, tanlov uçun bir neçta kun beriladi. Oldindan qaror qilmagan nomzod muddatni ötkazib yuborişi mumkin. <b>Bu darsda</b> intervyu, natija va jönaş rejasini tuzasiz.",
        main="""<p>2026 GKS-G da intervyu elçixona yoki universitet bosqiçida böladi, NIIED bosqiçida yöq.</p>
""" + INTERVIEW.replace("<p>Komissiya intervyuda", "<p>Intervyuda komissiya") + """<p>Natija va tanlov sanalarini Toşkent vaqtiga ögiring (2026 GKS-G sanalari ⓘ ostida, 2027 sikli eʼlon qilinmagan).</p>""",
        take="Intervyuga <b>hujjatlaringiz asosida</b> tayyorlaning; natija sanalari taqvimda, B-reja yozilgan.",
        task=["Intervyu uçun 5 asosiy savolga kalit söz va misol yozing.", "Jönaş oldi röyxatini va B-rejani yozing."]),
  ],
  next=fin("kompas_gks_m5d_v1", ["mail1", "consp", "full", "audit", "dep"], "professorga xat, reja konspekti, bayonot, hujjatlar tekşiruvi va jönaş röyxati.",
           "CV, ilmiy reja, bayonot va professorga xatdagi naşr va usullar bir xil."),
  prev=("gks-lab-o.html?m=m4-d", "M4-D"), nextmod=("dashboard.html", "Kabinet"),
 ),
}
MODULES.update(M5)
