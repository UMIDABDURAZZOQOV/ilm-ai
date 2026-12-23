"""4-sinf, 2-qism: chorak takrori, bosh kelishik va ijodiy yozuv."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p2", 2, "Chorak takrori, bosh kelishik va e’lon",
      "grade4/g4p2-ch02-takrorlash-bosh-kelishik-va-elon.json", first=3)

BOSH = "Ega va kesim gapning bosh bo‘laklaridir"
NEVARA = "Namuna: nevara I sh. nevaram II sh. nevarang III sh. nevarasi"
KITOB = "Kitob - bilim manbai"
KELISHIK = "Bosh kelishik Kim? Nima? Qayer?"
CHIZMA = "Berilgan otlarga mos fe‘l topib, ko‘chirib yozing"
ELON = "Namuna asosida e‘lon yozing. Mavzusini o‘zingiz tanlang"


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        if isinstance(answer, str):
            assessments.append(txt(prompt, answer, [feedback], page, quote))
        else:
            assessments.append(ch(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Chorak takrori: tovush, so‘z turkumi va gapning bosh bo‘laklari",
    ("Tovush va turkum", "Talaffuzda havo to‘siqqa uchramasa unli, to‘siqqa uchrasa undosh tovush hosil bo‘ladi. Gapdagi so‘z turkumini so‘roq va ma’nosidan aniqlaymiz.", 7, "qanday tovushlar hosil boladi? 9. To‘siqqa uchrasa-chi"),
    ("Gapni tahlil qiling", "Avval gap kim yoki nima haqida ekanini toping. So‘ng u haqida nima deyilganini aniqlang. Bular ega va kesimdir.", 8, BOSH),
    ("Bosh bo‘laklarni topish", "«Kamron dasturlash sirlarini o‘rgandi» gapidagi ega va kesimni aniqlang.",
     ["Kim o‘rgandi? Kamron.", "Kamron nima qildi? O‘rgandi."], "ega: Kamron; kesim: o‘rgandi", 9, "Kamron dasturlash sirlarini o‘rgandi"),
    [
        ("Havo to‘siqqa uchramasa qanday tovush hosil bo‘ladi?", ["unli", "undosh", "tutuq belgisi"], "Unli tovushda havo erkin chiqadi.", 7, "havo og‘iz bo‘shlig‘ida to‘siqqa uchramasa"),
        ("«Qodir yoshligidan kitob o‘qishni yaxshi ko‘radi» gapining egasi kim?", "Qodir", "Gap Qodir haqida.", 8, "Qodir yoshligidan kitob o‘qishni yaxshi ko‘radi"),
        ("«Kamron dasturlash sirlarini o‘rgandi» gapining kesimini yozing.", "o‘rgandi", "O‘rgandi nima qildi? savoliga javob beradi.", 9, "Kamron dasturlash sirlarini o‘rgandi"),
        ("Qaysi so‘z son turkumiga kiradi?", ["sakkizta", "oltin", "sanadi"], "Sakkizta nechta? so‘rog‘iga javob beradi.", 7, "Son qanday so‘roqlarga javob bo‘ladi"),
        ("«Kecha Amirxon maktabga keldi» gapida vaqtni qaysi so‘z bildiradi?", ["kecha", "Amirxon", "maktabga"], "Qachon keldi? Kecha.", 9, "Kecha maktabga Amirxon va Iroda kelmadi"),
    ],
)

practice(
    "Chorak takrori: egalik, yasovchi va bog‘lovchi qo‘shimchalar",
    ("Shaxsni topish", "I shaxs — so‘zlovchi, II shaxs — tinglovchi, III shaxs — suhbatda tilga olingan boshqa shaxs. Egalik qo‘shimchasi narsa kimga tegishli ekanini ifodalaydi.", 10, NEVARA),
    ("Qo‘shimcha vazifasi", "Yasovchi yangi so‘z hosil qiladi, bog‘lovchi so‘zni gapdagi boshqa so‘z bilan bog‘laydi. Bitta so‘zda ikkalasi ham kelishi mumkin.", 11, "so‘zlarni o‘zaro bog‘lovchi qo‘shimcha va so‘z yasovchi qo‘shimchalardan"),
    ("So‘z tarkibining jadvali", "«Binokorga yordam berdim» gapidagi «binokorga»ni tahlil qiling.",
     ["Bino — asos, -kor bino quradigan kishi nomini yasaydi.", "-ga binokor so‘zini yordam berdim fe’liga bog‘laydi."],
     "bino + -kor + -ga", 11, "qalam, darslik, telefon, sumka, ish, bino, shifo"),
    [
        ("«Nevaram» qaysi shaxsga tegishli?", ["I shaxs", "II shaxs", "III shaxs"], "-m so‘zlovchiga tegishlilikni bildiradi.", 10, NEVARA),
        ("«Sening sinf…» birikmasidagi to‘liq so‘zni yozing.", "sinfing", "-ing II shaxs birlik egalik shakli.", 10, "Kitob, maktab, nevara, sinf"),
        ("«Uning kitobi» birikmasidagi egalik qo‘shimchasi qaysi?", "-i", "-i III shaxs egaligini bildiradi.", 10, "-im qo‘shimchasi narsaning qaysi shaxsga tegishliligini bildiradi"),
        ("«Baliqchi» nimadan yasalgan?", ["baliq + -chi", "baliq + -ga", "baliqchi + -ni"], "-chi baliq ovlaydigan kishi nomini yasagan.", 11, "baliqchi baliq -chi"),
        ("«Shifokordan so‘radim» gapidagi -dan nima qiladi?", ["shifokorni so‘radim fe’liga bog‘laydi", "yangi shaxs otini yasaydi", "egalikni bildiradi"], "Kimdan so‘radim? Shifokordan.", 11, "So‘zlarni o‘zaro boglovchi qo‘shimcha Asosdosh so‘zlar"),
    ],
)

practice(
    "Otlarning olti kelishigi: bir otning gapdagi olti shakli",
    ("So‘roq orqali ajratish", "Bosh kelishikda maxsus qo‘shimcha yo‘q. Qaratqich -ning, tushum -ni, jo‘nalish -ga, o‘rin-payt -da, chiqish -dan bilan ifodalanadi. Jo‘nalishda -ka va -qa ham ishlatiladi.", 13, "-ga (-ka, -qa)"),
    ("Bog‘langan so‘zni toping", "Otga so‘roqni boshqa so‘zdan bering. Bir xil ot turli gapda boshqa-boshqa qo‘shimchalarni olishi mumkin.", 14, "o‘zi bog‘langan so‘zlar bilan birga ko‘chirib yozing"),
    ("Kitob so‘zini taqqoslash", "«Kitobni avayla» va «Kitobda ma’lumot bor» gaplarida otlarni tahlil qiling.",
     ["Nimani avayla? Kitobni.", "Nimada ma’lumot bor? Kitobda."],
     "kitobni — tushum; kitobda — o‘rin-payt", 12, "Kitobni avayla, uni yirtmagin"),
    [
        ("«Kitob — bilim manbai» gapidagi «kitob» qaysi kelishikda?", ["bosh", "chiqish", "qaratqich"], "Nima? Kitob. Maxsus kelishik qo‘shimchasi yo‘q.", 12, KITOB),
        ("«Kitobning har sahifasi» birikmasida «kitobning»ga qaysi so‘roq beriladi?", ["nimaning?", "nimani?", "nimadan?"], "Qaratqichdagi ot boshqa otga tegishlilik munosabatini bildiradi.", 12, "Kitobning har sahifasi bizni ilm bulog‘i"),
        ("«Kitobga chizmang» gapida «kitobga» qaysi kelishikda?", ["jo‘nalish", "tushum", "o‘rin-payt"], "Nimaga chizmang? Kitobga.", 12, "Kitobga ruchka bilan chizmang"),
        ("«Kitobdan yaxshiroq do‘st yo‘q» gapida chiqish qo‘shimchasini yozing.", "-dan", "Kitob + -dan — chiqish kelishigi.", 12, "Kitobdan yaxshiroq do‘st yo‘q"),
        ("«Rahim bobo bu ishni sifatli bajardi» gapida tushum kelishigidagi otni toping.", "ishni", "Nimani bajardi? Ishni.", 14, "murakkab bu ishni qunt va chidam bilan sifatli"),
    ],
)

practice(
    "Bosh kelishik: otni maxsus kelishik qo‘shimchasisiz ishlatish",
    ("Bosh shakl", "Bosh kelishikdagi ot kim?, nima? yoki qayer? so‘rog‘iga javob beradi va maxsus kelishik qo‘shimchasini olmaydi. Ot boshqa qo‘shimcha, masalan egalik qo‘shimchasini olgan bo‘lishi mumkin.", 13, KELISHIK),
    ("Gapdan ajrating", "Avval otlarni toping. So‘ng egaga savol bering va kelishik qo‘shimchasini tekshiring. Matnda ikkita bosh kelishikdagi ot uchrashi mumkin.", 19, "Ushbu gapda nechta so‘z bosh kelishikda qo‘llangan"),
    ("Egalik kelishikdan farq qiladi", "«Bobom yetmish yoshga to‘ldilar» gapidagi bosh kelishikdagi otni toping.",
     ["Kim to‘ldilar? Bobom.", "-m egalik bildiradi. Bobom so‘zida kelishik qo‘shimchasi yo‘q."],
     "bobom — bosh kelishik", 15, "ukam, singlim, bobom, onam, buvim, akam"),
    [
        ("«Aziz hovliga chiqdi» gapidagi bosh kelishikdagi otni yozing.", "Aziz", "Kim chiqdi? Aziz. Hovliga jo‘nalish kelishigida.", 17, "Aziz hovliga chiqdi"),
        ("«Qor kechasi bo‘ralab yog‘di» gapidagi ega qaysi?", ["qor", "kechasi", "yog‘di"], "Nima yog‘di? Qor.", 15, "Yog‘di kechasi Qor bo‘ralab"),
        ("«Odam qadrini mehnat oshirar» maqolida bosh kelishikda kelgan egani yozing.", "mehnat", "Nima oshirar? Mehnat.", 18, "Odam qadrini mehnat oshirar"),
        ("Qaysi qatorda ikkala ot bosh kelishikda?", ["ayol, dehqon", "ayolga, dehqon", "ayoldan, dehqonni"], "Ayol va dehqon maxsus kelishik qo‘shimchasini olmagan.", 19, "ayol, dehqon B) giyoh, qiziqarli"),
        ("«Ona kulsa» juftligida ot qanday vazifa bajaradi?", ["ega", "kesim", "harakat bildiruvchi so‘z"], "Ona bosh kelishikdagi ega, kulsa esa harakatni bildiradi.", 18, "Ona kulsa - xona tolar"),
    ],
)

practice(
    "Ijodkorlik soati: e’lon yozish va so‘zdan gap tuzish",
    ("E’lonning maqsadi", "E’lon tadbir haqida qisqa va aniq xabar beradi. Kimga qaratilganini, mavzu, sana yoki vaqt, joy va tashkilotchini ko‘rsating.", 20, ELON),
    ("Bog‘lanishli gaplar", "Bitta tayanch so‘zdan boshlang. Keyingi gapga yangi tafsilot qo‘shing. So‘zdan so‘z yasash o‘yinida hosil qilgan so‘zlaringiz bilan ham ikki gap tuzing.", 21, "Tuzgan so‘zlaringizdan ikkita gap tuzing"),
    ("Sinf tadbiri", "Kitob almashish tadbiri uchun qisqa e’lon yozing.",
     ["Kimga va nima haqida xabar berayotganingizni yozing.", "Kuni, vaqti, joyi va tashkilotchisini ayting."],
     "Hurmatli o‘quvchilar! Payshanba kuni soat 14:00 da kutubxonada kitob almashish tadbiri bo‘ladi. Tashkilotchi — 4-sinf o‘quvchilari.",
     20, "Tadbir tashkilotchilari 4-"),
    [
        ("«Payshanba soat 14:00 da» e’londa nimani bildiradi?", ["tadbir vaqtini", "tadbir joyini", "kim e’lon berganini"], "Kun va soat tadbirning vaqtini bildiradi.", 20, "Sana: 6-dekabr"),
        ("E’lonning qaysi qismi tadbir qayerda bo‘lishini aytadi?", ["maktabimiz zalida", "Hurmatli o‘quvchilar", "4-sinf o‘quvchilari"], "Maktab zali — tadbir joyi.", 20, "maktabimiz zalida katta tadbir o‘tkaziladi"),
        ("«Qish keldi» gapiga mos tafsilotli davomni tanlang.", ["Ertalab hovlini oq qor qopladi.", "Kuzda uzum pishadi.", "Qalam ko‘k rangda."], "Qor haqidagi gap qish mavzusini davom ettiradi.", 20, "Tuzgan gaplaringizdan bog‘lanishli matn hosil qiling"),
        ("«Konstitutsiya» harflaridan qaysi so‘zni tuza olamiz?", ["soat", "maktab", "qalam"], "Soat uchun kerakli s, o, a, t shu so‘zda bor.", 21, "Konstitutsiya so‘zida ishtirok etgan harflardan foydalanib"),
        ("«Soat chalindi» gapidagi egani yozing.", "soat", "Nima chalindi? Soat.", 21, "Bosh bo‘laklarning tagiga chizing"),
    ],
)

sys.exit(finish())
