"""7-sinf, 1-qism. Yil yakuni. Hikoya va imlo."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 26, "Yil yakuni. Hikoya va imlo",
      "grade7/g7-ch26-yil-hikoya-imlo.json", first=70)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Sovg‘a, xotira va ona mehri",
    ("Qahramonning ichki bahosi", "Ona o‘g‘lini mehribon deb maqtaydi. O‘g‘il esa onasining qorli kechada chekkan azobini eslaydi. “Mehribon”ning qo‘shtirnoqda kelishi o‘g‘il o‘z yaxshiligini onaning fidoyiligi oldida kichik deb bilishiga ishora qiladi.", 215, "indamay chiqib ketaman"),
    ("Ona portreti", "Onaning ikki ishini tanlang. Har bir ish qanday fazilatni ko‘rsatishini yozing. Nega gilampaypoq hikoya boshida ham, oxirida ham tilga olinganini tushuntiring.", 217, "ona obraziga qanday"),
    ("Bitta tafsilot", "“Kalishning ichi qorga to‘la edi” nimani anglatadi?", ["Hikoyachi onasining oyoq kiyimini ko‘radi.","Onasi farzandi uchun qanday sharoitda kelganini anglaydi."], "Qorli kalish onaning o‘zini unutib, farzandini o‘ylaganini ko‘rsatadi.", 215, "Kalishning ichi"),
    [
        ("Voqeani kim o‘z tilidan hikoya qiladi?", ["O‘g‘il","Ona","Hoji buvi"], "Hikoyachi “onamga” deb gapiradi.", 214, "onamga gilampaypoq"),
        ("O‘g‘il onasiga nima olib keladi?", "gilampaypoq", "Sovg‘a sarlavhaga ham chiqarilgan.", 214, "onamga gilampaypoq"),
        ("Kalish ichida nima bor edi?", "qor", "Voqea qorli kechada yuz bergan.", 215, "Kalishning ichi"),
        ("Hikoya oxirida o‘g‘il nima qiladi?", ["Indamay chiqib ketadi.","Qo‘shnilarga maqtanadi.","Kulib yuboradi."], "Xotira uni sukutga olib keladi.", 215, "indamay chiqib ketaman"),
        ("Onaga mos ta’rif qaysi?", ["Fidoyi","Befarq","Maqtanchoq"], "U farzandining ahvolini o‘zidan ustun qo‘yadi.", 217, "ona obraziga qanday"),
    ])

practice(
    "Unli, tutuq belgisi va qo‘shma so‘zlar",
    ("Belgilar farqi", "E’lon va ma’rifatda tutuq belgisi bor. O‘zbek va tuyg‘u so‘zlaridagi o‘ hamda g‘ alohida harf bo‘lib, ustidagi belgi tutuq vazifasini bajarmaydi.", 218, "so‘zlar tutuq belgisi"),
    ("Tahrir jadvali", "Tomom, badiy, taasurot, tamon shakllarini to‘g‘rilang. Xato va tuzatishni yonma-yon yozing. So‘ng bayon etmoq va yeryong‘oq yozilishini qiyoslang.", 218, "taalluqli, navbat"),
    ("Bo‘g‘in chegarasi", "Dengiz so‘zini ajrating.", ["Dengizdagi ng bitta undosh tovushni bildiradi.","Ikki harfni ajratmang."], "De-ngiz.", 218, "bo‘g‘inga to‘g‘ri"),
    [
        ("“Sov...q”ni to‘liq yozing.", "sovuq", "Ikkinchi bo‘g‘inda u yoziladi.", 218, "sov...q; 2) sup...rmoq"),
        ("“Taasurot”ni tahrirlang.", "taassurot", "Ikkita a va ikkita s yoziladi.", 218, "taalluqli, navbat"),
        ("Tutuq belgisi bor so‘zni tanlang.", ["in’om","o‘zbek","cholg‘u"], "In’omda tutuq bor.", 218, "so‘zlar tutuq belgisi"),
        ("Qo‘shma fe’lni to‘g‘ri yozing.", ["bayon etmoq","bayonetmoq","bayon-etmoq"], "Fe’l qismlari alohida yoziladi.", 218, "taalluqli, navbat"),
        ("Yengil qanday bo‘g‘inlanadi?", ["ye-ngil","yen-gil","y-engil"], "Ng bir tovushni bildiradi.", 218, "bo‘g‘inga to‘g‘ri"),
    ])

practice(
    "Son, juft so‘z va qisqartma imlosi",
    ("Son yozilishi", "Arab raqami tartibni bildirganda 7-qism, 10-sinf kabi yoziladi. Rim raqamidan keyin chiziqcha qo‘yilmaydi. XX asr shakliga e’tibor bering.", 219, "nuqtayi nazar, tarjimayi hol"),
    ("Yakuniy tahrir", "MDH va O‘zMU yozilishini qiyoslang. Har kim, hech narsa, kitob-daftar va tarjimayi hol birliklari bilan to‘rtta gap tuzing. Iborani bir so‘z bilan almashtirib ko‘ring.", 219, "MDH, BAA, O‘zMU"),
    ("Belgini aniqlang", "“Do‘st-dushman” orasidagi belgi tiremi?", ["Ikki asos juft so‘z hosil qilgan.","Orada bo‘sh joy yo‘q."], "Bu chiziqcha.", 219, "kitob-daftar, do‘st"),
    [
        ("To‘g‘ri shaklni toping.", ["10-sinf","10sinf","10 sinf"], "Tartib ma’nosi chiziqcha bilan ko‘rsatilgan.", 219, "nuqtayi nazar, tarjimayi hol"),
        ("Asrni to‘g‘ri yozing.", ["XXI asr","XXI-asr","XXIasr"], "Rim raqamidan so‘ng chiziqcha qo‘yilmaydi.", 219, "nuqtayi nazar, tarjimayi hol"),
        ("Qaysi yozuv to‘g‘ri?", ["kitob-daftar","kitobdaftar","kitob daftar"], "Juft so‘z chiziqcha bilan yoziladi.", 219, "kitob-daftar, do‘st"),
        ("Universitet qisqartmasining darslikdagi shakli qaysi?", ["O‘zMU","O‘Zmu","o‘zmu"], "Birinchi qismdan so‘ng bosh harflar keladi.", 219, "MDH, BAA, O‘zMU"),
        ("“Qo‘y og‘zidan cho‘p olmagan” qanday odam?", ["Yuvosh","Jizzaki","Ayyor"], "Ibora beozor kishini bildiradi.", 219, "qo‘y og‘zidan cho‘p"),
        ("Har bilan kelgan olmosh qanday yoziladi?", ["har kim","harkim","har-kim"], "Har alohida yoziladi.", 219, "nuqtayi nazar, tarjimayi hol"),
    ])

sys.exit(finish())
