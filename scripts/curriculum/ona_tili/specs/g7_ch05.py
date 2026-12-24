"""Ona tili 7-sinf, 5-mavzu: C vitamini (PDF 45–53)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 5, "C vitamini", "grade7/g7-ch05-vitamin.json", first=8)

D = "ona-tili-7/"
infografika = pic(D + "p045-infografika.webp", 45, "38,340,522,762", raw=True)
yoshlar = pic(D + "p047-yosh-guruhlari.webp", 47, "75,120,475,405", raw=True)
vitamin = pic(D + "p048-vitamin.webp", 48, "305,112,547,316", raw=True)
dorixona = pic(D + "p049-dorixona.webp", 49, "43,310,520,456", raw=True)
dorilar = pic(D + "p050-dorilar.webp", 50, "71,475,547,757", raw=True)
navoiy = pic(D + "p053-navoiy.webp", 53, "42,167,207,384", raw=True)
oila = pic(D + "p053-oila.webp", 53, "365,497,513,680", raw=True)

# 8 ─ Miqdor va tartib sonlar
lesson(
    "Miqdor va tartib sonlar",
    figures=[infografika, yoshlar],
    cards=[
        rule("Miqdor va tartib sonlar",
             "Sonlar **miqdor** yoki **tartibni** bildiradi. Shunga ko‘ra ular ikki guruhga bo‘linadi: "
             "1) **miqdor sonlar** (nechta? qancha?); 2) **tartib sonlar** (nechanchi?).",
             46, "Shunga ko‘ra, ular ikki guruhga bo‘linadi: 1) miqdor sonlar; 2) tartib sonlar"),
        rule("Misollar",
             "Miqdor sonlar: unga **bitta** limon suvini siqib solish mumkin; **100** g na’matak mevasidan "
             "sharbat tayyorladik. Tartib sonlar: insonning **birinchi** ehtiyojlari sirasiga ilm olish kiradi; "
             "**yettinchi** sinfda o‘qiydigan bolalar.",
             46, "Insonning birinchi ehtiyojlari sirasiga ilm olishni ham kiritish kerak"),
        card("C vitamini",
             "C vitamini (askorbin kislotasi) moddalar almashinuvida, to‘qimalar faoliyatida muhim. U qonning "
             "suyulishida ishtirok etadi, virus va bakterial infeksiyalardan himoya qiladi. 100 g mahsulotda: "
             "na’matak — 470 mg, petrushka — 150 mg, limon va Bryussel karami — 120 mg, apelsin — 100 mg, qizil "
             "bulg‘ori — 50 mg.",
             45, "U qonning suyulishida ishtirok etadi", fig="p045-infografika"),
        card("Kundalik me’yor",
             "Bolalar (13 yoshgacha) kuniga 40–50 mg, 19 yoshdan katta ayollar 75 mg, erkaklar 90 mg C vitamini "
             "olishi kerak. Yettinchi sinf o‘quvchilari uchun: o‘g‘il bolalarga 75 mg, qizlarga 65 mg. Odam "
             "organizmi bu vitaminni o‘zi ishlab chiqarmaydi — u faqat ovqat bilan tanaga kiradi.",
             46, "o‘g‘il bolalar uchun 75 mg ni, qizlar uchun esa 65 mg ni tashkil etadi",
             fig="p047-yosh-guruhlari"),
    ],
    examples=[
        ex("Tartib sonni topamiz",
           "«Yettinchi sinfda o‘qiydigan bolalar...» gapidagi «yettinchi» qaysi guruhdagi son?",
           ["«Nechanchi?» so‘rog‘iga javob beradi.", "Narsaning sanoqdagi o‘rnini — tartibini bildiradi."],
           "tartib son", 46, "Yettinchi sinfda o‘qiydigan bolalarning"),
        ex("Miqdor sonni topamiz",
           "«100 g na’matak mevasidan tayyorlangan sharbatni ichdik.» Bu gapdagi son qaysi guruhga kiradi?",
           ["«Qancha?» so‘rog‘iga javob beradi.", "Narsaning miqdorini bildiradi."],
           "miqdor son", 46, "na‘matak mevasidan tayyorlangan sharbatni oilamiz bilan ichdik"),
    ],
    qs=[
        ch("Sonlar ma’nosiga ko‘ra necha guruhga bo‘linadi?",
           ["ikki guruhga: miqdor va tartib sonlar", "uch guruhga", "to‘rt guruhga", "bo‘linmaydi"],
           ["Sonlar miqdor yoki tartibni bildiradi — ikki guruh."],
           46, "Shunga ko‘ra, ular ikki guruhga bo‘linadi"),
        ch("«Unga bitta limon suvini siqib solish mumkin.» «bitta» qaysi son?",
           ["miqdor son", "tartib son", "sifat", "olmosh"],
           ["«bitta» — nechta? so‘rog‘iga javob, miqdor son."],
           46, "unga bitta limon suvini siqib, solish mumkin"),
        ch("«Insonning birinchi ehtiyojlari...» «birinchi» qaysi son?",
           ["tartib son", "miqdor son", "sifat", "ravish"],
           ["«birinchi» — nechanchi? so‘rog‘iga javob, tartib son."],
           46, "Insonning birinchi ehtiyojlari"),
        ch("Qaysi gapda tartib son qatnashgan?",
           ["Salima maktabning 9-sinfida o‘qiydi.", "Unga bitta limon suvini siqdi.",
            "Kuniga 45 mg C vitamini qabul qilish lozim.", "100 g na’matakdan sharbat tayyorladik."],
           ["9-sinf — to‘qqizinchi sinf, tartib son."],
           46, "Salima maktabning 9-sinfida o‘qiydi"),
        ch("C vitaminining fandagi boshqa nomi qaysi?",
           ["askorbin kislotasi", "limon kislotasi", "sut kislotasi", "aminokislota"],
           ["C vitamini (askorbin kislotasi)."],
           45, "C vitamini (askorbin kislotasi)"),
        ch("Infografikaga ko‘ra 100 g na’matakda qancha C vitamini bor?",
           ["470 mg", "150 mg", "120 mg", "50 mg"],
           ["Na’matak — 470 mg, eng boy mahsulot."],
           45, "Na‘matak 470 mg"),
        ch("Yettinchi sinfdagi o‘g‘il bolaning C vitaminiga kunlik ehtiyoji qancha?",
           ["75 mg", "65 mg", "90 mg", "40 mg"],
           ["O‘g‘il bolalar uchun 75 mg, qizlar uchun 65 mg."],
           46, "o‘g‘il bolalar uchun 75 mg ni"),
        txt("Katta yoshli erkaklar bir kunda eng kamida necha mg C vitamini iste’mol qilishi kerak? "
            "(faqat sonni yozing)",
            "90", ["Namuna: erkaklar kuniga eng kamida 90 mg."],
            46, "Katta yoshli erkaklar bir kunda eng kamida 90 mg C vitamini"),
        ch("C vitamini tanaga qanday kiradi?",
           ["faqat ovqat bilan", "organizm o‘zi ishlab chiqaradi", "faqat havo orqali",
            "faqat quyosh nuri orqali"],
           ["Odam organizmi askorbin kislotasini ishlab chiqarmaydi."],
           48, "bu vitamin faqat ovqat bilan tanaga kiradi"),
        ch("C vitamini yetishmasa qaysi belgi kuzatiladi?",
           ["milklar qonashi", "bo‘y tez o‘sishi", "ko‘z o‘tkirlashishi", "soch qorayishi"],
           ["Infografikada: milklar qonashi, uyqusizlik, charchoq, teri qurishi."],
           45, "Milklar qonashi"),
    ],
)

# 9 ─ Sifatlarning tuzilishi va imlosi
lesson(
    "Sifatlarning tuzilishi va imlosi",
    figures=[vitamin, dorixona, dorilar, navoiy, oila],
    cards=[
        rule("Sifatlar tuzilishiga ko‘ra",
             "Sifatlar tuzilishiga ko‘ra **sodda, qo‘shma, juft va takroriy** bo‘ladi. Sodda: sariq, qalin, tinch, "
             "berahm. Qo‘shma: qimmatbaho, shifobaxsh, kamgap. Juft: yaxshi-yomon, maza-bemaza, yakka-yu yagona. "
             "Takroriy: mayda-mayda, oppoq-oppoq, shirin-shirin, yo‘l-yo‘l.",
             51, "Sifatlar tuzilishiga ko‘ra sodda, qo‘shma, juft va takroriy bo‘ladi"),
        rule("Sifatlar imlosi",
             "**Qo‘shma** sifat qismlari **qo‘shib** yoziladi: shifobaxsh, kamquvvat, qimmatbaho. **Juft** va "
             "**takroriy** sifat qismlari **chiziqcha** bilan yoziladi: katta-kichik, turli-tuman; achchiq-achchiq, "
             "barra-barra.",
             51, "Qo‘shma sifat qismlari qo‘shib, juft va takroriy sifat qismlari esa chiziqcha bilan yoziladi"),
        card("Qo‘llash bo‘yicha yo‘riqnoma",
             "Dori yo‘riqnomasida savdo nomi, ta’sir etuvchi modda, dori shakli, tarkibi, tavsifi, saqlash "
             "sharoiti, yaroqlilik muddati, qo‘llanishi va nojo‘ya ta’sirlari yoziladi. «Vitamin C» — chaynaladigan "
             "tabletka, bittasida 300 mg askorbin kislotasi; shifokor retseptisiz beriladi, yaroqlilik muddati 2 yil.",
             48, "Dori shakli: chaynaladigan tabletkalar",
             figs=["p048-vitamin", "p049-dorixona", "p050-dorilar"]),
        card("Yangi so‘zlar",
             "**preparat** — laboratoriya yoki fabrikada tayyorlangan kimyoviy yoki farmatsevtik mahsulot; "
             "**modda** — massaga ega zarralar majmui; **regeneratsiya** — organizmning jarohatlangan a’zo va "
             "to‘qimalarni qayta tiklashi; **doza** — aniq o‘lchovga ega miqdor; **tavsif** — sifat-belgilarning "
             "bayoni, ta’rifi.",
             49, "jarohatlangan a‘zo va to‘qimalarni qayta tiklashi"),
        card("So‘zlar tarixi",
             "«Magazin» ruschaga o‘xshasa-da, asli arabcha «maxazin» bo‘lib, tarkibida «xazina» so‘zi bor; Alisher "
             "Navoiy satrlaridagi «maxzan» ham shu so‘zdan. «Amma» va «amaki» bitta ildizdan o‘sib chiqqan: arabchada "
             "«otaning akasi» ma’nosini bergan (Eshqobil Shukur).",
             53, "bitta ildizdan o‘sib chiqqan bo‘lib", figs=["p053-navoiy", "p053-oila"]),
    ],
    examples=[
        ex("Sifat turini aniqlaymiz",
           "«katta-kichik» qaysi turdagi sifat va qanday yoziladi?",
           ["Ikki zid ma’noli so‘z juftlashgan.", "Juft sifat qismlari chiziqcha bilan yoziladi."],
           "juft sifat, chiziqcha bilan yoziladi", 51, "katta-katta, katta-kichik, kamquvvat"),
        ex("Qo‘shma sifatni yozamiz",
           "«shifo» va «baxsh» qismlaridan tuzilgan sifat qanday yoziladi?",
           ["Bu — qo‘shma sifat.", "Qo‘shma sifat qismlari qo‘shib yoziladi."],
           "shifobaxsh", 51, "Qo‘shma sifatlar: qimmatbaho, shifobaxsh, kamgap"),
    ],
    qs=[
        ch("Sifatlar tuzilishiga ko‘ra necha turga bo‘linadi?",
           ["to‘rt turga: sodda, qo‘shma, juft, takroriy", "ikki turga: tub va yasama",
            "uch turga: sodda, qo‘shma, juft", "besh turga"],
           ["Sodda, qo‘shma, juft va takroriy."],
           51, "Sifatlar tuzilishiga ko‘ra sodda, qo‘shma, juft va takroriy bo‘ladi"),
        ch("«shifobaxsh» tuzilishiga ko‘ra qaysi sifat?",
           ["qo‘shma", "sodda", "juft", "takroriy"],
           ["shifo + baxsh — ikki qismli, qo‘shib yoziladi: qo‘shma sifat."],
           51, "Qo‘shma sifatlar: qimmatbaho, shifobaxsh, kamgap"),
        ch("«mayda-mayda» tuzilishiga ko‘ra qaysi sifat?",
           ["takroriy", "juft", "qo‘shma", "sodda"],
           ["Bir so‘z takrorlangan — takroriy sifat."],
           51, "Takroriy sifatlar: mayda-mayda, oppoq-oppoq"),
        ch("«yaxshi-yomon» tuzilishiga ko‘ra qaysi sifat?",
           ["juft", "takroriy", "qo‘shma", "sodda"],
           ["Ikki har xil so‘z juftlashgan — juft sifat."],
           51, "Juft sifatlar: yaxshi-yomon, maza-bemaza"),
        ch("«berahm» tuzilishiga ko‘ra qaysi sifat?",
           ["sodda", "qo‘shma", "juft", "takroriy"],
           ["Darslikda «berahm» sodda sifatlar qatorida berilgan."],
           51, "Sodda sifatlar: sariq, qalin, tinch, berahm"),
        ch("Qo‘shma sifat qismlari qanday yoziladi?",
           ["qo‘shib", "chiziqcha bilan", "ajratib", "vergul bilan"],
           ["Qo‘shma sifat qismlari qo‘shib yoziladi."],
           51, "Qo‘shma sifat qismlari qo‘shib"),
        txt("Juft va takroriy sifat qismlari qaysi belgi bilan yoziladi? (belgi nomini yozing)",
            "chiziqcha", ["Juft va takroriy sifat qismlari chiziqcha bilan yoziladi."],
            51, "juft va takroriy sifat qismlari esa chiziqcha bilan yoziladi"),
        ch("«Vitamin C» yo‘riqnomasiga ko‘ra dori qaysi shaklda chiqariladi?",
           ["chaynaladigan tabletkalar", "sirop", "ukol", "malham"],
           ["Dori shakli: chaynaladigan tabletkalar."],
           48, "Dori shakli: chaynaladigan tabletkalar"),
        ch("«regeneratsiya» so‘zining ma’nosi qaysi?",
           ["organizmning jarohatlangan a’zo va to‘qimalarni qayta tiklashi", "kuchli hayajonlanish holati",
            "dorining aniq miqdori", "sifat-belgilarning bayoni"],
           ["Regeneratsiya — qayta tiklanish."],
           49, "jarohatlangan a‘zo va to‘qimalarni qayta tiklashi"),
        ch("«Magazin» so‘zi asli qaysi tilga oid?",
           ["arab tiliga", "rus tiliga", "ingliz tiliga", "fransuz tiliga"],
           ["U asli sharqqa oid, ya’ni arabcha «maxazin»."],
           53, "Lekin u asli sharqqa oid, ya‘ni arabcha bo‘lib"),
    ],
)

sys.exit(finish())
