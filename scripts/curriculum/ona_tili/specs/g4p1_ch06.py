"""4-sinf, 1-qism: otlarda egalik qo‘shimchalari."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p1", 6, "Egalik qo‘shimchalari va imlo",
      "grade4/g4p1-ch06-egalik-va-imlo.json", first=22)

SHAXS = "qaysi shaxsga qarashli ekanini bildiradi"
MAKTAB = "maktab maktabim maktabing maktabingiz maktabi maktablari"
SON = "egalik qo‘shimchalari ko‘plik ma‘nosini bildiradi"
YURT = "yurtim yurtimiz yurting yurtingiz yurti yurtlari"
UNLI = "unli tovushdan so‘ng: -m, -ng, -si, -miz, -ngiz, -lari"
UNDOSH = "undosh tovushdan so‘ng: -im, -ing, -i, -imiz, -ingiz"
ALMASH = "oxirgi k, q undoshlari g va g‘ tarzida talaffuz qilinadi"
TUSH = "i, a, u unlilari tushib qoladi: o‘rni, shahri kabi"
ISTISNO = "noki, idroki, huquqi"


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
    "Egalik qo‘shimchasi: narsa kimga tegishli?",
    ("Egalik va shaxs", "Egalik qo‘shimchasi narsa kimga qarashli ekanini bildiradi. I shaxs so‘zlovchi, II shaxs tinglovchi, III shaxs suhbatda tilga olingan kishidir.", 74, SHAXS),
    ("Matnda egani toping", "Avval egalik qo‘shimchasini ajrating. Mening, sening yoki uning so‘zlaridan qaysi biri ma’noga mosligini tekshiring.", 76, "Egalik qo‘shimchalari qo‘shilgan otlarni aniqlang"),
    ("Bir ot, uch shaxs", "«Maktabim», «maktabing», «maktabi» kimga tegishli?",
     ["-im — mening, -ing — sening.", "-i — boshqa kishi yoki narsa haqida gapirganda."],
     "I shaxs: maktabim; II shaxs: maktabing; III shaxs: maktabi.", 74, MAKTAB),
    [
        ("«Maktabim» so‘zida maktab kimga tegishli?", ["menga", "senga", "unga"], "-im so‘zlovchiga tegishli ekanini anglatadi.", 74, MAKTAB),
        ("«Sening maktab…» birikmasidagi to‘liq so‘zni yozing.", "maktabing", "-ing II shaxs birlik egalik qo‘shimchasi.", 74, MAKTAB),
        ("«Onam»da egalikni bildiruvchi qo‘shimcha qaysi?", "-m", "Ona unli bilan tugaydi va -m qo‘shiladi.", 76, "Bizga non yopgan onam"),
        ("«Sayroqi qushidan»da qush kimga tegishli ekani qanday anglashiladi?", ["-i III shaxs egaligini bildiradi", "-dan I shaxs egaligini bildiradi", "sayroqi II shaxs egaligini bildiradi"], "Qush + -i + -dan so‘zida -i egalik, -dan esa bog‘lovchi.", 76, "Savdogar sayroqi qushidan ayrilganiga"),
        ("«Salimjonning dada…» birikmasini to‘g‘ri yozing.", ["Salimjonning dadasi", "Salimjonning dadam", "Salimjonning dadang"], "Dada + -si — u kishining dadasi.", 78, "Mehribon Salimjonning dada"),
    ],
)

practice(
    "Egalik qo‘shimchalarida birlik va ko‘plik shakllari",
    ("So‘zlovchi va tinglovchi soni", "Mening yurtim I shaxs birlik, bizning yurtimiz I shaxs ko‘plik. Sening yurting II shaxs birlik; sizning yurtingiz ko‘plik yoki hurmat shaklida ishlatilishi mumkin.", 80, YURT),
    ("Egalik va otning ko‘pligi", "Qo‘shimcha kimga tegishli ekanini bildirayotganini ajrating. Bizning uyimizda uy bitta bo‘lishi mumkin, -imiz esa uy bizga tegishli ekanini bildiradi.", 80, SON),
    ("Bobolarimiz shakli", "«Bizning bobolar…» birikmasini to‘ldiring.",
     ["Bobolar — boboning ko‘plik shakli.", "-imiz egalikni so‘zlovchi guruhga bog‘laydi."],
     "bizning bobolarimiz", 79, "Bizning bobolar... kimlar bo‘lgan"),
    [
        ("«Yurtim»ni bizga tegishli qilib yozing.", "yurtimiz", "-imiz I shaxs ko‘plik egaligini bildiradi.", 80, YURT),
        ("«Bizning uyimiz» birikmasida -imiz nimani bildiradi?", ["uy bizga tegishli ekanini", "uylar sonini", "uyning rangini"], "-imiz egalik shakli. Uy so‘zi birlikda.", 80, SON),
        ("«Sening yurting»dagi egalik shaxs va soni qaysi?", ["II shaxs birlik", "I shaxs birlik", "III shaxs ko‘plik"], "Sening va -ing II shaxs birlikni ko‘rsatadi.", 80, YURT),
        ("«Bizning bobolarimiz»da bobolar ko‘pligini qaysi qism belgilaydi?", "-lar", "-lar otning ko‘pligini, -imiz kimga tegishliligini bildiradi.", 79, "Bizning bobolar... kimlar bo‘lgan"),
        ("«Telefon» so‘zini «sizning»ga mos yozing.", "telefoningiz", "Telefon undosh bilan tugaydi va -ingiz qo‘shiladi.", 80, "Velosiped, telefon, oyna so‘zlarini"),
    ],
)

practice(
    "Unli va undoshdan keyin egalik qo‘shimchasini tanlash",
    ("Unlidan keyin", "Ona, oyna yoki vazifa kabi unli bilan tugagan otlarga -m, -ng, -si, -miz yoki -ngiz qo‘shiladi.", 83, UNLI),
    ("Undoshdan keyin", "Vatan, kitob yoki xohish kabi undosh bilan tugagan otlarda -im, -ing, -i, -imiz yoki -ingiz shakllari keladi.", 83, UNDOSH),
    ("Ikkita asosni taqqoslash", "«Vazifa» va «xohish»ni mening so‘zimga moslang.",
     ["Vazifa a bilan tugaydi: vazifa + -m.", "Xohish sh undoshi bilan tugaydi: xohish + -im."],
     "mening vazifam, mening xohishim", 86, "xohishim II xohishing xohishingiz"),
    [
        ("«Mening Vatan…» birikmasini to‘ldiring.", "Vatanim", "Vatan n undoshi bilan tugaydi, -im keladi.", 85, "O‘zbekiston - mening Vatanim"),
        ("«Uning ashula…» birikmasida qaysi qo‘shimcha mos?", ["-si", "-i", "-m"], "Ashula unli bilan tugaydi, III shaxs shakli -si.", 84, "boychechak haqidagi ashulasi yoqib qoldi"),
        ("«Bizning vazifa…» birikmasidagi to‘liq otni yozing.", "vazifamiz", "Vazifa oxirida a unlisi bor, -miz qo‘shiladi.", 86, "Birlik Ko‘plik 1 vazifamiz"),
        ("«Sening xohish…» shakli qaysi?", ["xohishing", "xohishng", "xohishim"], "Xohish undosh bilan tugaydi, -ing qo‘shiladi.", 86, "xohishim II xohishing xohishingiz"),
        ("Qaysi juftlik to‘g‘ri yozilgan?", ["onang, kitobing", "onaing, kitobng", "onas, kitobsi"], "Ona unli bilan, kitob undosh bilan tugaydi.", 83, UNLI),
    ],
)

practice(
    "Egalik qo‘shilganda tovush almashishi va tushishi",
    ("Almashadigan tovush", "Ayrim otlarda egalik qo‘shilganda oxirgi k — g, q — g‘ ga aylanadi: teragi, qishlog‘i.", 83, ALMASH),
    ("Tushadigan tovush va istisno", "O‘rin — o‘rni, shahar — shahri shakllarida ikkinchi bo‘g‘indagi unli tushadi. Noki, idroki, huquqi shakllarida asos undoshi saqlanadi.", 83, TUSH),
    ("Ikki xil o‘zgarish", "«Qishloq» va «shahar»ga III shaxs egalik qo‘shimchasini qo‘shing.",
     ["Qishloq oxiridagi q g‘ ga aylanadi.", "Shahar so‘zining ikkinchi a unlisi tushadi."],
     "qishlog‘i, shahri", 83, "teragi, qishlog‘i"),
    [
        ("«Terak»ka III shaxs egalik qo‘shimchasini qo‘shib yozing.", "teragi", "Terak oxiridagi k g ga almashadi.", 83, "teragi, qishlog‘i"),
        ("«O‘rin»ga III shaxs egalik qo‘shimchasini qo‘shing.", "o‘rni", "Ikkinchi bo‘g‘indagi i tushadi.", 83, TUSH),
        ("«Huquq»ning III shaxs egalikli shakli qaysi?", ["huquqi", "huqug‘i", "huquqsi"], "Huquqi shaklida q saqlanadi.", 83, ISTISNO),
        ("«Po‘choq» so‘ziga -i qo‘shilganda qaysi shakl keladi?", "po‘chog‘i", "Oxirgi q g‘ ga aylanadi.", 86, "qattiq po‘chog‘i"),
        ("Qaysi juftlikda asos undoshi saqlangan?", ["nok — noki", "terak — teragi", "qishloq — qishlog‘i"], "Nokda k saqlanadi.", 83, ISTISNO),
    ],
)

sys.exit(finish())
