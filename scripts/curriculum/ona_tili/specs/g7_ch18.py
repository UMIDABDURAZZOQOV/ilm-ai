"""Ona tili 7-sinf, 18-mavzu: «Sharq taronalari» xalqaro musiqa festivali (PDF 171–178)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 18, "«Sharq taronalari» xalqaro musiqa festivali", "grade7/g7-ch18-sharq-taronalari.json",
      first=34)

D = "ona-tili-7/"
tadbirlar = pic(D + "p171-tadbirlar.webp", 171, "42,402,520,758", raw=True)
festival = pic(D + "p172-festival.webp", 172, "70,108,548,245", raw=True)
sahna = pic(D + "p176-festival-sahnasi.webp", 176, "0,0,595,243", raw=True)

# 34 ─ Ikki nuqta va ko‘p nuqta
lesson(
    "Ikki nuqta va ko‘p nuqta",
    figures=[tadbirlar, festival],
    cards=[
        rule("Ikki nuqta: tasniflashda",
             "Tasniflashda **ikki nuqta** faol qo‘llanadi: tasnif asosini bildiruvchi gapdan keyin ikki nuqta "
             "qo‘yiladi va birliklar sanab chiqiladi. Kirish imtihonlari quyidagi fanlar asosida o‘tkaziladi: "
             "1) ona tili va adabiyot; 2) ingliz tili; 3) mantiq.",
             172, "Tasnif asosini ifodalovchi gapdan keyin ikki nuqta qo‘yiladi"),
        rule("Ko‘p nuqta",
             "Ko‘p nuqta qo‘yiladi: 1) gapning **mazmunan tugallanmaganini** ko‘rsatish uchun: Akobirning "
             "sunnat to‘yini kelasi yili qilsak... 2) gap muallifining **o‘ylanib qolishi, ikkilanishi, "
             "hayajonlanishini** ko‘rsatish uchun: Nima desam ekan... ochig‘i...",
             173, "Gapning mazmunan tugallanmaganini ko‘rsatish uchun"),
        card("«Sharq taronalari»",
             "Festival **1997-yildan** beri **har ikki yilda bir marta** Samarqanddagi **Registon** maydonida, "
             "odatda avgustning ikkinchi yarmida o‘tkaziladi. U YUNESKOning xalqaro madaniy tadbirlari "
             "ro‘yxatiga kiritilgan.",
             176, "1997-yildan buyon har ikki yilda bir marta",
             figs=["p172-festival", "p171-tadbirlar"]),
        card("Festival yo‘nalishlari",
             "Har bir davlat guruhiga **30 daqiqa** beriladi. Ijro yo‘nalishlari: 1) xalq musiqiy ijodiyoti; "
             "2) milliy mumtoz musiqa; 3) zamonaviy musiqa, shu jumladan, estrada asarlari.",
             172, "jami 30 daqiqa belgilangan"),
    ],
    examples=[
        ex("Ikki nuqta qo‘yamiz",
           "«...ishtirokchilar quyidagi yo‘nalishlarda ijro etishlari mumkin 1. Xalq musiqiy ijodiyoti...» "
           "Qayerga ikki nuqta kerak?",
           ["Tasnif asosini bildiruvchi gap «mumkin» bilan tugaydi.", "Undan keyin sanash boshlanadi."],
           "«mumkin» so‘zidan keyin: ...ijro etishlari mumkin:", 172, "yo‘nalishlarda ijro etishlari mumkin"),
        ex("Ko‘p nuqta vazifasi",
           "«Akobirning sunnat to‘yini kelasi yili qilsak...» gapida ko‘p nuqta nimani ko‘rsatadi?",
           ["Gap oxirigacha aytilmagan.", "Fikr davomi yo‘q."],
           "gapning mazmunan tugallanmaganini (1-qoida)", 173,
           "Akobirning sunnat to‘yini kelasi yili qilsak"),
    ],
    qs=[
        ch("Tasnif asosini ifodalovchi gapdan keyin qaysi belgi qo‘yiladi?",
           ["ikki nuqta", "ko‘p nuqta", "tire", "nuqtali vergul"],
           ["Ikki nuqta."],
           172, "Tasnif asosini ifodalovchi gapdan keyin ikki nuqta qo‘yiladi"),
        ch("Gapning mazmunan tugallanmaganini ko‘rsatish uchun qaysi belgi qo‘yiladi?",
           ["ko‘p nuqta", "ikki nuqta", "undov", "vergul"],
           ["Ko‘p nuqta."],
           173, "Gapning mazmunan tugallanmaganini ko‘rsatish uchun"),
        ch("So‘zlovchining o‘ylanib qolishi, ikkilanishi qaysi belgi bilan ko‘rsatiladi?",
           ["ko‘p nuqta", "ikki nuqta", "qavs", "tire"],
           ["Ko‘p nuqta."],
           173, "o‘ylanib qolishi, ikkilanishi, hayajonlanishini"),
        ch("«Sen... sen qo‘riqqa borasan» gapida ko‘p nuqta nimani ko‘rsatadi?",
           ["so‘zlovchining ikkilanishi, hayajoni", "sanashni", "tasnifni", "gap tugaganini"],
           ["Bu — 2-qoida: ikkilanish, hayajon."],
           173, "sen qo‘riqqa borasan"),
        ch("«Poyezdga bilet olib qo‘ygan bo‘lsak, poyezd uch soatdan keyin ketsa...» — ko‘p nuqta nimani "
           "ko‘rsatadi?",
           ["gap mazmunan tugallanmaganini", "hayajonni", "sanashni", "ko‘chirma gapni"],
           ["Fikr oxirigacha aytilmagan — 1-qoida."],
           173, "poyezd uch soatdan keyin ketsa"),
        ch("«Sharq taronalari» festivali qaysi yildan beri o‘tkaziladi?",
           ["1997-yildan", "2013-yildan", "1991-yildan", "2005-yildan"],
           ["1997-yildan buyon."],
           176, "1997-yildan buyon har ikki yilda bir marta"),
        ch("Festival qayerda o‘tkaziladi?",
           ["Samarqanddagi Registon maydonida", "Toshkentda", "Buxoroda", "Xivada"],
           ["Samarqandning Registon maydonida."],
           176, "Samarqandning Registon maydonida o‘tkazish"),
        ch("Festival qanchada bir marta o‘tkaziladi?",
           ["har ikki yilda bir marta", "har yili", "har besh yilda", "har oyda"],
           ["Har ikki yilda bir marta."],
           176, "har ikki yilda bir marta tashkil etiladi"),
        ch("Festival qaysi tashkilotning xalqaro madaniy tadbirlari ro‘yxatiga kiritilgan?",
           ["YUNESKO", "FIFA", "Olimpiya qo‘mitasi", "Qizil Xoch"],
           ["YUNESKO."],
           176, "YUNESKOning xalqaro madaniy tadbirlari"),
        txt("Festivalda har bir davlat guruhi uchun necha daqiqa belgilangan? (raqam)",
            "30", ["Jami 30 daqiqa."],
            172, "jami 30 daqiqa belgilangan"),
    ],
)

# 35 ─ Tadbir tavsifi matni
lesson(
    "Tadbirni tavsiflovchi matn",
    figures=[sahna],
    cards=[
        rule("Tavsiflovchi nutq tuzilishi",
             "**Kirish** — tadbir nomi, vaqti, joyi va sababi. **Asosiy qism** — tayyorgarlik haqida bir "
             "xatboshi, jarayonning borishi haqida bir xatboshi. **Xulosa** — odamlarning his-tuyg‘ulari, "
             "yakuniy fikrlar. O‘zi qatnashgan voqeani so‘zlaganda **o‘tgan zamon** ishlatiladi.",
             174, "Nutq egasi o‘zi qatnashgan voqealar haqida so‘zlab"),
        card("To‘rt xatboshi",
             "1-xatboshi: nom, joy, vaqt, sabab, maqsad. 2-xatboshi: tayyorgarlik (taomlar, dasturxon, bezaklar). "
             "3-xatboshi: tadbirning borishi (kiyimlar, chiqishlar). 4-xatboshi: his-tuyg‘ular va xulosalar.",
             174, "his-tuyg‘ular, fikr-mulohazalar, yakuniy xulosalar"),
        card("Emma Klarkning blogi",
             "Sayyoh Emma Klark festival haqida yozadi. Kirish: mumtoz musiqa shaydosi Samarqandga keldi. Keyin — "
             "tayyorgarlik, ochilish, chiqishlar. Xulosa: «Ana shunday hislar bilan festivalning ochilish "
             "marosimidan chiqib keldim».",
             176, "Men mumtoz musiqa shaydosiman", figs=["p176-festival-sahnasi"]),
        card("Tavsifga ta’sir beruvchi so‘zlar",
             "Badiiy tavsifda **sehr, mahobat, gung, quvonch, shodon, ko‘zqamashtirar, gulduros** kabi so‘zlar "
             "ishlatiladi: ko‘zqamashtirar chiroqlar, gulduros qarsak. Tavsif gazeta, jurnal, TV va radioda, "
             "xat va hikoyalarda uchraydi.",
             174, "sehr mahobat gung quvonch shodon"),
    ],
    examples=[
        ex("Bo‘sh o‘rinni to‘ldiramiz",
           "«Muxlislar ham xuddi sehrlangandek qo‘shiq tugaguncha ... bo‘lib o‘tirishdi.» Mos so‘zni qo‘ying.",
           ["Sehrlangan odam jim qotib qoladi.", "Ro‘yxatda «gung» so‘zi bor."],
           "gung", 174, "qo‘shiq tugaguncha"),
        ex("Qismlarni tartiblaymiz",
           "Emma Klark matnidagi F (kirish), E (tayyorgarlik), A (ochilish), D (chiqishlar), B (xulosa) "
           "qismlarini tartib bilan yozing.",
           ["Kirish — kim, nima uchun keldi.", "Xulosa — his-tuyg‘ular."],
           "F → E → A → D → B", 176, "Samarqandga yetib kelishim bilan festivalga"),
    ],
    qs=[
        ch("Tavsiflovchi nutqning kirish qismida nima ko‘rsatiladi?",
           ["tadbir nomi, vaqti, joyi va sababi", "his-tuyg‘ular", "tadbirning borishi", "taklif va e’tirozlar"],
           ["Kirish: nom, vaqt, joy, sabab."],
           174, "nomi, bo‘lib o‘tish vaqti, joyi va sabablari"),
        ch("Asosiy qism qanday xatboshilardan iborat?",
           ["tayyorgarlik va jarayonning borishi", "faqat xulosa", "faqat nom va sana", "faqat his-tuyg‘ular"],
           ["Tayyorgarlik haqida bir, jarayon haqida bir xatboshi."],
           174, "jarayonning borishi haqida bitta xatboshidan"),
        ch("Xulosa qismida nima bo‘ladi?",
           ["his-tuyg‘ular va yakuniy fikrlar", "tadbir sanasi", "tayyorgarlik", "taomlar ro‘yxati"],
           ["His-tuyg‘ular, mulohazalar, yakuniy fikr."],
           174, "odamlarning his-tuyg‘ulari, mulohazalari"),
        ch("O‘zi qatnashgan voqea haqida so‘zlaganda qaysi zamon ishlatiladi?",
           ["o‘tgan zamon", "kelasi zamon", "hozirgi zamon", "buyruq mayli"],
           ["O‘tgan zamon."],
           174, "o‘tgan zamondan foydalanadi"),
        ch("Emma Klark kim?",
           ["sayyoh", "xonanda", "jurnalist", "tarjimon"],
           ["Emma Klark — sayyoh."],
           176, "Emma Klark, sayyoh"),
        ch("Emma festival haqida qayerdan bilgan?",
           ["internetda 2013-yilgi festivalni ko‘rib", "gazetadan", "do‘stidan", "kitobdan"],
           ["2013-yilgi festivalni internet orqali ko‘rib qolgan."],
           176, "2013-yilgi festivalni internet orqali"),
        ch("Emma Klark matnining kirish qismi qaysi?",
           ["F", "A", "B", "D"],
           ["F: kim, qayerga, nima maqsadda kelgani."],
           176, "Men mumtoz musiqa shaydosiman"),
        ch("Emma Klark matnining xulosa qismi qaysi?",
           ["B", "E", "F", "D"],
           ["B: his-tuyg‘ular va xayrlashuv."],
           175, "Ana shunday hislar bilan festivalning ochilish"),
        ch("Festival ochilishida birinchi bo‘lib kim nutq so‘zladi?",
           ["O‘zbekiston Respublikasi Prezidenti", "YUNESKO bosh direktori", "Emma Klark", "xonanda"],
           ["Birinchi bo‘lib Prezident nutq so‘zladi."],
           175, "Birinchi bo‘lib O‘zbekiston Respublikasi Prezidenti"),
        ch("«Qo‘shiq so‘ngida zalni ... qarsak bosdi» — bo‘sh o‘ringa qaysi so‘z mos?",
           ["gulduros", "gung", "mahobat", "shodon"],
           ["gulduros qarsak."],
           174, "Qo‘shiq so‘ngida zalni"),
    ],
)

sys.exit(finish())
