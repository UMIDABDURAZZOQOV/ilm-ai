"""Matematika 1-sinf, 1-qism: 32-41-mavzular (qo'shish va ayirish hadlari, xossalar, ifodalar). PDF 69-88."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(1, 1)
one = B.one

start("math-uz-g1-p1", 4, "Qo‘shish va ayirish: hadlar, xossalar va ifodalar",
      "grade1/g1p1-ch04-qoshish-ayirish-ifodalar.json", first=32)

LT = ["<", ">", "="]
GT = [">", "<", "="]
EQ = ["=", "<", ">"]

# 32-mavzu --------------------------------------------------------------
lesson(
    "Qo‘shish hadlari",
    figures=B.figs(69, 70),
    cards=[
        card("Qo‘shish", "Qo‘shish — amal. U **+** belgisi bilan yoziladi.\n\nqo‘shiluvchi + qo‘shiluvchi = **yig‘indi**",
             69, "Qo'shish - bu amal.", figs=[one(69, 1)]),
        card("Kompyuter dasturi", "Dastur ikki sonni qo‘shadi: 3 va 5 dan 8, 7 va 2 dan 9, 0 va 1 dan 1 hosil bo‘ldi.",
             69, "Oldingizda kompyuter dasturi ochiq turibdi.", figs=[one(69, 2)]),
        card("Kitoblar", "5 ta ko‘k va 3 ta qizil kitob: $5 + 3 = 8$. Qo‘shiluvchilar — 5 va 3, yig‘indi — 8.",
             69, "Kitoblarning o'xshash va farqli tomonlarini", figs=[one(69, 3)]),
    ],
    examples=[
        ex("Kim yaxshiroq hisoblaydi?",
           "Aziz: $8 + 2 = 9$, $3 + 1 + 4 = 9$ deb yozdi. Lola: $6 + 1 = 8$, $4 + 4 = 7$, $2 + 2 + 5 = 10$ deb yozdi. Kim kamroq xato qildi?",
           ["To‘g‘risi: $8 + 2 = 10$, $3 + 1 + 4 = 8$. Azizda 2 ta xato.",
            "To‘g‘risi: $6 + 1 = 7$, $4 + 4 = 8$, $2 + 2 + 5 = 9$. Lolada 3 ta xato."],
           "Aziz", 70, "Aziz va Lolaning bajargan"),
    ],
    qs=[
        num("Dasturga 3 va 5 kiritildi. Natija qanday?", "8", ["$3 + 5$.", "8."], 69,
            "Oldingizda kompyuter dasturi ochiq turibdi.", fig=one(69, 2)),
        num("Qo‘shiluvchilar 5 va 4. Yig‘indi nechaga teng?", "9", ["$5 + 4$.", "9."], 69, "Jadvalni to'ldiring."),
        num("Rasmda nechta ko‘k kitob bor?", "5", ["Ko‘k kitoblarni sanaymiz.", "5 ta."], 69,
            "Kitoblarning o'xshash va farqli tomonlarini", fig=one(69, 3)),
        num("5 ta vertolyotdan 3 tasi uchib ketdi. Nechta qoldi?", "2", ["$5 - 3$.", "2 ta."], 70,
            "Misol tuzing va uni yeching.", fig=one(70, 1)),
        ch("Aziz $8 + 2 = 9$ deb yozdi. To‘g‘ri javob qaysi?", ["10", "9", "6"],
           ["8 dan 2 qadam oldinga: 9, 10.", "$8 + 2 = 10$."], 70, "Aziz va Lolaning bajargan"),
        ch("$7 + 3$ da 7 va 3 nima deyiladi?", ["Qo‘shiluvchilar", "Yig‘indi", "Ayirma"],
           ["Qo‘shiladigan sonlar — qo‘shiluvchilar.", "Natija — yig‘indi."], 69, "Qo'shiluvchi + qo‘shiluvchi ="),
    ])

# 33-mavzu --------------------------------------------------------------
lesson(
    "Ayirish hadlari",
    figures=B.figs(71),
    cards=[
        card("Ayirish", "Ayirish — amal. U **−** belgisi bilan yoziladi.\n\nkamayuvchi − ayriluvchi = **ayirma**",
             71, "Ayirish - bu amal.", figs=[one(71, 1)]),
        card("Mevalar", "4 ta nok va 4 ta olma — 8 ta meva. $8 - 4 = 4$: 8 — kamayuvchi, 4 — ayriluvchi, 4 — ayirma.",
             71, "Rasmga qarab, ayirish amaliga doir", figs=[one(71, 2)]),
    ],
    examples=[
        ex("Nechta tuxum ortadi?",
           "Ona o‘nta tuxum sotib oldi. Tort pishirish uchun 6 ta tuxum kerak. Nechta tuxum ortib qoladi?",
           ["Bor edi: 10 ta. Ishlatiladi: 6 ta.", "$10 - 6 = 4$.", "Tekshiramiz: $4 + 6 = 10$."], "4 ta", 71,
           "Ona o'nta tuxum sotib oldi."),
    ],
    qs=[
        num("Kamayuvchi 10, ayriluvchi 4. Ayirma nechaga teng?", "6", ["$10 - 4$.", "6."], 71, "Kamayuvchi - ayriluvchi = ayirma"),
        num("Kamayuvchi 8, ayriluvchi 5. Ayirma nechaga teng?", "3", ["$8 - 5$.", "3."], 71, "Kamayuvchi - ayriluvchi = ayirma"),
        num("Rasmdagi 8 ta mevadan 4 ta nokni olishdi. Nechta meva qoldi?", "4", ["$8 - 4$.", "4 ta olma qoldi."], 71,
            "Rasmga qarab, ayirish amaliga doir", fig=one(71, 2)),
        ch("$6 \\; ? \\; 4 = 2$. Qaysi belgi qo‘yiladi?", ["−", "+", "="],
           ["$6 + 4 = 10$, 2 emas.", "$6 - 4 = 2$."], 71, "belgilaridan mosini qo‘ying."),
        ch("Lola $8 - 4 = 3$ deb yozdi. To‘g‘ri javob qaysi?", ["4", "3", "5"],
           ["8 dan 4 qadam orqaga: 7, 6, 5, 4.", "$8 - 4 = 4$."], 72, "Ulardan qaysi biri kamroq xato qilgan?"),
        ch("$9 - 4 = 5$ da 5 nima deyiladi?", ["Ayirma", "Kamayuvchi", "Ayriluvchi"],
           ["Ayirish natijasi — ayirma.", "5 — ayirma."], 71, "Kamayuvchi - ayriluvchi = ayirma"),
    ])

# 34-mavzu --------------------------------------------------------------
lesson(
    "Noma’lum qo‘shiluvchini topish",
    figures=B.figs(73, 74),
    cards=[
        card("Qoida", "Noma’lum qo‘shiluvchini topish uchun yig‘indidan ma’lum qo‘shiluvchi ayriladi.\n\n$2 + 6 = 8$, demak $2 = 8 - 6$.",
             73, "ikkinchi qo'shiluvchi.", figs=[one(73, 1)]),
        card("Chizma", "9 nafar boladan 6 nafari qiz. O‘g‘il bolalar: $9 - 6 = 3$.",
             73, "Ko'rik-tanlovda 9 nafar bola qatnashishi kerak edi.", figs=[one(73, 2)]),
        card("Qonuniyat", "Markazdagi son — qarama-qarshi kataklardagi sonlar yig‘indisi: $3 + 7 = 10$, $2 + 8 = 10$.",
             74, "Birinchi rasmdagi kataklarga sonlar qanday qonuniyatga", figs=[one(74, 2)]),
    ],
    examples=[
        ex("Qo‘ng‘izcha qayerda edi?",
           "Qo‘ng‘izcha chizg‘ichda o‘ng tomonga 3 ta bo‘lim o‘rmalab, 9-nuqtaga yetdi. U oldin qayerda edi?",
           ["$? + 3 = 9$.", "$9 - 3 = 6$."], "6-nuqtada", 73, "bo'limdan o'rmalab o'tib,"),
    ],
    qs=[
        num("Qo‘ng‘izcha o‘ngga 2 ta bo‘lim o‘tib, 10-nuqtaga yetdi. U oldin qaysi nuqtada edi?", "8",
            ["$? + 2 = 10$.", "$10 - 2 = 8$."], 73, "qo‘ng‘izcha oldin qayerda bo‘lganini aniqlang."),
        num("“Quvnoq startlar”ga 10 ta kiyim tayyorlandi. 7 nafar bola kiyindi. Yana necha nafar bola qatnashadi?", "3",
            ["$7 + ? = 10$.", "$10 - 7 = 3$."], 74, "Quvnoq startlar"),
        num("$2 + ? = 9$", "7", ["$9 - 2$.", "7."], 73, "Jadvalni to‘ldiring."),
        num("Qop va 3 ta kvadrat — hammasi 7 ta shakl. Qopda nechta shakl bor?", "4",
            ["$? + 3 = 7$.", "$7 - 3 = 4$."], 74, "Qoplarda nechta shakl bor?"),
        num("Markazda 8, chap katakda 5. O‘ng katakka qaysi son yoziladi?", "3",
            ["$5 + ? = 8$.", "$8 - 5 = 3$."], 74, "Birinchi rasmdagi kataklarga sonlar qanday qonuniyatga", fig=one(74, 2)),
        ch("Rasmda nechta yassi shakl bor?", ["4 ta", "5 ta", "9 ta"],
           ["Yassi: kvadrat, uchburchak, doira, romb.", "Kub, piramida, konus, shar, silindr — hajmli."], 74,
           "Shakllarni guruhlarga ajrating.", fig=one(74, 1)),
    ])

# 35-mavzu --------------------------------------------------------------
lesson(
    "Noma’lum kamayuvchini topish",
    figures=B.figs(75),
    cards=[
        card("Qoida", "Noma’lum kamayuvchini topish uchun ayirmaga ayriluvchi qo‘shiladi.\n\n$9 - 4 = 5$, demak $9 = 5 + 4$.",
             75, "= ayirma + ayriluvchi", figs=[one(75, 1)]),
        card("Qo‘ylar", "Podachi 10 ta qo‘yni dalaga olib chiqadi. 4 tasi soyada, qolganlari oftobda: $10 - 4 = 6$.",
             75, "Podachi har kuni dalaga 10 ta qo'yni olib chiqadi."),
    ],
    examples=[
        ex("Daraxtda nechta olma bo‘lgan?",
           "Daraxtdan 6 ta olma terishdi. Daraxtda 4 ta olma qoldi. Daraxtda nechta olma bo‘lgan?",
           ["$? - 6 = 4$.", "$4 + 6 = 10$."], "10 ta", 75, "Daraxtda nechta olma bo'lgan?"),
    ],
    qs=[
        num("Fermer 8 ta jo‘ja sotdi. Tovuqxonada 2 ta jo‘ja qoldi. Fermerning nechta jo‘jasi bo‘lgan?", "10",
            ["$? - 8 = 2$.", "$2 + 8 = 10$."], 75, "Fermerning nechta jo‘jasi bo'lgan?"),
        num("Oftobda nechta qo‘y o‘tlaydi?", "6", ["$10 - 4$.", "6 ta."], 75,
            "Podachi har kuni dalaga 10 ta qo'yni olib chiqadi."),
        num("$? - 5 = 3$", "8", ["$3 + 5$.", "8."], 75, "Jadvalni to'ldiring."),
        num("$? - 4 = 6$", "10", ["$6 + 4$.", "10."], 75, "Jadvalni to'ldiring."),
        num("Fermer 8 qop sabzini do‘konga topshirdi, 2 qopni uyida qoldirdi. Hammasi necha qop sabzi bo‘lgan?", "10",
            ["$8 + 2$.", "10 qop."], 76, "Fermer hamma sabzi hosilini qoplarga joyladi."),
        ch("Ulug‘bek natural sonlar qatorini yozdi: 1, 2, 3, 4, 6, 7, 8, 9. U qaysi sonni unutgan?", ["5", "6", "0"],
           ["4 dan keyin 5 keladi.", "5 tushib qolgan."], 76, "bitta sonni unutib qoldirgan."),
    ])

# 36-mavzu --------------------------------------------------------------
lesson(
    "Noma’lum ayriluvchini topish",
    figures=B.figs(77),
    cards=[
        card("Qoida", "Noma’lum ayriluvchini topish uchun kamayuvchidan ayirma ayriladi.\n\n$8 - 1 = 7$, demak $1 = 8 - 7$.",
             77, "= kamayuvchi - ayirma", figs=[one(77, 1)]),
        card("Chizma", "Hammasi 10 nafar. Oxirida 4 nafari gapirdi. Boshida: $10 - 4 = 6$.",
             77, "qolgan 4 nafari", figs=[one(77, 2)]),
    ],
    examples=[
        ex("Darsning boshida",
           "10 nafar yuqori sinf o‘quvchisi so‘zga chiqdi. Darsning oxirida 4 nafari gapirdi. Darsning boshida necha nafari gapirdi?",
           ["$10 - ? = 4$ yoki $? + 4 = 10$.", "$10 - 4 = 6$.", "Tekshiramiz: $6 + 4 = 10$."], "6 nafar", 77, "qolgan 4 nafari"),
    ],
    qs=[
        num("Amirga 8 ta vazifa berildi. 3 tasi qoldi. Amir nechta vazifani bajargan?", "5",
            ["$8 - ? = 3$.", "$8 - 3 = 5$."], 78, "Amir nechta vazifani bajarib bo'lgan?"),
        num("Dilshodning 10 nafar o‘rtog‘idan 2 nafari qiz bola. Nechta o‘g‘il bola o‘rtog‘i bor?", "8",
            ["$10 - 2$.", "8."], 78, "Dilshodning 10 nafar o‘rtog‘idan 2 nafari qiz bola."),
        num("Kamron va Anora she’rdan 8 qator o‘qidi. Anora oxirgi 4 qatorni o‘qidi. Kamron nechta qator o‘qidi?", "4",
            ["$8 - 4$.", "4 qator."], 78, "oxirgi 4 qatorini"),
        num("$10 - ? = 6$", "4", ["$10 - 6$.", "4."], 77, "Jadvalni to'ldiring."),
        num("$9 - ? = 0$", "9", ["Hammasini ayirsak, 0 qoladi.", "9."], 77, "Jadvalni to'ldiring."),
        num("Son har safar 1 taga ortdi: ? → ? → ? → 8. Birinchi son qaysi?", "5",
            ["Orqaga qaytamiz: 7, 6, 5.", "Birinchi son — 5."], 78, "Son har safar 1 taga ortgan bo‘lsa"),
    ])

# 37-mavzu --------------------------------------------------------------
lesson(
    "Qo‘shish va ayirish orasidagi o‘zaro bog‘liqlik",
    figures=B.figs(79, 80),
    cards=[
        card("Teskari amallar", "Qo‘shish — ayirishga teskari amal. Ayirish — qo‘shishga teskari amal.\n\n$3 + 4 = 7$, $7 - 3 = 4$, $7 - 4 = 3$.",
             79, "Ayirish - qo'shishga teskari amal.", figs=[one(79, 1)]),
        card("Ko‘ylaklar", "10 ta ko‘ylakdan 2 tasi sotilmadi: $10 - 2 = 8$ tasi sotildi. Tekshiramiz: $8 + 2 = 10$.",
             79, "Ertalab sotuvchi 10 ta ko'ylakni sotish uchun rastaga qo'ydi.", figs=[one(79, 2)]),
        card("Maqol", "CH = 5, T = 4, N = 1, S = 3, I = 6, B = 9, U = 7. Sonlar o‘rniga harflarni qo‘yamiz.",
             80, "Ifodalarning qiymatini toping va maqolni bilib oling.", figs=[one(80, 1)]),
    ],
    examples=[
        ex("Maqolni toping",
           "Sonlar: 7 3 4 6 / 9 7 4 7 1 / 6 5 6 / 4 7 4 7 1. Harflarni qo‘ying.",
           ["7 3 4 6 → U S T I.", "9 7 4 7 1 → B U T U N.", "6 5 6 → I CH I; 4 7 4 7 1 → T U T U N."],
           "Usti butun, ichi tutun", 80, "Ifodalarning qiymatini toping va maqolni bilib oling.", fig=one(80, 1)),
    ],
    qs=[
        num("Nechta ko‘ylak sotilgan?", "8", ["$10 - 2$.", "8 ta."], 79,
            "Ertalab sotuvchi 10 ta ko'ylakni sotish uchun rastaga qo'ydi.", fig=one(79, 2)),
        num("$6 + ? = 9$", "3", ["$9 - 6$.", "3."], 79, "qing va jadvalni to'ldiring."),
        num("$? - 7 = 3$", "10", ["$3 + 7$.", "10."], 79, "qing va jadvalni to'ldiring."),
        num("Bobur chapdagi sinfdoshiga 3 ta, o‘ngdagisiga 2 ta, oldidagi va orqadagisiga 1 tadan masala yechib berdi. Hammasi nechta?", "7",
            ["$3 + 2 + 1 + 1$.", "7 ta."], 80, "Bobur darsda chap tomondagi sinfdoshiga 3 ta"),
        num("$3 + 1 + 1 = ?$ (CH harfi)", "5", ["$3 + 1 = 4$.", "$4 + 1 = 5$."], 80, "Ifodalarning qiymatini toping va maqolni bilib oling."),
        ch("$3 + 4 = 7$. Unda $7 - 4 = ?$", ["3", "4", "11"],
           ["Ayirish — qo‘shishga teskari amal.", "$7 - 4 = 3$."], 79, "Ayirish - qo'shishga teskari amal."),
    ])

# 38-mavzu --------------------------------------------------------------
lesson(
    "Qo‘shishning o‘rin almashtirish xossasi",
    figures=B.figs(81),
    cards=[
        card("Xossa", "Qo‘shiluvchilarning o‘rni almashtirilsa ham, yig‘indi o‘zgarmaydi: $a + b = b + a$.",
             81, "qo'shiluvchilarning o‘rni almashtirilsa", figs=[one(81, 1)]),
        card("Kitoblar", "4 ta darslik va 2 ta ertak: $4 + 2 = 6$ va $2 + 4 = 6$.",
             81, "Salim kutubxonadan 4 ta darslik va 2 ta ertak kitobi oldi.", figs=[one(81, 2)]),
        card("Zarlar", "$2 + 3 = 3 + 2 = 5$. $4 + 5 = 5 + 4 = 9$.",
             81, "Nuqtalarning umumiy sonini ikki usul bilan toping", figs=[one(81, 3), one(81, 4)]),
    ],
    examples=[
        ex("Raqs to‘garagi",
           "Raqs to‘garagiga 5 nafar qiz va 3 nafar o‘g‘il bola qatnashadi. Hammasi necha nafar? Ikki usulda yozing.",
           ["$5 + 3 = 8$.", "$3 + 5 = 8$."], "8 nafar", 81, "5 nafar qiz bola va 3 nafar o‘g‘il bola qatnashadi."),
    ],
    qs=[
        num("Salim kutubxonaga nechta kitob qaytarishi kerak?", "6", ["$4 + 2$.", "6 ta."], 81,
            "Salim kutubxonadan 4 ta darslik va 2 ta ertak kitobi oldi.", fig=one(81, 2)),
        num("Ikki zarda hammasi bo‘lib nechta nuqta bor?", "5", ["$2 + 3$.", "5 ta."], 81,
            "Nuqtalarning umumiy sonini ikki usul bilan toping", fig=one(81, 3)),
        num("Ikki zarda hammasi bo‘lib nechta nuqta bor?", "9", ["$4 + 5$.", "9 ta."], 81,
            "Nuqtalarning umumiy sonini ikki usul bilan toping", fig=one(81, 4)),
        ch("$3 + 7 = 7 + ?$", ["3", "7", "10"], ["O‘rin almashtirish xossasi.", "$3 + 7 = 7 + 3$."], 82,
           "xossani chizg'ich yordamida tasvirlang"),
        ch("3 sonidan boshlab ketma-ket 5 ta natural sonni tanlang.", ["3, 4, 5, 6, 7", "3, 4, 5, 6", "1, 2, 3, 4, 5"],
           ["3 dan boshlaymiz.", "5 ta son: 3, 4, 5, 6, 7."], 82, "3 sonidan boshlab ketma-ket keluvchi 5 ta natural"),
        ch("8 sonidan boshlab 4 ta sonni kamayish tartibida tanlang.", ["8, 7, 6, 5", "8, 9, 10, 11", "5, 6, 7, 8"],
           ["Kamayish — kattadan kichikka.", "8, 7, 6, 5."], 82, "8 sonidan boshlab ketma-ket keluvchi 4 ta sonni kamayish"),
    ])

# 39-mavzu --------------------------------------------------------------
lesson(
    "Qo‘shish jadvali",
    figures=B.figs(83, 84),
    cards=[
        card("Jadval", "Qo‘shish natijalarini jadval ko‘rinishida yozish mumkin. Qator va ustun kesishgan joyda — yig‘indi.",
             83, "Qo'shish natijalarini jadval", figs=[one(83, 1)]),
        card("Uy ishlari", "Jadvalda bola qaysi yoshda qanday uy ishlarini qila olishi belgilangan.",
             83, "turli yoshida qanday uy ishlarini", figs=[one(83, 2)]),
        card("Nuqtalar", "Har bir uchburchakda har qatorga bir xil son qo‘shiladi: $+1$, $+2$, $+3$.",
             84, "Bu uchta qo'shish jadvalida siz nimani ko'ryapsiz?", figs=[one(84, 1)]),
    ],
    examples=[
        ex("Jadval bo‘yicha hisoblaymiz",
           "3-ustunning 4-qatoridagi songa 7-ustunning 6-qatoridagi sonni qo‘shing. Jadvaldagi birinchi sonni qo‘shing. Chapdagi ustunning eng pastki sonini ayiring. 5-ustunning 5-qatoridagi sonni qo‘shing.",
           ["4 va 2: $4 + 2 = 6$.", "$6 + 1 = 7$, $7 - 3 = 4$.", "$4 + 3 = 7$."], "7", 84,
           "3-ustunning 4-qatoridagi sonni yozing;", fig=one(84, 2)),
    ],
    qs=[
        num("$6 + 3 = ?$", "9", ["Jadvalda 6-qator, 3-ustun.", "9."], 83, "Jadval yordamida misollarni yeching."),
        num("$7 + 3 = ?$", "10", ["Jadvalda 7-qator, 3-ustun.", "10."], 83, "Jadval yordamida misollarni yeching."),
        num("10 yoshli bola jadvaldagi nechta ishni bajara oladi?", "6",
            ["10 yosh ustunida har qatorda + bor.", "6 ta ish."], 83, "turli yoshida qanday uy ishlarini", fig=one(83, 2)),
        num("6–7 yoshli bola jadvaldagi nechta ishni bajara oladi?", "4",
            ["Pol artish, chiqindi, o‘rin-to‘shak, chang artish.", "4 ta ish."], 83,
            "turli yoshida qanday uy ishlarini", fig=one(83, 2)),
        num("Daraxtda 4 ta, yerda 2 ta meva. Hammasi nechta?", "6", ["$4 + 2$.", "6 ta."], 84,
            "Madina doskaga 4 + 2 = 6 ifodasini yozdi.", fig=one(84, 3)),
        ch("Akmal $6 - 2 = 4$ deb yozdi. Bu nimani bildiradi?",
           ["6 ta mevadan 2 tasi yerga tushdi, 4 tasi daraxtda", "Daraxtda 6 ta meva bor", "Yerda 4 ta meva bor"],
           ["Hammasi 6 ta meva.", "2 tasi yerda, 4 tasi daraxtda qoldi."], 84, "Akmal doskaga 6 - 2 = 4 ifodasini yozdi.", fig=one(84, 3)),
    ])

# 40-mavzu --------------------------------------------------------------
lesson(
    "Taqqoslash xossasi",
    figures=B.figs(85, 86),
    cards=[
        card("Xossa", "$6 > 3$ bo‘lgani uchun $a + 6 > a + 3$ bo‘ladi. Bir xil songa kattaroq son qo‘shilsa, yig‘indi katta bo‘ladi.",
             85, "6 > 3 bo'lgani sababli", figs=[one(85, 1)]),
        card("Harflar jadvali", "Qator va ustun raqami bo‘yicha harfni topamiz: 2-qator 1-ustun — M.",
             86, "Jadvalda berilgan harflardan foydalanib hosil bo'lgan so‘zni", figs=[one(86, 1)]),
    ],
    examples=[
        ex("Kim ko‘p to‘g‘ri yozdi?",
           "Mashqda 10 ta so‘z bor. Komil 3 ta so‘zda, Malika 2 ta so‘zda xato qildi. Kim ko‘p to‘g‘ri so‘z yozdi?",
           ["Komil: $10 - 3 = 7$.", "Malika: $10 - 2 = 8$.", "$8 > 7$."], "Malika", 85, "So'zlarni yozishda Komil"),
    ],
    qs=[
        ch("$a + 9 \\; ... \\; a + 5$", GT, ["$9 > 5$.", "Demak $a + 9 > a + 5$."], 85, "noldan boshqa istalgan son"),
        num("Mashqda 10 ta so‘z. Komil 3 ta so‘zda xato qildi. U nechta so‘zni to‘g‘ri yozdi?", "7",
            ["$10 - 3$.", "7 ta."], 85, "So'zlarni yozishda Komil"),
        num("Diktant 10 so‘zdan iborat bo‘lishi kerak. 8 so‘z yozildi. Yana nechta so‘z kerak?", "2",
            ["$10 - 8$.", "2 ta."], 86, "Diktantning tugashi uchun"),
        ch("$5 + 3 \\; ... \\; 3 + 5$", EQ, ["O‘rin almashtirish xossasi.", "$8 = 8$."], 85, "1. Taqqoslang."),
        ch("Jadvaldan qaysi so‘z hosil bo‘ladi? (2-qator 1-ustun, 4-2, 5-3, 4-4, 3-4, 2-5)", ["MANZIL", "MAKTAB", "NUQTA"],
           ["M, A, N, Z, I, L.", "MANZIL."], 86, "2-qator 1-ustun", fig=one(86, 1)),
        ch("Diktant 10 so‘zdan iborat. Boshida 8 so‘z bor: “Kuz keldi. Qushlar uchib ketdi. Daraxtlar bargi to‘kildi”. Qaysi gap mos keladi?",
           ["Kunlar sovidi.", "Daraxtlar uyquga ketdi.", "Birinchi qor yog‘di."],
           ["Yana $10 - 8 = 2$ so‘z kerak.", "“Kunlar sovidi” — 2 so‘z."], 86, "Diktantning tugashi uchun"),
    ])

# 41-mavzu --------------------------------------------------------------
lesson(
    "Ifodalar",
    figures=B.figs(87, 88),
    cards=[
        card("Sonli ifoda", "Sonlar va amal belgilaridan iborat yozuv — **sonli ifoda**. Hisoblash natijasi — ifodaning **qiymati**.\n\n$2 + 6$ — ifoda, 8 — uning qiymati.",
             87, "sonli ifoda deb ataladi.", figs=[one(87, 1)]),
        card("Matematik til", "“Uch va yetti sonlari yig‘indisi o‘nga teng” — $3 + 7 = 10$.",
             88, "Uch va yetti sonlari yig'indisi o‘nga teng.", figs=[one(88, 1)]),
        card("Medallar", "Birinchi kuni: 5 ta oltin, 2 ta kumush, 2 ta bronza medal.",
             88, "kurashchilari nechta medal", figs=[one(88, 2)]),
    ],
    examples=[
        ex("Soddalashtiramiz",
           "$7 + 1 + 1$ ifodani soddalashtiring va qiymatini toping.",
           ["$1 + 1 = 2$.", "$7 + 2 = 9$."], "9", 87, "Namuna bo'yicha ifodalarni soddalashtiring"),
    ],
    qs=[
        num("Musobaqada 1-“A” sinfdan 2 nafar, 1-“B” sinfdan 5 nafar o‘quvchi qatnashdi. Nechta faxriy yorliq tarqatildi?", "7",
            ["$2 + 5$.", "7 ta."], 87, "sinfdan 5 nafar o‘quvchi qatnashdi."),
        num("$6 + 1 + 1 = ?$", "8", ["$1 + 1 = 2$.", "$6 + 2 = 8$."], 87, "Namuna bo'yicha ifodalarni soddalashtiring"),
        num("O‘zbekiston kurashchilari birinchi kuni nechta medal yutdi?", "9", ["$5 + 2 + 2$.", "9 ta."], 88,
            "kurashchilari nechta medal", fig=one(88, 2)),
        num("Besh va to‘rt sonlari yig‘indisi nechaga teng?", "9", ["$5 + 4$.", "9."], 87,
            "besh va uch sonlari yig'indisi sakkizga"),
        ch("“Sakkiz va olti sonlari ayirmasi uchga teng”. To‘g‘rimi?", ["Yo‘q, ayirma 2 ga teng", "Ha, to‘g‘ri", "Yo‘q, ayirma 14 ga teng"],
           ["$8 - 6 = 2$.", "3 emas, 2."], 88, "Sakkiz va olti sonlari ayirmasi uchga teng."),
        ch("“O‘n va to‘qqiz sonlari ayirmasi birga teng” qanday yoziladi?", ["$10 - 9 = 1$", "$10 + 9 = 1$", "$9 - 10 = 1$"],
           ["Ayirma — ayirish natijasi.", "$10 - 9 = 1$."], 88, "va to'qqiz sonlari ayirmasi birga teng."),
    ])

finish()
