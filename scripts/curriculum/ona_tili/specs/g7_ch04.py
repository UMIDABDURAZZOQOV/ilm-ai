"""Ona tili 7-sinf, 4-mavzu: Qutb yulduzi (PDF 36–44)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 4, "Qutb yulduzi", "grade7/g7-ch04-qutb.json", first=6)

D = "ona-tili-7/"
osmon = pic(D + "p036-yulduzli-osmon.webp", 36, "55,250,560,760", raw=True)
asboblar = pic(D + "p037-globus-kompas.webp", 37, "40,550,560,668", raw=True)
karvon = pic(D + "p038-karvon.webp", 38, "69,524,547,757", raw=True)
koelo = pic(D + "p040-paulo-koelo.webp", 40, "1")
kutubxona = pic(D + "p040-kutubxona.webp", 40, "0,682,595,842", raw=True)
reja = pic(D + "p042-matn-qismlari.webp", 42, "67,332,560,548", raw=True)
yolchi = pic(D + "p043-yolchi-yulduz.webp", 43, "30,40,565,525", raw=True)
uya = pic(D + "p044-uya.webp", 44, "1")
joya = pic(D + "p044-joya.webp", 44, "2")

# 6 ─ Uyushiq bo‘laklar
lesson(
    "Uyushiq bo‘laklar",
    figures=[osmon, karvon, koelo, kutubxona, reja, yolchi],
    cards=[
        rule("Uyushiq bo‘laklar",
             "Gapda biror bo‘lak bir nechta bo‘lib, o‘zaro teng bog‘lansa, **uyushiq bo‘laklar** deyiladi. Uyda "
             "**Nodira yoki Alimardon** qoladi: 1) ikkalasi ham ega; 2) o‘zaro teng (yoki vositasida) bog‘langan; "
             "3) bitta so‘zga (qoladi) tobelangan.",
             39, "Bunday bo‘laklar uyushiq bo‘laklar (masalan, uyushiq egalar) deyiladi"),
        rule("Qaysi bo‘laklar uyushadi?",
             "Gapning barcha bo‘laklari uyushib kela oladi. Kesimlar: Kenja qizimiz **aqlli, biroq qaysarroq**. "
             "Ikkinchi darajali bo‘laklar: Haydarali **na bozorga, na maktabga, na uyga** bordi. Undalmalar: "
             "**Abbos, Aziza**, bu yoqqa kelinglar.",
             39, "Kenja qizimiz aqlli, biroq qaysarroq"),
        card("Qutb yulduzi",
             "Qutb yulduzi joyidan hech qachon jilmaydi, doim osmonning shimolida turadi — shuning uchun sayyohlar unga "
             "qarab yo‘l topgan, uni «yo‘lchi yulduz» deyishgan. U Katta Ayiq turkumiga kiradi, nuri Yerga 472 yilda "
             "yetib keladi. Yulduz xaritasini chizuvchilar **munajjim** deyilgan.",
             38, "Faqatgina Qutb yulduzi o‘z joyidan hech qachon jilmaydi",
             figs=["p036-yulduzli-osmon", "p038-karvon"]),
        card("«Mening yo‘lchi yulduzim»",
             "Paulo Koelo Borxes bilan uchrashish uchun Rio de Janeyrodan Argentinaga yo‘l oldi, lekin uning oldida "
             "«mum tishlab» qoldi. Muhayyo To‘laganova uchun yo‘lchi yulduz — bolalikdagi kitoblar va o‘qituvchi "
             "ota-onasi.",
             40, "Rio de Janeyrodan Argentinaga yo‘l oldim",
             figs=["p040-paulo-koelo", "p040-kutubxona", "p043-yolchi-yulduz"]),
        card("Tahlil namunasi",
             "«G‘alati o‘yinchoq bo‘lsa kerak, deya **akalarim va men** qotib turardik.» 1. Uyushiq bo‘laklar: "
             "akalarim va men. 2. Vazifasi: ega. 3. Bog‘lovchi vosita: va.",
             42, "Uyushiq bo‘laklarni bog‘lovchi vosita: va", fig="p042-matn-qismlari"),
    ],
    examples=[
        ex("Uyushiq bo‘lakni topamiz",
           "«Oqshom kechasi otamdan urush dahshatlarini, onamdan kitoblar mazmunini tinglardim» gapida qaysi bo‘laklar "
           "uyushgan?",
           ["Ikkalasi ham «nimani?» so‘rog‘iga javob beradi.", "Ikkalasi ham «tinglardim» so‘ziga bog‘langan."],
           "urush dahshatlarini, kitoblar mazmunini — uyushiq to‘ldiruvchilar", 40,
           "onamdan ajoyib kitoblar mazmunini maroq bilan tinglardim"),
    ],
    qs=[
        ch("Uyushiq bo‘laklar qanday bo‘laklar?",
           ["bir xil vazifadagi, o‘zaro teng bog‘langan bo‘laklar", "bir-biriga tobe bo‘laklar",
            "faqat ega va kesim", "gapdan ajralgan so‘zlar"],
           ["Bir xil bo‘lak bir nechta bo‘lib, teng bog‘lansa — uyushiq."],
           39, "Bunday bo‘laklar uyushiq bo‘laklar (masalan, uyushiq egalar) deyiladi"),
        ch("«Uyda Nodira yoki Alimardon qoladi.» Qaysi bo‘laklar uyushgan?",
           ["egalar", "kesimlar", "to‘ldiruvchilar", "undalmalar"],
           ["Nodira, Alimardon — ikkalasi ham ega."],
           39, "Uyda Nodira yoki Alimardon qoladi"),
        ch("«Kenja qizimiz aqlli, biroq qaysarroq.» Qaysi bo‘laklar uyushgan?",
           ["kesimlar", "egalar", "aniqlovchilar", "undalmalar"],
           ["aqlli, qaysarroq — uyushiq kesimlar."],
           39, "Kenja qizimiz aqlli, biroq qaysarroq"),
        ch("«Haydarali na bozorga, na maktabga, na uyga bordi.» Qaysi bo‘laklar uyushgan?",
           ["ikkinchi darajali bo‘laklar", "egalar", "kesimlar", "undalmalar"],
           ["bozorga, maktabga, uyga — ikkinchi darajali bo‘laklar."],
           39, "na bozorga, na maktabga, na uyga bordi"),
        ch("«Abbos, Aziza, bu yoqqa kelinglar.» Qaysi bo‘laklar uyushgan?",
           ["undalmalar", "egalar", "kesimlar", "hollar"],
           ["Abbos, Aziza — uyushiq undalmalar."],
           39, "Abbos, Aziza, bu yoqqa kelinglar"),
        ch("Uyushiq bo‘laklar gapda nechta so‘zga tobelanadi?",
           ["bitta so‘zga", "har biri boshqa so‘zga", "hech bir so‘zga", "ikki so‘zga"],
           ["Uyushiq bo‘laklar bitta so‘zga tobelanadi."],
           39, "3) bitta so‘zga (qoladi so‘ziga) tobelangan"),
        ch("«...deya akalarim va men qotib turardik.» Uyushiq bo‘laklar qaysi vosita bilan bog‘langan?",
           ["va", "yoki", "biroq", "na"],
           ["Bog‘lovchi vosita: va."],
           42, "Uyushiq bo‘laklarni bog‘lovchi vosita: va"),
        ch("Qutb yulduzi qaysi yulduz turkumiga kiradi?",
           ["Katta Ayiq", "Kichik Ayiq", "Hulkar", "Tarozi"],
           ["Qutb yulduzi Katta Ayiq yulduz turkumiga kiradi."],
           38, "Qutb yulduzi Katta Ayiq yulduz turkumiga kiradi"),
        ch("Qutb yulduzining nuri Yerga necha yilda yetib keladi?",
           ["472 yilda", "120 yilda", "10 yilda", "1000 yilda"],
           ["Nurlari Yergacha 472 yilda yetib keladi."],
           38, "Yergacha 472 yilda yetib keladi"),
        ch("Qadimda «munajjim» deb kimlarni atashgan?",
           ["yulduzlarni o‘rganib, xaritasini chizuvchilarni", "dengizchilarni", "karvonboshilarni",
            "kitob ko‘chiruvchilarni"],
           ["Yulduz xaritasini chizuvchilar munajjim deyilgan."],
           38, "Yulduzlarni o‘rganib, ularning xaritasini chizib beradigan kishilarni"),
    ],
)

# 7 ─ Atoqli otlar va o‘zlashma so‘zlar
lesson(
    "Atoqli otlar va o‘zlashma so‘zlar",
    figures=[asboblar, uya, joya],
    cards=[
        rule("Olinma (o‘zlashma) so‘zlar",
             "Boshqa tillardan kirgan so‘zlar **olinma** yoki **o‘zlashma so‘zlar** deyiladi: globus, kompas, "
             "shimol, sharq. **qutb** — Yerning aylanish o‘qi bilan sirti kesishgan nuqta; **kompas** — dunyo "
             "tomonlarini aniqlaydigan asbob; **globus** — Yer sharining kichraytirilgan tasviri; **ufq** — osmon "
             "bilan yerning tutashgan chizig‘i.",
             37, "Boshqa tillardan kirgan so‘zlar olinma yoki o‘zlashma so‘zlar deyiladi", fig="p037-globus-kompas"),
        rule("Atoqli otlar",
             "**Atoqli otlar** — kishilar, predmet, hodisa va joylarga atab qo‘yilgan otlar. Ular bosh harf bilan "
             "yoziladi: shaxs nomlari (Xorxe Luis Borxes, Nikolay Nosov), joy nomlari (Argentina, Rio de Janeyro), "
             "jurnal nomlari («Gulxan», «G‘uncha»).",
             42, "atoqli otlar (kishilar, predmet, hodisa va joylarga atab qo‘yilgan otlar)"),
        card("Matndagi so‘zlar",
             "**supra** — xamir yoyish uchun dasturxonsimon buyum; **tancha** — ichiga cho‘g‘ solinadigan, ustiga "
             "ko‘rpa yopiladigan xontaxta; **kursi** — suyanchiqsiz o‘rindiq; **juldur** — eskirib ketgan; **taskin** — "
             "tasalli; **pinhona** — yashirincha.",
             41, "Kishilardan maxfiy ravishda, birovga bildirmay, yashirincha"),
        card("«Uya» va «uy», «jo‘yali gap»",
             "Qadimgi turkiy tillarda **uya** oila, urug‘, avlod ma’nosini bergan; bugun **uy** ham oila, yurt "
             "ma’nosida keladi. **Jo‘ya** — jo‘yak, ariq. Ma’noli gap — **jo‘yali gap**, mantiqsiz fikr — **nojo‘ya "
             "fikr**: jo‘yasiz ekin unmaganidek, jo‘yasiz gap ham samarasiz (Eshqobil Shukur).",
             44, "Jo‘yasiz ekin unmaydi, tez qurib qoladi", figs=["p044-uya", "p044-joya"]),
    ],
    examples=[
        ex("Guruhga ajratamiz",
           "«Gulxan» qaysi guruhdagi atoqli ot?",
           ["Matnda «Gulxan», «G‘uncha» jurnallari tilga olingan.", "Demak, bu — jurnal nomi."],
           "jurnal nomi", 40, "jurnallarining yangi sonini birinchi bo‘lib o‘qib"),
    ],
    qs=[
        ch("Olinma yoki o‘zlashma so‘zlar qanday so‘zlar?",
           ["boshqa tillardan kirgan so‘zlar", "eskirgan so‘zlar", "sheva so‘zlari", "yangi yasalgan so‘zlar"],
           ["Boshqa tillardan kirgan so‘zlar olinma yoki o‘zlashma so‘zlar."],
           37, "Boshqa tillardan kirgan so‘zlar olinma yoki o‘zlashma so‘zlar deyiladi"),
        ch("Qaysi so‘z darslikda o‘zlashma so‘zga misol qilib berilgan?",
           ["kompas", "chap", "orqa", "tomon"],
           ["Misollar: globus, kompas, shimol, sharq."],
           37, "Misollar: globus, kompas, shimol, sharq"),
        ch("«ufq» so‘zining izohi qaysi?",
           ["osmon bilan yerning tutashgan chizig‘i", "Yer sharining kichraytirilgan tasviri",
            "dunyo tomonlarini aniqlaydigan asbob", "Yer o‘qi va sirtining kesishgan nuqtasi"],
           ["ufq — osmon bilan yerning tutashgan chizig‘i."],
           37, "Osmon bilan yerning o‘zaro tutashgan chizig‘i"),
        ch("«globus» so‘zining izohi qaysi?",
           ["Yer sharining kichraytirilgan tasviri", "dunyo tomonlarini aniqlaydigan asbob",
            "osmon bilan yerning tutashgan chizig‘i", "osmon jismi"],
           ["globus — Yer sharining kichraytirilgan tasviri."],
           37, "Yer sharining kichraytirilgan tasviri"),
        ch("«qutb» so‘zining izohi qaysi?",
           ["Yerning aylanish o‘qi bilan sirti kesishgan nuqta", "eng yorqin yulduz", "dunyoning sharq tomoni",
            "Yer sharining tasviri"],
           ["qutb — Yer o‘qi bilan sirti kesishgan nuqta."],
           37, "Yerning aylanish o‘qi bilan sirti kesishgan nuqta"),
        ch("Atoqli otlar nima?",
           ["kishilar, predmet, hodisa va joylarga atab qo‘yilgan otlar", "bir turdagi narsalarning umumiy nomi",
            "harakat nomlari", "belgi bildiruvchi so‘zlar"],
           ["Atoqli otlar — atab qo‘yilgan nomlar."],
           42, "atoqli otlar (kishilar, predmet, hodisa va joylarga atab qo‘yilgan otlar)"),
        ch("«Rio de Janeyro» qaysi guruhdagi atoqli ot?",
           ["joy nomi", "shaxs nomi", "jurnal nomi", "kitob nomi"],
           ["Rio de Janeyro — shahar, joy nomi."],
           40, "Rio de Janeyrodan Argentinaga yo‘l oldim"),
        ch("«pinhona» so‘zining ma’nosi qaysi?",
           ["yashirincha, birovga bildirmay", "tasalli", "eskirib ketgan", "suyanchiqsiz o‘rindiq"],
           ["pinhona — maxfiy ravishda, yashirincha."],
           41, "Kishilardan maxfiy ravishda, birovga bildirmay, yashirincha"),
        ch("«tancha» nima?",
           ["ichiga cho‘g‘ solinadigan, ko‘rpa yopilgan xontaxta", "xamir yoyiladigan dasturxon",
            "suyanchiqsiz stul", "kitob javoni"],
           ["Tancha ichiga o‘tin yoki ko‘mir cho‘g‘i solinadi."],
           41, "ichiga o‘tin yoki ko‘mir cho‘g‘i solinadi"),
        ch("«jo‘yali gap» iborasi qaysi so‘zdan kelib chiqqan?",
           ["jo‘ya — jo‘yak, ariq", "jo‘ra — do‘st", "joy — o‘rin", "jo‘n — oddiy"],
           ["Dehqonlar poliz arig‘ini «jo‘ya» deyishadi."],
           44, "Dehqonlar poliz arig‘ini"),
    ],
)

sys.exit(finish())
