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
}
