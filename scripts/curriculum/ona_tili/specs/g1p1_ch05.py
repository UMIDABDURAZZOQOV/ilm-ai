"""Ona tili 1-sinf, 1-qism: harf-tovush mavzulari va takrorlash darslari (7, 9, 11, 12, 14–16, 19, 21, 26, 29-mavzular)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p1", 5, "Harflar va takrorlash", "grade1/g1p1-ch05-harflar-takrorlash.json", first=11)

# 11 ─ 7- va 12-mavzu: takrorlash
lesson(
    "Takrorlash: nutq, matn va unlilar",
    cards=[
        rule("Esingizdami?",
             "Eshitadigan va gapiradigan nutq — **og‘zaki nutq**. Ertak, hikoya, she’r — **matn**; bitta so‘z matn emas. "
             "Unlilar: **a, o, i, u, o‘, e** — ular **bo‘g‘in** hosil qiladi.",
             23, "Biz eshitayotgan yoki talaffuz qilayotgan nutq qanday nutq"),
        card("Bitta harf — yangi so‘z",
             "So‘z boshiga bitta harf qo‘shilsa, yangi so‘z chiqadi: *o‘roq → so‘roq*, *elak → chelak*, "
             "*eshik → teshik*.",
             36, "Foydalanish uchun harflar: t, k, s, q, ch, a"),
    ],
    examples=[
        ex("Undoshlarni sanash",
           "«Istiqlol» so‘zida nechta undosh bor?",
           ["Harflar: I-s-t-i-q-l-o-l.", "Undoshlar: s, t, q, l, l."],
           "5 ta", 23, "Biz eshitayotgan yoki talaffuz qilayotgan nutq qanday nutq"),
    ],
    qs=[
        ch("Biz eshitayotgan yoki gapirayotgan nutq qanday nutq?",
           ["og‘zaki nutq", "yozma nutq", "ifodali gap", "matn"],
           ["Og‘zaki."],
           23, "Biz eshitayotgan yoki talaffuz qilayotgan nutq qanday nutq"),
        ch("Qaysi biri matn hisoblanmaydi?",
           ["bitta so‘z", "ertak", "hikoya", "she’r"],
           ["So‘z matn emas."],
           23, "Quyidagilarning qaysi biri matn hisoblanmaydi"),
        ch("Unli tovushlar to‘g‘ri berilgan qatorni toping.",
           ["a, o, i, u, o‘, e", "a, o, d, u, e, p", "r, q, s, j, d, v", "o‘, k, i, sh, t, m"],
           ["Oltita unli."],
           23, "Biz eshitayotgan yoki talaffuz qilayotgan nutq qanday nutq"),
        ch("«Istiqlol» so‘zida nechta undosh tovush bor?",
           ["5 ta", "3 ta", "4 ta", "6 ta"],
           ["s, t, q, l, l."],
           23, "Biz eshitayotgan yoki talaffuz qilayotgan nutq qanday nutq"),
        ch("Unli tovushlar so‘zda nima hosil qiladi?",
           ["bo‘g‘in", "gap", "matn", "tinish belgisi"],
           ["Bo‘g‘in."],
           35, "Unli tovushlar so‘zlarda nima hosil qiladi"),
        ch("Tilimizda nechta unli tovush bor?",
           ["6 ta", "24 ta", "29 ta", "30 ta"],
           ["Oltita."],
           35, "Tilimizda nechta unli tovush bor"),
    ],
)

# 12 ─ 9- va 11-mavzu: A, O, O‘, E
lesson(
    "A va O, O‘ va E unlilari",
    cards=[
        rule("A va O ni adashtirmang",
             "Og‘zaki nutqda **a** va **o** ba’zan adashtiriladi. Xatdagi xatolar: *Kottaqo‘rgon* → **Kattaqo‘rgon**, "
             "*shomol* → **shamol**, *hovosi musoffo* → **havosi musaffo**, *toklif* → **taklif**.",
             30, "Bu qishloqni Kottaqo‘rgon deb atashadi"),
        rule("O‘ va E",
             "**O‘** va **E** — unlilar: *O‘ktam, Erkin, o‘rdak, echki*. Ular bilan boshlangan so‘zlar ko‘p.",
             33, "Erkin esa jonzotlarni boqishga qiziqadi"),
        card("Tez aytish",
             "*Ayiqpolvon asalxo‘r, axir azal asal zo‘r.* — **a** unlisi ko‘p takrorlanadi.",
             29, "Ayiqpolvon asalxo‘r, Axir azal asal zo‘r"),
    ],
    examples=[
        ex("Xatoni tuzatish",
           "«Qishloqdan kotta soy oqib o‘tadi» — xato so‘zni tuzating.",
           ["kotta — o emas, a.", "katta."],
           "katta", 30, "Qishloqdan kotta soy oqib o‘tadi"),
    ],
    qs=[
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["shamol", "shomol", "shamal", "shomal"],
           ["shamol."],
           30, "Tongda mayin shomol esib turadi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["Kattaqo‘rgon", "Kottaqo‘rgon", "Kattaqorgon", "Kottaqorg‘on"],
           ["katta — a."],
           30, "Bu qishloqni Kottaqo‘rgon deb atashadi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["musaffo", "musoffo", "masaffo", "musaffa"],
           ["musaffo."],
           30, "Bu yerning hovosi musoffo"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["taklif", "toklif", "takluf", "tokluf"],
           ["taklif."],
           30, "Seni ham shu qishloqqa toklif qilaman"),
        ch("«O‘ktam» ismi qaysi unli bilan boshlanadi?",
           ["o‘", "o", "u", "e"],
           ["O‘."],
           33, "ktam va Erkin inoq do‘st"),
        ch("«Erkin» ismi qaysi unli bilan boshlanadi?",
           ["e", "a", "i", "o‘"],
           ["E."],
           33, "Erkin esa jonzotlarni boqishga qiziqadi"),
    ],
)

# 13 ─ 14–16-mavzu: X va H, J, Q va G‘
lesson(
    "X va H, J, Q va G‘ harflari",
    cards=[
        rule("X va H",
             "**x** qattiq: *xurmo, xonadon, xaridor, daraxt*. **h** yumshoq: *hasharot, havo, shahar, mahalla, mehmon*. "
             "Yozilishini **yodda saqlang**.",
             41, "X va H tovushlarining talaffuzi va imlosiga ahamiyat bering"),
        rule("J — ikki xil",
             "**J** ikki xil aytiladi, lekin **bir xil yoziladi**: *jasur, jazo, jigar* va *jurnal, jirafa, garaj*.",
             43, "Jj harfi ikki xil talaffuz qilinadi, lekin yozuvda bir xil ifodalanadi"),
        rule("Q va G‘",
             "Q va G‘ ni adashtirmang: *bog‘, tog‘* — **g‘**; *qishloq* — **q**. Masal: *Qaldirg‘och bilan Qarg‘a*.",
             45, "Nuqtalar o‘rniga Q yoki G‘ harflaridan mosini qo‘yib o‘qing"),
    ],
    examples=[
        ex("Harfni qo‘yish",
           "«qishlo…» — oxiriga q mi, g‘ mi?",
           ["qishloq — q bilan.", "qishlog‘i — qo‘shimcha olganda g‘."],
           "qishloq", 45, "Ushbu so‘zlar talaffuzida qanday o‘zgarish bo‘lyapti"),
    ],
    qs=[
        ch("Qaysi so‘z x bilan yoziladi?",
           ["xurmo", "havo", "shahar", "mehmon"],
           ["xurmo."],
           41, "xurmo xushbo‘y xonadon Xitoy xizmat xaridor"),
        ch("Qaysi so‘z h bilan yoziladi?",
           ["hasharot", "xaridor", "xizmat", "xursand"],
           ["hasharot."],
           41, "hasharot hid havo shahar hayot mahalla"),
        ch("J harfi necha xil aytiladi?",
           ["ikki xil", "bir xil", "uch xil", "aytilmaydi"],
           ["Ikki xil."],
           43, "Jj harfi ikki xil talaffuz qilinadi, lekin yozuvda bir xil ifodalanadi"),
        ch("J yozuvda qanday ifodalanadi?",
           ["bir xil", "ikki xil harf bilan", "dj bilan", "ch bilan"],
           ["Bir xil."],
           43, "Jj harfi ikki xil talaffuz qilinadi, lekin yozuvda bir xil ifodalanadi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["tog‘", "toq (tog‘ ma’nosida)", "tok", "tox"],
           ["tog‘ — g‘."],
           45, "Ushbu so‘zlar talaffuzida qanday o‘zgarish bo‘lyapti"),
        ch("Masalda kim uzoq umr ko‘rishni maqtadi?",
           ["Qarg‘a", "Qaldirg‘och", "Bulbul", "Chumchuq"],
           ["Qarg‘a qishda ham yashaydi."],
           46, "uzoq umr ko‘rish go‘zallikdan afzaldir"),
    ],
)

# 14 ─ 19- va 21-mavzu: aytilishi va yozilishi farqlanuvchi undoshlar; takrorlash
lesson(
    "Aytilishi va yozilishi farqli undoshlar",
    cards=[
        rule("Juft undoshlar",
             "Ba’zi undoshlar juft: **b–p, v–f, g–k, d–t, z–s**. So‘z oxirida boshqacha eshitilishi mumkin: [javop] — "
             "**javob**, [murakkap] — **murakkab**, [balant] — **baland**.",
             54, "Aytilishi va yozilishi farqlanuvchi undoshlar"),
        card("Bitta harf — boshqa ma’no",
             "*Qand — pand*: bitta harf o‘zgarsa, ma’no o‘zgaradi.",
             55, "Bitta harf bilan ma‘nosi o‘zgarayotgan so‘zlarni aniqlang"),
        card("Takrorlash",
             "24 ta undosh tovush bor; **J** ikki tovushni bildiradi; **ch** — bitta harf: *chumoli* — ch-u-m-o-l-i.",
             57, "J harfi nechta tovushni ifodalaydi"),
    ],
    examples=[
        ex("Xatoni tuzatish",
           "[javop] qanday yoziladi?",
           ["Unli qo‘shamiz: javobi.", "b eshitildi."],
           "javob", 56, "xatolarni toping va to‘g‘rilab ko‘chiring"),
    ],
    qs=[
        ch("«Shaharda balan… binolar qurilmoqda» — qaysi harf?",
           ["d (baland)", "t (balant)", "g", "k"],
           ["balandi → baland."],
           54, "Shaharda balan... (d-t) binolar qurilmoqda"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["murakkab", "murakkap", "murakap", "murakab"],
           ["murakkabi → murakkab."],
           56, "xatolarni toping va to‘g‘rilab ko‘chiring"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["munosib", "munosip", "munosup", "munasib"],
           ["munosibi → munosib."],
           56, "xatolarni toping va to‘g‘rilab ko‘chiring"),
        ch("To‘rt harfdan iborat so‘z qaysi?",
           ["dono", "vatan", "maktab", "quyosh"],
           ["d-o-n-o."],
           57, "J harfi nechta tovushni ifodalaydi"),
        ch("«Chumoli» so‘zi nechta harfdan iborat?",
           ["6 ta (ch — bitta harf)", "7 ta", "5 ta", "4 ta"],
           ["ch-u-m-o-l-i."],
           57, "Chumoli so‘zi nechta harfdan iborat"),
        ch("«Halima xola xavotirga tushdi» — x bilan yozilgan so‘zlar qaysilar?",
           ["xola, xavotirga", "Halima, xola", "tushdi, xavotirga", "Halima, tushdi"],
           ["x — qattiq."],
           58, "Halima xola xavotirga tushdi"),
    ],
)

# 15 ─ 26- va 29-mavzu: bo‘g‘in takrorlash; gap tuzilishi
lesson(
    "Bo‘g‘in takrorlash. Gap qanday tuziladi?",
    cards=[
        rule("Bo‘g‘in takrorlash",
             "*fa-rish-ta*, *ko‘-ka-lam-zor* (4 bo‘g‘in). *sing-lim* — ng ajratilmaydi. *ona, o‘tin, uka, asal, uzum* — "
             "ko‘chirishda bitta unli **qoldirilmaydi**.",
             69, "Berilgan so‘zlar orasidan to‘rt bo‘g‘inli so‘zni toping"),
        rule("Gap tuzilishi",
             "Gap bir so‘zdan ham bo‘ladi va kengayadi: *Qish. → Qish keldi. → Qahraton qish keldi.*",
             79, "Gapning tuzilish sxemasi"),
    ],
    examples=[
        ex("Gapni kengaytirish",
           "«Qish keldi» gapiga belgi so‘zi qo‘shing.",
           ["Qanday qish?", "qahraton."],
           "Qahraton qish keldi.", 79, "Qahraton qish keldi"),
    ],
    qs=[
        ch("«farishta» so‘zi bo‘g‘inga to‘g‘ri bo‘lingan qatorni toping.",
           ["fa-rish-ta", "fa-ri-shta", "far-ish-ta", "fa-ris-hta"],
           ["sh ajratilmaydi."],
           69, "so‘zi bo‘g‘inga to‘g‘ri bolingan"),
        ch("To‘rt bo‘g‘inli so‘zni toping.",
           ["ko‘kalamzor", "tomosha", "sayyoh", "oromgoh"],
           ["ko‘-ka-lam-zor."],
           69, "Berilgan so‘zlar orasidan to‘rt bo‘g‘inli so‘zni toping"),
        ch("Noto‘g‘ri bo‘g‘inga ajratilgan so‘zni toping.",
           ["sin-glim", "ka-bu-tar", "daf-ta-rim", "mak-ta-bi-miz"],
           ["ng ajratilmaydi: sing-lim."],
           69, "noto‘g‘ri bo‘g‘inga ajratilgan so‘zni toping"),
        ch("Ko‘chirishda bitta unli qolib ketadigan so‘zlar qatori?",
           ["ona, o‘tin, uka, asal, uzum", "karam, tuxum, asal", "poliz, poyabzal, uzum", "oyna, ketmon, eshik"],
           ["Hammasi unli bilan boshlanadi."],
           69, "Berilgan so‘zlar orasidan to‘rt bo‘g‘inli so‘zni toping"),
        ch("Qaysi gap eng kengaygan?",
           ["Qahraton qish keldi.", "Qish keldi.", "Qish.", "Keldi."],
           ["Uch so‘z."],
           79, "Qahraton qish keldi"),
        ch("«Maktabimizda katta gulzor bor» gapida nechta so‘z bor?",
           ["4 ta", "3 ta", "5 ta", "2 ta"],
           ["Maktabimizda, katta, gulzor, bor."],
           80, "Maktabimizda katta gulzor bor"),
    ],
)

sys.exit(finish())
