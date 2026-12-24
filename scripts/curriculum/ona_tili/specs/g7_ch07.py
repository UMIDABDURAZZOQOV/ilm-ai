"""Ona tili 7-sinf, 7-mavzu: Kelajak kasblari (PDF 64–72)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 7, "Kelajak kasblari", "grade7/g7-ch07-kasblar.json", first=12)

D = "ona-tili-7/"
kasblar = pic(D + "p064-kasblar.webp", 64, "68,268,550,757", raw=True)
zinapoya = pic(D + "p065-zinapoya.webp", 65, "0,586,595,842", raw=True)
diagramma = pic(D + "p067-diagramma.webp", 67, "50,618,505,758", raw=True)
robotlar = pic(D + "p070-robotlar.webp", 70, "71,133,547,397", raw=True)
tabrik = pic(D + "p072-tabrik.webp", 72, "71,446,346,633", raw=True)

# 12 ─ Yuklamalar
lesson(
    "Yuklamalar",
    figures=[kasblar, zinapoya, diagramma],
    cards=[
        rule("Yuklama nima?",
             "So‘z yoki gaplarga **so‘roq, ta’kid, ayirish-chegaralash, gumon, o‘xshatish, inkor** kabi ma’nolarni "
             "yuklovchi so‘z yoki qo‘shimchalar **yuklamalar** deyiladi.",
             67, "kabi ma‘nolarni yuklovchi so‘z yoki qo‘shimchalar yuklamalardir"),
        rule("Yuklamaning ikki guruhi",
             "1) **So‘z-yuklamalar**: axir, hatto, faqat, ham, xuddi, go‘yo, go‘yoki, naq, hech, sira, nahotki, "
             "na ... na. 2) **Qo‘shimcha-yuklamalar**: -mi, -chi, -gina (-kina, -qina), -dir, -u, -yu, -da, -a.",
             67, "Ularning birinchi guruhi so‘z-yuklamalar, ikkinchi guruhi esa qo‘shimcha-yuklamalar hisoblanadi"),
        card("Yuklama ma’nolari",
             "Raqib bu usuldan xabardor ekan-**da** (ta’kid). Bizni **faqat** direktorning qarori qutqarib qola oladi "
             "(ayirish-chegaralash). Sobirov qaydnomaga kiritilmagan**dir** (gumon). Yuklama olib tashlansa, gap "
             "mazmunidagi qo‘shimcha ma’no yo‘qoladi.",
             67, "Raqib bu usuldan xabardor ekan-da"),
        card("Kasb nomlarining imlosi",
             "To‘g‘ri yozing: **injiniring** sohasi mutaxassislari, **IT** mutaxassislari, **logist**-naqliyotchilar, "
             "**jurnalist** va **imijmeyker**lar, **energetik**lar, **nanotexnolog**lar, **turizm** sohasi "
             "**mutaxassis**lari, **xizmat** ko‘rsatish sohasi mutaxassislari.",
             66, "Berilgan so‘zlar ichidan to‘g‘ri yozilganini aniqlab",
             figs=["p064-kasblar", "p065-zinapoya"]),
        card("Kasb tanlashga nima ta’sir qiladi?",
             "U-REPORT platformasi 2019-yilda 6300 dan ortiq yoshlar o‘rtasida so‘rovnoma o‘tkazdi. Kasb "
             "tanlashga ta’sir qiluvchi omillar: shaxsiy qobiliyat (34%), kasbga muhabbat (20%), moliyaviy "
             "imkoniyatlar (20%), ota-onalar qarori (11%).",
             68, "Unda 6300 dan ortiq o‘zbekistonlik yoshlar qatnashdi", fig="p067-diagramma"),
    ],
    examples=[
        ex("Yuklamani topamiz",
           "«Bizni bu azobdan faqat direktorning qarori qutqarib qola oladi.» Yuklamani toping va ma’nosini ayting.",
           ["«faqat» so‘zi gapga qo‘shimcha ma’no yuklayapti.", "U boshqa yo‘lni chiqarib, bittasini ajratib "
            "ko‘rsatadi."],
           "faqat — ayirish-chegaralash", 67, "Bizni bu azobdan faqat direktorning qarori qutqarib qola oladi"),
    ],
    qs=[
        ch("Yuklamalar nima?",
           ["so‘z yoki gapga qo‘shimcha ma’no yuklovchi so‘z va qo‘shimchalar", "harakat bildiruvchi so‘zlar",
            "gapning bosh bo‘laklari", "so‘z yasovchi qo‘shimchalar"],
           ["Yuklamalar so‘roq, ta’kid, gumon kabi ma’nolarni yuklaydi."],
           67, "kabi ma‘nolarni yuklovchi so‘z yoki qo‘shimchalar yuklamalardir"),
        ch("Yuklamalar qanday guruhlarga bo‘linadi?",
           ["so‘z-yuklamalar va qo‘shimcha-yuklamalar", "sodda va qo‘shma", "tub va yasama", "bosh va ikkinchi darajali"],
           ["Birinchi guruh so‘z-yuklamalar, ikkinchisi qo‘shimcha-yuklamalar."],
           67, "Ularning birinchi guruhi so‘z-yuklamalar"),
        ch("Qaysi biri so‘z-yuklama?",
           ["hatto", "-mi", "-chi", "-dir"],
           ["axir, hatto, faqat, ham — so‘z-yuklamalar."],
           67, "axir, hatto, faqat, ham, xuddi, go‘yo"),
        ch("Qaysi biri qo‘shimcha-yuklama?",
           ["-gina", "faqat", "xuddi", "hech"],
           ["-mi, -chi, -gina, -dir — qo‘shimcha-yuklamalar."],
           67, "-mi, -chi, -gina (-kina, -qina), -dir"),
        ch("«...qaydnomaga kiritilmagandir.» -dir yuklamasi qanday ma’no bildiradi?",
           ["gumon", "so‘roq", "inkor", "o‘xshatish"],
           ["-dir — ishonchsizlik, gumon."],
           67, "Sobirov qaydnomaga kiritilmagandir"),
        ch("«xuddi», «go‘yo» yuklamalari qanday ma’no bildiradi?",
           ["o‘xshatish", "so‘roq", "ayirish-chegaralash", "gumon"],
           ["xuddi, go‘yo — o‘xshatish."],
           67, "xuddi, go‘yo, go‘yoki, naq, hech, sira"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["Injiniring", "Injenering", "Injeynering", "Injinering"],
           ["To‘g‘ri yozilishi: injiniring."],
           66, "Injiniring sohasi mutaxassislari"),
        ch("Qaysi qator to‘g‘ri yozilgan?",
           ["Turizm sohasi mutaxassislari", "Turizim sohasi mutaxasislari", "Turizm soxasi mutahassislari",
            "Turizim soxasi mutaxassislari"],
           ["turizm, soha, mutaxassis — shunday yoziladi."],
           66, "Turizm sohasi mutaxassislari"),
        txt("So‘rovnomaga ko‘ra kasb tanlashga eng ko‘p ta’sir qiladigan omil necha foiz? (faqat sonni yozing)",
            "34", ["Shaxsiy qobiliyat — 34%."],
            68, "shaxsiy qobiliyat (34%)"),
    ],
)

# 13 ─ Fe’lning tuzilishi va gap bo‘laklari
lesson(
    "Fe’lning tuzilishi va gap bo‘laklari",
    figures=[robotlar, tabrik],
    cards=[
        rule("Bosh bo‘laklar",
             "**Kesim** gapni shakllantiruvchi asosiy bo‘lak; gapning maqsadi, zamoni va shaxs-soni kesim orqali "
             "ifodalanadi. **Ega** kesimdagi harakatning bajaruvchisini — kim yoki nima haqida gap borayotganini "
             "ko‘rsatadi. Kesim va ega gapning asosiy mazmunini ifodalagani uchun **bosh bo‘laklar** deyiladi.",
             71, "Kesim va ega gapning asosiy mazmunini ifodalagani bois bosh bo‘laklar deyiladi"),
        rule("Ikkinchi darajali bo‘laklar",
             "«Romanning oxirgi 28 sahifasini bultur Anvar tarjima qilgan edi.» Asosiy mazmun — Anvar tarjima "
             "qilgani; qachon, nimani tarjima qilgani — **ikkinchi darajali bo‘laklar**. Kesim bilan bog‘lanmaydigan "
             "**undalma, kirish va kiritmalar** doim tinish belgilari bilan ajratiladi: Senga, **do‘stim**, alohida "
             "e’tibor kerak.",
             71, "ular (undalma, kirish va kiritmalar) doim tinish belgilari bilan ajratib yoziladi"),
        card("Fe’llarning tuzilishi",
             "**Sodda** fe’l: tanlamoq, suhbatlashmoq. **Qo‘shma** fe’l (qismlari ajratib yoziladi): shifokor bo‘lmoq, "
             "baxshida etmoq. **Juft** fe’l: yelib-yugurmoq, qo‘llab-quvvatlamoq. **Takroriy** fe’l: o‘ylay-o‘ylay, "
             "ishlab-ishlab. Juft va takroriy fe’llar chiziqcha bilan yoziladi. **Ko‘makchi fe’lli shakl**: aytilmoqda "
             "— aytib kelinmoqda.",
             68, "Sodda fe‘l Qo‘shma fe‘l Juft fe‘l Takroriy fe‘l"),
        card("Kelajakda ishsiz qolmang!",
             "Robotlar 20–30 yildan keyin odamlar bajarayotgan ko‘plab vazifalarni o‘z zimmasiga oladi. Kelajakda "
             "olimlarga, dasturchilarga ehtiyoj ortadi; shifokor, o‘qituvchi va murabbiylar o‘rnini robotlar hech "
             "qachon egallay olmaydi. Kompyuter grafikasi tufayli aktyorlarga ehtiyoj kamayishi mumkin.",
             69, "Chunki bu kasblarni robotlar hech qachon egallay olmaydi", fig="p070-robotlar"),
        card("Iboralar va tabriknoma",
             "**Miridan sirigacha bilmoq** — hamma tafsilotini bilmoq; **uddasidan chiqmoq** — eplamoq; **xamirdan "
             "qil sug‘urganday** — osongina, silliq. Tabriknoma kasb bayramida yoziladi: Tibbiyot xodimlari kuni "
             "bilan samimiy tabriklab, ezgu tilaklar bildiriladi.",
             72, "Tibbiyot xodimlari kuni bilan chin qalbimdan samimiy tabriklab", fig="p072-tabrik"),
    ],
    examples=[
        ex("Bosh bo‘laklarni topamiz",
           "«Romanning oxirgi 28 sahifasini bultur Anvar tarjima qilgan edi.» Bosh bo‘laklar qaysilar?",
           ["Harakat — «tarjima qilgan edi», bu kesim.", "Kim tarjima qilgan? — Anvar, bu ega."],
           "ega — Anvar, kesim — tarjima qilgan edi", 71, "Romanning oxirgi 28 sahifasini bultur Anvar tarjima qilgan edi"),
        ex("Fe’l turini aniqlaymiz",
           "«qo‘llab-quvvatlamoq» fe’li tuzilishiga ko‘ra qaysi tur?",
           ["Ikki xil fe’l juftlashib, chiziqcha bilan yozilgan.", "Bu — juft fe’l."],
           "juft fe’l", 68, "baxshida etmoq qo‘llab-quvvatlamoq ishlab-ishlab"),
    ],
    qs=[
        ch("Gapni shakllantiruvchi asosiy bo‘lak qaysi?",
           ["kesim", "ega", "to‘ldiruvchi", "hol"],
           ["Kesim gapni shakllantiruvchi asosiy bo‘lak sanaladi."],
           71, "Kesim gapni shakllantiruvchi asosiy bo‘lak sanaladi"),
        ch("Gapning maqsadi, zamoni va shaxs-soni qaysi bo‘lak orqali ifodalanadi?",
           ["kesim", "ega", "aniqlovchi", "undalma"],
           ["Bular kesim orqali ifodalanadi."],
           71, "Gapning maqsadi, zamoni va shaxs-soni kesim orqali ifodalanadi"),
        ch("Bosh bo‘laklar qaysilar?",
           ["ega va kesim", "to‘ldiruvchi va hol", "aniqlovchi va ega", "kesim va hol"],
           ["Kesim va ega — bosh bo‘laklar."],
           71, "Kesim va ega gapning asosiy mazmunini ifodalagani bois bosh bo‘laklar deyiladi"),
        ch("Kesimdagi harakatning bajaruvchisini ko‘rsatuvchi bo‘lak qaysi?",
           ["ega", "kesim", "hol", "to‘ldiruvchi"],
           ["Harakat bajaruvchisini ko‘rsatuvchi bo‘lak — ega."],
           71, "Kesimda ifodalangan harakatning bajaruvchisini"),
        ch("«Senga, do‘stim, alohida e’tibor kerak.» «do‘stim» qaysi birlik?",
           ["undalma", "ega", "kesim", "to‘ldiruvchi"],
           ["Murojaat qilingan shaxs — undalma, vergul bilan ajratiladi."],
           71, "Senga, do‘stim, alohida e‘tibor kerak"),
        ch("Undalma, kirish va kiritmalar qanday yoziladi?",
           ["tinish belgilari bilan ajratib", "chiziqcha bilan qo‘shib", "bosh harf bilan", "qo‘shtirnoq ichida"],
           ["Ular doim tinish belgilari bilan ajratib yoziladi."],
           71, "doim tinish belgilari bilan ajratib yoziladi"),
        ch("«yelib-yugurmoq» tuzilishiga ko‘ra qaysi fe’l?",
           ["juft", "takroriy", "qo‘shma", "sodda"],
           ["Ikki fe’l juftlashgan — juft fe’l."],
           68, "bo‘lmoq yelib-yugurmoq o‘ylay-o‘ylay"),
        ch("«baxshida etmoq» tuzilishiga ko‘ra qaysi fe’l?",
           ["qo‘shma", "juft", "takroriy", "sodda"],
           ["Ikki so‘zdan tuzilgan, ajratib yoziladi — qo‘shma fe’l."],
           68, "suhbatlashmoq baxshida etmoq"),
        ch("Matnga ko‘ra qaysi kasb egalarining o‘rnini robotlar hech qachon egallay olmaydi?",
           ["shifokor, o‘qituvchi va murabbiylar", "aktyorlar", "zavod ishchilari", "kassirlar"],
           ["Chunki bu kasblarni robotlar hech qachon egallay olmaydi."],
           69, "Kelajakda shifokor, o‘qituvchi va murabbiylarga ham yaxshi oylik beriladi"),
        ch("Matnga ko‘ra qaysi kasb eng daromadli kasbga aylanadi?",
           ["dasturchilik", "aktyorlik", "haydovchilik", "sotuvchilik"],
           ["Axborot texnologiyalari rivojlangani uchun dasturchilik eng daromadli kasbga aylanadi."],
           69, "dasturchilik eng daromadli kasbga aylanadi"),
    ],
)

sys.exit(finish())
