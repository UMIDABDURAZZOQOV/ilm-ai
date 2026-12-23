"""Ona tili 7-sinf, 17-mavzu: «Boburnoma» – memuar asar (PDF 163–170)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 17, "«Boburnoma» – memuar asar", "grade7/g7-ch17-boburnoma.json", first=32)

D = "ona-tili-7/"
bobur = pic(D + "p163-bobur.webp", 163, "295,282,519,566", raw=True)
safar = pic(D + "p165-bobur-safarda.webp", 165, "0,459,595,842", raw=True)
qodiriy = pic(D + "p168-abdulla-qodiriy.webp", 168, "398,308,548,510", raw=True)

# 32 ─ Memuar asar va tabdil
lesson(
    "«Boburnoma»: memuar asar va tabdil",
    figures=[bobur, safar],
    cards=[
        rule("Memuar",
             "**Memuar** (fransuzcha «xotiralar, esdaliklar») — muallif o‘tmishda **o‘zi ishtirok etgan yoki "
             "guvohi bo‘lgan** voqealar haqidagi xotiralari bayon qilingan asar, yodnoma. Muallif tarixni "
             "haqqoniy yoritishga urinadi, shuning uchun memuarga ko‘pincha **tarixiy manba** sifatida qaraladi.",
             166, "o‘zi ishtirok etgan yoki guvohi bo‘lgan voqealar"),
        rule("Tabdil",
             "**Tabdil** («o‘zgartirish, almashtirish») — hozirgi odamlar tushunishi qiyin tilda (masalan, eski "
             "turkiyda) yozilgan matnni **zamonaviy tilga moslashtirish**: «Farg‘ona viloyatining poytaxtidur» → "
             "«...poytaxtidir».",
             164, "matnni zamonaviy tilga moslashtirish"),
        card("Eski so‘z — yangi so‘z",
             "**oshlig‘i** → g‘allasi; **vofir** → mo‘l; **farovon** → ko‘p; **qovun mahalida** → qovun pishig‘ida; "
             "**noshpoti** → nok. Qo‘shimchalar ham o‘zgaradi: bo‘lur → bo‘ladi, qilg‘ondur → qurgan, erdi → edi.",
             164, "oshlig‘i g‘allasi vofir mo‘l"),
        card("Umarshayx Mirzo ta’rifi",
             "Bobur otasini shunday ta’riflaydi: «past **bo‘yluq** (bo‘yli), **tegirma** (yumaloq) soqolliq, "
             "**qo‘ba** (sarg‘ish) yuzluk, **tanbal** (semiz) kishi edi. To‘nni **bisyor** (rosa) tor kiyar edi».",
             164, "To‘nni bisyor tor kiyar edi"),
        card("Boburning shoh asari",
             "«Boburnoma» deyarli **50 yillik** Movarounnahr, Xuroson, Hindiston voqealarini aks ettiradi. "
             "Bobur — podshoh, shoir, tilshunos, etnograf. U asarda **faqat rostini yozishga** ahd qilgan. "
             "Fransuz tarjimoni Pave de Kurteyl uni iroda va matonatli shaxs deb ataydi.",
             165, "faqat rostini yozishga ahd qilgan", figs=["p163-bobur", "p165-bobur-safarda"]),
    ],
    examples=[
        ex("Tabdil qilamiz",
           "«Alisherbek naziri yo‘q kishi erdi» gapini zamonaviy tilga o‘giring.",
           ["naziri yo‘q — o‘xshashi yo‘q.", "erdi — edi."],
           "Alisherbek o‘xshashi yo‘q kishi edi.", 163, "Alisherbek o‘xshashi yo‘q kishi edi"),
        ex("Yana bir parcha",
           "«Samarqandni Iskandar bino qilg‘ondur» gapining tabdilini yozing.",
           ["bino qilmoq — qurmoq.", "-g‘ondur → -gan."],
           "Samarqandni Iskandar qurgan.", 163, "Samarqandni Iskandar qurgan"),
    ],
    qs=[
        ch("«Memuar» so‘zi fransuzchada nimani anglatadi?",
           ["xotiralar, esdaliklar", "sayohat", "qissa", "she’rlar to‘plami"],
           ["Memuar — xotiralar, esdaliklar."],
           166, "xotiralar, esdaliklar"),
        ch("Memuar asarda muallif nima haqida yozadi?",
           ["o‘zi ishtirok etgan yoki guvohi bo‘lgan voqealar", "to‘qima ertaklar", "kelajak haqida",
            "boshqa xalqlar afsonalari"],
           ["O‘zi ishtirok etgan yoki guvohi bo‘lgan voqealar."],
           166, "o‘zi ishtirok etgan yoki guvohi bo‘lgan voqealar"),
        ch("Tabdil nima?",
           ["eski tildagi matnni zamonaviy tilga moslashtirish", "chet tilidan tarjima",
            "matnni qisqartirish", "she’rni nasrga aylantirish"],
           ["Tabdil — zamonaviy tilga moslashtirish."],
           164, "matnni zamonaviy tilga moslashtirish"),
        ch("«oshlig‘i» so‘zining tabdili qaysi?",
           ["g‘allasi", "mevasi", "qovuni", "noki"],
           ["oshlig‘i — g‘allasi."],
           164, "oshlig‘i g‘allasi vofir mo‘l"),
        ch("«noshpoti» so‘zi hozir qanday ataladi?",
           ["nok", "olma", "uzum", "qovun"],
           ["noshpoti — nok."],
           163, "Andijonning nokidan yaxshiroq nok"),
        ch("«poytaxtidur» so‘zining hozirgi shakli qaysi?",
           ["poytaxtidir", "poytaxtdur", "poytaxtimiz", "poytaxtlar"],
           ["-dur → -dir."],
           163, "Farg‘ona viloyatining poytaxtidir"),
        ch("«bisyor» so‘zining ma’nosi qaysi?",
           ["rosa, juda", "semiz", "yumaloq", "belbog‘"],
           ["bisyor — rosa."],
           164, "To‘nni bisyor tor kiyar edi"),
        ch("«Boburnoma» necha yillik voqealarni aks ettiradi?",
           ["deyarli 50 yillik", "10 yillik", "100 yillik", "5 yillik"],
           ["Deyarli 50 yillik."],
           165, "deyarli 50 yillik Movarounnahr"),
        ch("Bobur asarni yozishda nimaga ahd qilgan?",
           ["faqat rostini yozishga", "faqat urushlarni yozishga", "she’r bilan yozishga",
            "qisqa yozishga"],
           ["Ma’lumotlarning faqat rostini yozishga."],
           165, "faqat rostini yozishga ahd qilgan"),
        txt("«Boburnoma»ni fransuz tiliga kim tarjima qilgan? (familiyasi)",
            "Kurteyl", ["Pave de Kurteyl."],
            165, "fransuz tiliga tarjima qilgan Pave de Kurteyl", accept=["Pave de Kurteyl", "de Kurteyl"]),
    ],
)

# 33 ─ Ko‘chirma gap shakllari va tarjimayi hol
lesson(
    "Ko‘chirma gap va tarjimayi hol",
    figures=[qodiriy],
    cards=[
        rule("Ko‘chirma gap shakllari",
             "1) Muallif gapi: «Ko‘chirma gap». 2) «Ko‘chirma gap, – muallif gapi, – ko‘chirma gap». "
             "3) Muallif gapi: «Ko‘chirma gap», – muallif gapi. Masalan: Pave de Kurteyl: «Bobur – irodali "
             "shaxs», – deb yozgan.",
             166, "ko‘chirma gapning turli xil shakllarida"),
        rule("Tarjimayi hol: ikki uslub",
             "**Rasmiy** tarjimayi holda: aniq sanalar (yil, oy, kun), ma’lumotlar **ketma-ketlikda**, muayyan "
             "**qolip**, ma’lumotlarning aniqligi. **Badiiy** tarjimayi holda: **ko‘chma ma’noli** so‘zlar, "
             "**tasviriy vositalar**, **iboralar**.",
             169, "Badiiy uslubdagi va rasmiy uslubdagi tarjimayi holni yozish"),
        card("Abdulla Qodiriy: ikki matn",
             "Badiiy: «1894-yilning 10-aprel kuni toshkentlik Qodir ota oilasida ikkinchi o‘g‘il dunyoga keldi». "
             "Rasmiy: «Abdulla Qodiriy 1894-yilning 10-aprelida Toshkent shahrida dunyoga keldi. Birinchi ustozi "
             "mulla Olim bo‘lgan».",
             168, "Abdulla Qodiriy 1894-yilning 10-aprelida Toshkent shahrida", figs=["p168-abdulla-qodiriy"]),
        card("Ko‘p ma’noli iboralar",
             "**So‘z bermoq**: 1) ahd-u paymon qilmoq; 2) so‘zlash navbatini bermoq. **O‘ng kelmoq**: 1) qulay "
             "bo‘lmoq; 2) chinga aylanmoq. **Balog‘atga yetmoq**: 1) oila qurish yoshiga yetmoq; 2) biror sohada "
             "yetuk darajaga erishmoq.",
             169, "Ahd-u paymon qilmoq"),
        card("Eski so‘zlar lug‘ati",
             "«Boburnoma»dan: **bog‘ot** — bog‘lar; **yovuq** — yaqin; **aksar** — aksariyat; **oshyonliq** — "
             "qavatli; **jum’a** masjidi — jome’; **sangtarosh** — tosh yo‘nuvchi; **mavsum** — ma’lum.",
             168, "Samarqand arkida Temurbek bir ulug‘ ko‘shk solibtur"),
    ],
    examples=[
        ex("Ko‘chirma gap tuzamiz",
           "«Pave de Kurteyl Boburni har qanday sinovga bardosh bera oluvchi shaxs deb yozgan.» "
           "Ko‘chirma gap shaklida yozing.",
           ["Muallif gapi oldin kelsa, undan keyin ikki nuqta.", "Ko‘chirma gap qo‘shtirnoqqa olinadi."],
           "Pave de Kurteyl yozadi: «Bobur – har qanday sinovga bardosh bera oluvchi shaxs».", 166,
           "deb yozgan Pave de Kurteyl"),
        ex("Rasmiy uslubga o‘giramiz",
           "«Toshkentlik Qodir ota oilasida ikkinchi o‘g‘il dunyoga keldi» gapini rasmiy uslubda yozing.",
           ["Aniq ism va sana kerak.", "Ko‘chma ifodasiz, qisqa."],
           "Abdulla Qodiriy 1894-yil 10-aprelda Toshkent shahrida tug‘ilgan.", 169,
           "Abdulla Qodiriy 1894-yilning 10-aprelida"),
    ],
    qs=[
        ch("Muallif gapi ko‘chirma gapdan oldin kelsa, muallif gapidan keyin qaysi belgi qo‘yiladi?",
           ["ikki nuqta", "vergul", "nuqta", "so‘roq belgisi"],
           ["Muallif gapi: «Ko‘chirma gap»."],
           166, "ko‘chirma gapning turli xil shakllarida"),
        ch("Ko‘chirma gap muallif gapidan oldin kelsa, ko‘chirma gapdan keyin qaysi belgilar qo‘yiladi?",
           ["vergul va tire", "ikki nuqta", "nuqta", "ko‘p nuqta"],
           ["«Ko‘chirma gap», – muallif gapi."],
           166, "ko‘chirma gapning turli xil shakllarida"),
        ch("Qaysi belgi rasmiy uslubdagi tarjimayi holga xos?",
           ["aniq sanalar", "ko‘chma ma’noli so‘zlar", "tasviriy vositalar", "iboralar"],
           ["Aniq sanalar — rasmiy uslub belgisi."],
           169, "aniq sanalar, yil, oy, kunning ifodalanishi"),
        ch("Qaysi belgi badiiy uslubdagi tarjimayi holga xos?",
           ["ko‘chma ma’noli so‘zlar", "muayyan qolip", "aniq sanalar", "qat’iy ketma-ketlik"],
           ["Ko‘chma ma’noli so‘zlar — badiiy uslub belgisi."],
           169, "ko‘chma ma‘nodagi so‘zlar aniq sanalar"),
        ch("«So‘z bermoq» iborasining ma’nolaridan biri qaysi?",
           ["ahd-u paymon qilmoq", "kasal bo‘lmoq", "uxlamoq", "xafa bo‘lmoq"],
           ["So‘z bermoq — ahd-u paymon qilmoq."],
           169, "Ahd-u paymon qilmoq"),
        ch("«O‘ng kelmoq» iborasining ma’nolaridan biri qaysi?",
           ["qulay bo‘lmoq", "o‘ng tomonga yurmoq", "kech qolmoq", "adashmoq"],
           ["O‘ng kelmoq — qulay bo‘lmoq."],
           169, "O‘ng kelmoq. 1. Qulay bo‘lmoq"),
        ch("«Boburnoma»dagi «yovuq» so‘zining ma’nosi qaysi?",
           ["yaqin", "uzoq", "katta", "qadimiy"],
           ["yovuq — yaqin."],
           168, "Ohanin darvozasig‘a yovuq"),
        ch("«to‘rt oshyonliq» birikmasidagi «oshyonliq» hozir qanday ataladi?",
           ["qavatli", "eshikli", "gumbazli", "derazali"],
           ["oshyonliq — qavatli."],
           168, "to‘rt oshyonliq"),
        ch("Abdulla Qodiriy qachon tug‘ilgan?",
           ["1894-yil 10-aprelda", "1904-yilda", "1912-yilda", "1925-yilda"],
           ["1894-yilning 10-aprelida."],
           168, "1894-yilning 10-aprelida Toshkent"),
        ch("Abdulla Qodiriyning birinchi ustozi kim bo‘lgan?",
           ["mulla Olim", "Qodir ota", "Abulqosim shayx", "Cho‘lpon"],
           ["Birinchi ustozi mulla Olim."],
           168, "Birinchi ustozi mulla Olim"),
    ],
)

sys.exit(finish())
