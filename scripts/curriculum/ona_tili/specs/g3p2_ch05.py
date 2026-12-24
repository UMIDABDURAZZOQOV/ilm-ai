"""3-sinf, 2-qism: bog‘lovchi qo‘shimchalar, ijodiy loyiha va takrorlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p2", 5, "Bog‘lovchi qo‘shimchalar va takrorlash",
      "grade3/g3p2-ch05-boglovchi-qoshimchalar-va-takrorlash.json", first=17)


def practice(title, rule_card, work_card, example, questions):
    lesson(title, cards=[rule(*rule_card), card(*work_card)], examples=[ex(*example)],
           qs=[ch(prompt, options, [solution], page, quote)
               for prompt, options, solution, page, quote in questions])


BOGLASH = "-ning, -ni, -ga, -da, -dan qo‘shimchalari gapda so‘zlarni bir-biriga bog‘laydi"
BIRIKMA = "bog‘lovchi qo‘shimchalarni qo‘shib, so‘z birikmalari hosil qiling"
TARKIB = "Ajratib ko‘rsatilgan so‘zlarni tarkibiga ko‘ra"
TARTIB = "Nima mumkin-u, nima mumkin emas?"
REJA = "Juftliklarda muhokama qilib jadvalni toldiring"

practice(
    "Bog‘lovchi qo‘shimchalar: so‘roqqa mos birikma tuzish",
    ("Bog‘lovchi qo‘shimchalar", "-ning, -ni, -ga, -da, -dan qo‘shimchalari so‘zlarni gapda bog‘laydi. Kerakli qo‘shimchani savol yordamida tanlang.", 66, BOGLASH),
    ("Yo‘nalish, o‘rin va chiqish", "Qayerga? so‘rog‘ida -ga, qayerda? so‘rog‘ida -da, qayerdan? so‘rog‘ida -dan kerak bo‘lishi mumkin.", 73, "So‘zlardan birikma hosil qiling va yozing"),
    ("To‘ldirish", "«Jurnal … olmoq» birikmasini to‘ldiring.",
     ["Nimani olmoq? Jurnalni.", "Jurnalga -ni qo‘shamiz."], "jurnalni olmoq", 73, "Jurnal -ni chiqmoq"),
    [
        ("«Maktab… bormoq» birikmasiga qaysi qo‘shimcha mos?", ["-ga", "-ni", "-ning"], "Qayerga bormoq? Maktabga.", 70, BIRIKMA),
        ("«Qutida saqlamoq» birikmasida -da qaysi savolga javob beradi?", ["qayerda?", "qayerdan?", "kimning?"], "Qutida so‘zi saqlash joyini bildiradi.", 66, BOGLASH),
        ("«Qayerdan chiqmoq?» savoliga qaysi javob mos?", ["ustaxonadan", "ustaxonaga", "ustaxonaning"], "Chiqish joyini -dan orqali ifodalaymiz.", 73, "So‘zlardan birikma hosil qiling va yozing"),
        ("«Mushuk… ko‘zi» birikmasiga qaysi qo‘shimcha kerak?", ["-ning", "-ni", "-da"], "Nimaning ko‘zi? Mushukning ko‘zi.", 73, "Ustaxona -ning ko‘zi"),
        ("«Daftar… ochmoq» birikmasi qanday yoziladi?", ["daftarni ochmoq", "daftarda ochmoq", "daftarning ochmoq"], "Nimani ochmoq? Daftarni.", 71, "So‘zlarni o‘zaro bog‘lovchi qo‘shimchalarni tegishlicha belgilang"),
    ],
)

practice(
    "Bog‘lovchi va yasovchi qo‘shimchalarni matnda farqlash",
    ("Ikki vazifa", "Yasovchi qo‘shimcha yangi so‘z hosil qiladi. Bog‘lovchi qo‘shimcha so‘zni gapdagi boshqa so‘zga bog‘laydi.", 66, BOGLASH),
    ("So‘zni qismlarga ajratish", "Avval asosni toping. Har bir qo‘shimcha yangi ma’no yasayaptimi yoki so‘zni gapga bog‘layaptimi, tekshiring.", 74, TARKIB),
    ("Ikki qo‘shimchali so‘z", "«Doirachida» so‘zini qismlarga ajrating.",
     ["Doira — asos. -chi shu mashg‘ulot qatnashchisini bildiradigan so‘z yasaydi.", "-da so‘zni gapdagi boshqa so‘z bilan bog‘laydi."],
     "doira + -chi + -da", 75, "Osmonda, daraxtning, doirachida"),
    [
        ("«Osmonda» so‘zining asosi qaysi?", ["osmon", "osmonda", "-da"], "Osmon — asos, -da — bog‘lovchi qo‘shimcha.", 75, "Osmonda, daraxtning, doirachida"),
        ("«Daraxtning bargi» birikmasida -ning nimani bajaradi?", ["daraxtni barg so‘ziga bog‘laydi", "yangi daraxt turini bildiradi", "barglarning sonini aytadi"], "-ning barg nimaga tegishli ekanini ko‘rsatadi.", 75, "Osmonda, daraxtning, doirachida"),
        ("«Tuzsiz osh» birikmasida -siz qaysi vazifada?", ["yangi ma’noli so‘z yasaydi", "osh so‘zini kesimga bog‘laydi", "joyni bildiradi"], "Tuzsiz — tuzi yo‘q degani.", 76, "Do‘stsiz boshim - tuzsiz oshim"),
        ("«O‘lkalardan uchib keldi» birikmasidagi -dan nimani bildiradi?", ["qayerdan uchib kelganini", "qayerga uchib borganini", "qushlarning sonini"], "O‘lkalardan — qayerdan? savoliga javob.", 74, "qushlar turli o‘lkalardan uchib"),
        ("Qaysi juftlikda birinchi qo‘shimcha yasovchi, ikkinchisi bog‘lovchi?", ["-siz, -da", "-da, -siz", "-da, -dan"], "-siz yangi ma’no beradi, -da gapdagi so‘zlarni bog‘laydi.", 74, TARKIB),
    ],
)

practice(
    "Ijodkorlik soati: «Men tartibli bolaman!»",
    ("Qoidani aniq yozing", "Uyda yoki maktabda mumkin bo‘lgan va mumkin bo‘lmagan ishlarni ikki ustunga ajrating. Har bir fikrni gap bilan bering.", 77, TARTIB),
    ("Juftlikdagi loyiha", "Sherigingiz bilan har ustun uchun ikki qoida yozing. Keyin gaplardagi -ni, -ga, -da, -dan yoki -ning qo‘shimchalaridan namunalar toping.", 77, REJA),
    ("Ikki ustunli jadval", "Kitob bilan ishlash uchun ikki qoida yozing.",
     ["Birinchi ustunga to‘g‘ri ishni yozing.", "Ikkinchi ustunga qilinmasligi kerak bo‘lgan ishni yozing."],
     "Mumkin: kitobni o‘qib, javonga qo‘yish. Mumkin emas: kitobning varag‘ini yirtish.", 77, TARTIB),
    [
        ("Qaysi qoida «Mumkin» ustuniga mos?", ["Kitobni joyiga qo‘yish.", "Kitobning varag‘ini yirtish.", "Daftarni ataylab ho‘llash."], "Kitobni joyiga qo‘yish tartibli ish.", 77, TARTIB),
        ("Foydalanilgan kitob haqida qaysi qoida aniq?", ["O‘qigan kitobni javonga qaytaring.", "Kitob yaxshi.", "Bu joyda narsalar bor."], "Qoida kim nima qilishi kerakligini ko‘rsatadi.", 77, REJA),
        ("«Kitobni javonga qo‘ydim» gapida yo‘nalishni qaysi so‘z bildiradi?", ["javonga", "kitobni", "qo‘ydim"], "Qayerga qo‘ydim? Javonga.", 78, "so‘zini bog‘lab, gap tuzing"),
        ("«Kitobning varag‘i» birikmasida -ning qanday savolga javob beradi?", ["nimaning?", "nimani?", "qayerga?"], "Nimaning varag‘i? Kitobning.", 78, "Muzqaymoqning mevaligidan sotib oldim"),
        ("Juftlikdagi jadvalni yakunlashdan avval nimani tekshirasiz?", ["Har gap tegishli ustunda ekanini.", "Ikki ustunda faqat bir xil gap borligini.", "Gaplarda umuman fe’l yo‘qligini."], "Har bir qoida mumkin yoki mumkin emas ustuniga mos bo‘lishi kerak.", 77, REJA),
    ],
)

practice(
    "Takrorlash: nutq, gapning maqsadi va tinish belgilari",
    ("Gap va matn", "Gap tugallangan fikrni bildiradi. Mazmunan bog‘langan bir nechta gap matn hosil qiladi.", 79, "Nutq nimalardan tuziladi"),
    ("Gapning oxiri", "Darak gap odatda nuqta, so‘roq gap so‘roq belgisi bilan tugaydi. Kuchli his bilan aytilgan gapda undov belgisi ishlatiladi.", 80, "Darak gap oxiriga qaysi tinish belgisi qo‘yiladi"),
    ("Belgilarni tanlash", "«Qor yog‘di / Hovliga chiqamizmi» gaplarini yozing.",
     ["Birinchi gap xabar beradi va nuqta bilan tugaydi.", "Ikkinchi gap savol beradi va so‘roq belgisi bilan tugaydi."],
     "Qor yog‘di. Hovliga chiqamizmi?", 80, "Darak gap oxiriga qaysi tinish belgisi qo‘yiladi"),
    [
        ("Qaysi gaplar bitta matn hosil qiladi?", ["Yomg‘ir yog‘di. Ko‘chada ko‘lmak paydo bo‘ldi.", "Yomg‘ir yog‘di. Beshga uch qo‘shilsa sakkiz bo‘ladi.", "Kitob o‘qidim. Toshkent katta shahar."], "Birinchi juftlikda ikkinchi gap birinchisining natijasini aytadi.", 79, "Nutq nimalardan tuziladi"),
        ("«Chumchuq uchdi» gapining oxiriga qaysi belgi kerak?", [".", "?", ","], "Darak gap xabar beradi, oxiriga nuqta qo‘yiladi.", 80, "Darak gap oxiriga qaysi tinish belgisi qo‘yiladi"),
        ("Qaysi gap xabar olish maqsadida aytilgan?", ["Qayerga ketyapsan?", "Men uyga ketyapman.", "Uyga qayt."], "Qayerga? savoli yo‘nalishni aniqlaydi.", 80, "Darak gap oxiriga qaysi tinish belgisi qo‘yiladi"),
        ("Qaysi gap kuchli quvonchni ifodalaydi?", ["Voy, kubokni yutdik!", "Kubok javonda turibdi.", "Kubok qayerda?"], "Quvonchli ohang undov belgisi bilan berilgan.", 80, "nuqta B) so‘roq belgisi D) undov belgisi"),
        ("Qaysi so‘zda ikki t yoziladi?", ["yetti", "yeti", "yettti"], "Yetti so‘zida yonma-yon ikkita t yoziladi.", 81, "Qaysi so‘zda harf tushib qolgan?"),
    ],
)

practice(
    "Takrorlash: gap bo‘laklari va so‘z tarkibi",
    ("Gapni tahlil qilish", "Avval ega bilan kesimni toping. Qolgan bo‘laklar qaysi so‘zga bog‘langanini savollar yordamida aniqlang.", 82, "Gapning bosh bolaklari tagiga chizing"),
    ("So‘zni tahlil qilish", "Asosni toping va ma’nosi bog‘liq so‘z bilan solishtiring. Bir xil boshlangan barcha so‘zlar asosdosh bo‘lavermaydi.", 84, "Asosdosh bo‘lmagan so‘zni belgilang"),
    ("Gap va bo‘laklar", "«Daraxt barglari yerga to‘kildi» gapini tahlil qiling.",
     ["Nimalar to‘kildi? Barglar.", "Qayerga to‘kildi? Yerga."], "To‘kildi — kesim, yerga — ikkinchi darajali bo‘lak.", 83, "Daraxt barglari yerga to‘kildi"),
    [
        ("«Daraxt barglari yerga to‘kildi» gapining kesimi qaysi?", ["to‘kildi", "yerga", "barglari"], "Nima qildi? To‘kildi.", 83, "Daraxt barglari yerga to‘kildi"),
        ("«Daraxt barglari yerga to‘kildi» gapida qayerga? savoliga javob qaysi?", ["yerga", "barglari", "to‘kildi"], "Yerga so‘zi harakat yo‘nalishini bildiradi.", 83, "Daraxt barglari yerga to‘kildi"),
        ("Qaysi so‘z «bilimli» va «bilimsiz»ga asosdosh emas?", ["billur", "bilimdon", "bilim"], "Billur so‘zining ma’nosi bilim bilan bog‘liq emas.", 84, "Asosdosh bo‘lmagan so‘zni belgilang"),
        ("Qaysi qatorda faqat so‘z yasovchi qo‘shimchalar bor?", ["-li, -la, -siz", "-da, -dan, -ni", "-chi, -da, -ning"], "-li, -la va -siz yangi ma’noli so‘zlar yasaydi.", 85, "So‘z yasovchi qo‘shimchalar berilgan qatorni toping"),
        ("Faqat asosdosh so‘zlardan tuzilgan qatorni toping.", ["bilimli, bilimdon, bilimsiz", "moy, moyla, mol", "kuchsiz, kuchli, kuchuk"], "Birinchi qatordagi uchala so‘z bilim asosidan yasalgan.", 86, "bilimli, bilimdon, bilimsiz"),
    ],
)

sys.exit(finish())
