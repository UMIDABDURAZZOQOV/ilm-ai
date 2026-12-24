"""Ona tili 8-sinf, 3-bo‘lim: Sintaksis, ohang va tinish belgilari (PDF 32–40).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 3, "Sintaksis. So‘z birikmasi", "grade8/g8-ch03-sintaksis.json", first=6)

# 6 ─ Sintaksis, so‘z birikmasi, tobe va hokim so‘z
lesson(
    "Sintaksis va so‘z birikmasi",
    cards=[
        rule("Sintaksis",
             "So‘zlarning gapdagi bog‘lanishi — **sintaktik aloqa**; uni o‘rganuvchi bo‘lim — **sintaksis**. "
             "Tovushlardan so‘z va qo‘shimchalar, ulardan gap hosil bo‘ladi. Gap bitta so‘zdan ham iborat bo‘lishi "
             "mumkin.",
             33, "sintaktik aloqani o‘rganuvchi bo‘lim sintaksis deyiladi"),
        rule("So‘z birikmasi shartlari",
             "So‘z birikmasi bo‘lishi uchun: 1) kamida **ikkita mustaqil so‘z**; 2) so‘zlar **ma’noda mos**; 3) biri "
             "ikkinchisiga **ergashadi** (tobelanadi); 4) qo‘shimcha va yordamchi so‘zlar ularni bog‘laydi.",
             33, "kamida ikkita mustaqil so‘z bo‘lishi lozim"),
        rule("Tobe va hokim so‘z",
             "Bog‘lanishda **oldin** kelgan so‘z — **tobe**, **keyin** kelgan so‘z — **hokim**. Tobe so‘z hokim "
             "so‘zni izohlaydi, to‘ldiradi: **kitobni** o‘qimoq.",
             34, "oldin kelgan so‘z tobe so‘z, keyin kelgan so‘z hokim"),
        card("Noto‘g‘ri bog‘lanish",
             "«Ukam uchun», «telefon orqali» — so‘z birikmasi emas: ikkinchi so‘z mustaqil emas. «Oyna sinmoq» — "
             "to‘g‘ri, «oyna randalamoq» — ma’no mos emas. «Toshkentga yashayman» — qo‘shimcha xato: **Toshkentda**.",
             32, "mos emas. Shu- ning uchun nutqda ma‘nosi mos bo‘lmagan"),
    ],
    examples=[
        ex("Tobe va hokimni topamiz",
           "«maktabga bormoq» birikmasida tobe va hokim so‘z qaysi?",
           ["Oldingi so‘z — maktabga.", "Keyingi so‘z — bormoq, u asosiy."],
           "tobe: maktabga; hokim: bormoq", 32, "kitob o‘qimoq, maktabga bormoq"),
        ex("Qo‘shimchani tuzatamiz",
           "«ukamni daftari» birikmasini to‘g‘rilang.",
           ["Qarashlik qo‘shimchasi kerak: -ning.", "ukam + ning + daftari."],
           "ukamning daftari", 33, "ukam ni daftari birikmasida"),
    ],
    qs=[
        ch("So‘zlarning gapdagi bog‘lanishini o‘rganuvchi bo‘lim qanday ataladi?",
           ["sintaksis", "morfologiya", "fonetika", "leksikologiya"],
           ["Sintaksis."],
           33, "sintaktik aloqani o‘rganuvchi bo‘lim sintaksis deyiladi"),
        ch("So‘z birikmasi uchun kamida nechta mustaqil so‘z kerak?",
           ["ikkita", "bitta", "uchta", "to‘rtta"],
           ["Kamida ikkita."],
           33, "kamida ikkita mustaqil so‘z bo‘lishi lozim"),
        ch("So‘z birikmasida oldin kelgan so‘z nima deyiladi?",
           ["tobe so‘z", "hokim so‘z", "yordamchi so‘z", "kesim"],
           ["Oldin — tobe."],
           34, "oldin kelgan so‘z tobe so‘z"),
        ch("So‘z birikmasida keyin kelgan so‘z nima deyiladi?",
           ["hokim so‘z", "tobe so‘z", "ega", "undalma"],
           ["Keyin — hokim."],
           34, "keyin kelgan so‘z hokim so‘z deyiladi"),
        ch("Nega «ukam uchun» so‘z birikmasi emas?",
           ["ikkinchi so‘z mustaqil emas", "ma’no mos emas", "qo‘shimcha xato", "uch so‘zdan iborat"],
           ["«uchun» — ko‘makchi, mustaqil so‘z emas."],
           32, "ikkinchi so‘zlari mustaqil so‘z bo‘l"),
        ch("«Oyna» so‘zi qaysi so‘z bilan ma’noda mos keladi?",
           ["sinmoq", "randalamoq", "uzilmoq", "pishmoq"],
           ["Oyna — sinmoq."],
           32, "oyna so‘zining ma‘nosi sinmoq so‘zining ma‘nosiga mos"),
        ch("Qaysi birikmada qo‘shimcha to‘g‘ri qo‘llangan?",
           ["Toshkentda yashayman", "Toshkentga yashayman", "Toshkentni yashayman", "Toshkentning yashayman"],
           ["Toshkentda yashayman."],
           32, "Toshkent da yashayman, ukam ning daftari"),
        ch("Gap nechta so‘zdan iborat bo‘lishi mumkin?",
           ["bitta so‘zdan ham", "faqat ikki so‘zdan", "kamida uch so‘zdan", "faqat besh so‘zdan"],
           ["Gap bitta so‘zdan ham iborat bo‘lishi mumkin."],
           33, "Gap bitta so‘zdan iborat bo‘lishi ham mumkin"),
        ch("Tobe so‘z hokim so‘zga nisbatan qanday vazifa bajaradi?",
           ["izohlaydi, to‘ldiradi", "inkor qiladi", "o‘rnini bosadi", "hech qanday"],
           ["Tobe so‘z hokim so‘z ma’nosini izohlaydi, to‘ldiradi."],
           34, "Tobe so‘z hokim so‘z ma‘nosini izohlaydi"),
        txt("«ukam ni daftari» birikmasini to‘g‘ri yozing (ikki so‘z).",
            "ukamning daftari", ["-ning qo‘shimchasi kerak."],
            33, "ukam ni daftari birikmasida"),
    ],
)

# 7 ─ Teng va tobe bog‘lanish; otli va fe’lli birikma; qo‘shma so‘z
lesson(
    "Teng va tobe bog‘lanish, qo‘shma so‘z",
    cards=[
        rule("Teng va tobe bog‘lanish",
             "Bir mustaqil so‘z boshqasini **izohlasa** — **tobe bog‘lanish**. Ergashmay, izohlamay bog‘lansa — "
             "**teng bog‘lanish**: yoshlar **va** kelajak, otam **bilan** onam. Teng bog‘lanishda tobe va hokim so‘z "
             "yo‘q, ikkalasi **teng huquqli**; u **so‘z qo‘shilmasini** hosil qiladi.",
             35, "Bir mustaqil so‘z boshqa mustaqil so‘zni izohlay"),
        rule("Otli va fe’lli birikma",
             "Hokim so‘z **ot, sifat, son, ravish** bilan ifodalansa — **otli birikma**: shaharning ko‘chalari, o‘qdan "
             "tez. Hokim so‘z **fe’l** bo‘lsa — **fe’lli birikma**: kitobni o‘qidi, zavq bilan o‘qimoq.",
             36, "otli so‘z birikmasi, fe‘lli so‘z birikmasi"),
        rule("Qo‘shma so‘zdan farqi",
             "So‘z birikmasi va so‘z qo‘shilmasi **nutqda** hosil qilinadi. **Qo‘shma so‘z** nutqdan oldin ham mavjud, "
             "shuning uchun **lug‘atlarda** aks etadi.",
             37, "Qo‘shma so‘z nutq jarayonigacha mavjud bo‘ladi"),
        card("Hunar xosiyati",
             "Gushtasp begona shaharda och qoldi, lekin bolalikda ko‘rgan **temirchilik** sirini bilardi: temirchilarga "
             "sherik bo‘lib pul yig‘di. Hukmdor bo‘lgach bolalarni kunning avvalida o‘qitib, ikkinchi qismida **hunar** "
             "o‘rgatishga farmon berdi.",
             35, "ikkinchi qismida hunar o‘rgatishga farmon berdi"),
        card("Amir Temur va me’mor",
             "Me’mor shoshilinch qurilgan bino uzoq turmasligini aytib, **ikki yil** g‘oyib bo‘ldi va yurtlarni ko‘rib "
             "reja tuzdi: «O‘ylanmay qilingan ishning oxiri voy».",
             37, "O‘ylanmay qilingan ishning oxiri voy"),
    ],
    examples=[
        ex("Bog‘lanish turini topamiz",
           "«otam bilan onam» — teng bog‘lanishmi, tobemi?",
           ["Bir so‘z ikkinchisini izohlamaydi.", "Ikkalasi teng huquqli."],
           "teng bog‘lanish (so‘z qo‘shilmasi)", 35, "yoshlar va kelajak, otam bilan onam"),
        ex("Birikma turini topamiz",
           "«zavq bilan o‘qimoq» qaysi birikma?",
           ["Hokim so‘z — o‘qimoq.", "U fe’l."],
           "fe’lli birikma", 36, "zavq bilan o‘qimoq"),
    ],
    qs=[
        ch("«oy hamda quyosh» qaysi bog‘lanishga misol?",
           ["teng bog‘lanish", "tobe bog‘lanish", "qo‘shma so‘z", "fe’lli birikma"],
           ["Teng bog‘lanish — so‘z qo‘shilmasi."],
           35, "otam bilan onam, oy hamda quyosh"),
        ch("Teng bog‘lanishda tobe va hokim so‘z bo‘ladimi?",
           ["yo‘q, ikkala so‘z teng huquqli", "ha, birinchisi hokim", "ha, ikkinchisi hokim", "faqat fe’lda bo‘ladi"],
           ["Tobe va hokim so‘z bo‘lmaydi."],
           35, "Teng bog‘lanishda tobe va hokim so‘z bo‘lmaydi"),
        ch("So‘zlarning teng bog‘lanishi nimani hosil qiladi?",
           ["so‘z qo‘shilmasini", "qo‘shma so‘zni", "fe’lli birikmani", "qo‘shma gapni"],
           ["So‘z qo‘shilmasini."],
           35, "So‘zlarning teng bog‘lanishi so‘z qo‘shilmalarini"),
        ch("«shaharning ko‘chalari» qaysi birikma?",
           ["otli", "fe’lli", "teng bog‘lanish", "qo‘shma so‘z"],
           ["Hokim so‘z — ko‘chalari (ot)."],
           36, "shaharning ko‘chalari, hammasidan katta"),
        ch("«kitobni o‘qidi» qaysi birikma?",
           ["fe’lli", "otli", "so‘z qo‘shilmasi", "qo‘shma so‘z"],
           ["Hokim so‘z fe’l."],
           36, "kitobni o‘qidi, daftarga yozmoq"),
        ch("Qaysi birlik lug‘atlarda aks etadi?",
           ["qo‘shma so‘z", "so‘z birikmasi", "so‘z qo‘shilmasi", "gap"],
           ["Qo‘shma so‘z nutqgacha mavjud, lug‘atda bor."],
           37, "Shu boisdan u lug‘at- larda aks etadi"),
        ch("Gushtasp begona shaharda qanday hunar bilan pul topdi?",
           ["temirchilik", "dehqonchilik", "kulolchilik", "savdo"],
           ["Temirchilarga sherik bo‘ldi."],
           35, "temirchilik siridan ancha xabardor"),
        ch("Gushtasp hukmdor bo‘lgach bolalarga nima haqida farmon berdi?",
           ["kunning ikkinchi qismida hunar o‘rganish", "faqat o‘qish", "faqat ishlash", "savdo qilish"],
           ["Avval o‘qish, keyin hunar."],
           35, "ikkinchi qismida hunar o‘rgatishga farmon berdi"),
        ch("Me’mor Amir Temurdan necha yil g‘oyib bo‘ldi?",
           ["ikki yil", "bir oy", "besh yil", "o‘n yil"],
           ["Oradan ikki yil o‘tgach qaytdi."],
           37, "Oradan ikki yil o‘tgach haligi usta"),
        txt("«Bino devorlarining asos qismi» qanday ataladi? (bir so‘z)",
            "poydevor", ["Poydevor."],
            38, "bino devorlarining asos qismi"),
    ],
)

sys.exit(finish())
