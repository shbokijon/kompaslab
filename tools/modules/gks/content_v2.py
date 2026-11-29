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
