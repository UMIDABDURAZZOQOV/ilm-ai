"""Ona tili 9-sinf, 5-bo‘lim: Bog‘lovchisiz qo‘shma gaplar (PDF 67–77).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 5, "Bog‘lovchisiz qo‘shma gaplar", "grade9/g9-ch05-boglovchisiz.json", first=10)

# 10 ─ Bog‘lovchisiz qo‘shma gaplar va tinish belgilari
lesson(
    "Bog‘lovchisiz qo‘shma gaplar va tinish belgilari",
    cards=[
        rule("Bog‘lovchisiz qo‘shma gap",
             "Qismlari mazmunan bog‘liq bo‘lib, **bog‘lovchi vositalarsiz, faqat ohang** yordamida bog‘langan qo‘shma "
             "gap — **bog‘lovchisiz qo‘shma gap**.",
             67, "maxsus bog‘lovchi vositalarsiz, faqat ohang yordamida"),
        rule("Tinish belgilari",
             "1. Qismlar **bir paytda yoki ketma-ket** voqeani bildirsa — **vergul**.\n"
             "2. **O‘xshatish, zidlash, shart** munosabatida — **tire**: «Hamal keldi — amal keldi».\n"
             "3. **Izohlash** munosabatida — ko‘pincha **ikki nuqta**: «Bizning qarorimiz shu: hasharda faol "
             "ishtirok etamiz».",
             67, "bir paytda yoki ketma-ket sodir bo‘ladigan voqea-hodisalarni ifodalasa"),
        rule("Ma’nodoshlik",
             "**Zidlik, sabab, shart, payt** munosabatlari bog‘lovchisiz, bog‘langan va ergashgan qo‘shma gap bilan "
             "ham ifodalanadi — ular **ma’nodosh**: «Qor yog‘di, don yog‘di» → «Qor yog‘di-yu, don yog‘di».",
             71, "Zidlik, sabab, shart, payt munosabatlari bog‘lovchisiz, bog‘langan va ergashgan"),
    ],
    examples=[
        ex("Bir fikr — uch xil",
           "«Suv keldi, cho‘llarda hayot boshlandi» fikrini ergashgan qo‘shma gap qiling.",
           ["Sabab-natija munosabatini ko‘makchili qurilma bilan beramiz.",
            "«Suv keldi, shuning uchun cho‘llarda hayot boshlandi»."],
           "ergashgan qo‘shma gap", 67, "Suv keldi, shuning uchun cho‘llarda hayot boshlandi"),
        ex("Shart munosabati",
           "«Bir kishi ariq ochadi, ming kishi suv ichadi» gapini shart mayli bilan bering.",
           ["Birinchi qism kesimini shart mayliga qo‘yamiz: «ochsa».", "«Bir kishi ariq ochsa, ming kishi suv ichadi»."],
           "Bir kishi ariq ochsa, ming kishi suv ichadi", 70, "Bir kishi ariq ochsa, ming kishi suv ichadi"),
        ex("Ikki nuqta",
           "«Bizning qarorimiz shu: hasharda barchamiz faol ishtirok etamiz.» Nega ikki nuqta?",
           ["Ikkinchi qism birinchi qismdagi «shu»ni izohlaydi.", "Izohlash munosabati — ikki nuqta."],
           "izohlash munosabati", 67, "Bizning qarorimiz shu: hasharda barchamiz faol ishtirok etamiz"),
    ],
    qs=[
        ch("Bog‘lovchisiz qo‘shma gap qismlari nima bilan bog‘lanadi?",
           ["ohang bilan", "teng bog‘lovchilar bilan", "-ki yuklamasi bilan", "nisbiy so‘zlar bilan"],
           ["Faqat ohang bilan."],
           67, "maxsus bog‘lovchi vositalarsiz, faqat ohang yordamida"),
        ch("Qismlar bir paytda yoki ketma-ket bo‘ladigan voqeani bildirsa, orasiga qaysi belgi qo‘yiladi?",
           ["vergul", "tire", "ikki nuqta", "nuqtali vergul"],
           ["Vergul."],
           67, "bir paytda yoki ketma-ket sodir bo‘ladigan voqea-hodisalarni ifodalasa"),
        ch("Qismlar o‘rtasida o‘xshatish, zidlash, shart munosabati bo‘lsa, qaysi belgi qo‘yiladi?",
           ["tire", "vergul", "ikki nuqta", "nuqta"],
           ["Tire."],
           67, "o‘xshatish, zidlash, shart kabi munosabatlar ifodalanganda, ular orasiga tire"),
        ch("Qismlar o‘rtasida izohlash munosabati bo‘lsa, ko‘pincha qaysi belgi qo‘yiladi?",
           ["ikki nuqta", "tire", "vergul", "so‘roq"],
           ["Ikki nuqta."],
           67, "izohlash munosabati ifodalanganda, ular orasiga ko‘pincha ikki nuqta"),
        ch("«Yigitlar daraxtlarning ostini yumshatdilar, qizlar maktab hovlisini supurdilar.» Nega vergul?",
           ["ikki ish bir paytda bo‘lmoqda", "zidlik bor", "izohlash bor", "shart bor"],
           ["Bir paytdagi voqealar."],
           67, "Yigitlar daraxtlarning ostini yumshatdilar"),
        ch("«Sidiqjon to‘xtadi: orqasidan kimdir kelayotgan edi.» Nega ikki nuqta?",
           ["ikkinchi qism birinchisini izohlaydi", "qismlar zid", "ikki ish bir paytda", "shart bor"],
           ["Nega to‘xtadi? — izoh."],
           68, "Sidiqjon to‘xtadi: orqasidan kimdir kelayotgan edi"),
        ch("«Qor yog‘di, don yog‘di» bog‘langan qo‘shma gapga aylantirilsa, qaysi biri to‘g‘ri?",
           ["Qor yog‘di-yu, don yog‘di.", "Qor yog‘di: don yog‘di.", "Qor yog‘sa.", "Qor va don."],
           ["-yu yuklamasi bilan."],
           71, "Qor yog‘di-yu, don yog‘di"),
        ch("Bog‘lovchisiz qo‘shma gap qaysi qo‘shma gaplar bilan ma’nodosh bo‘la oladi?",
           ["bog‘langan va ergashgan", "faqat ko‘chirma gapli", "hech qaysi", "faqat sodda gap"],
           ["Bog‘langan va ergashgan qo‘shma gaplar bilan."],
           71, "Zidlik, sabab, shart, payt munosabatlari bog‘lovchisiz, bog‘langan va ergashgan"),
        ch("«Bir kishi ariq ochadi, ming kishi suv ichadi» gapining ergashgan ko‘rinishi qaysi?",
           ["Bir kishi ariq ochsa, ming kishi suv ichadi.", "Bir kishi ariq ochadi va ming kishi suv ichadi.",
            "Bir kishi ariq ochadi-yu, suv ichadi.", "Bir kishi ariq ochadi."],
           ["Shart mayli bilan."],
           70, "Bir kishi ariq ochsa, ming kishi suv ichadi"),
        ch("«Muruvvat» so‘zining ma’nosi qaysi?",
           ["odamgarchilik yuzasidan qilingan yaxshilik", "chidam, sabr", "mardona jasorat", "namuna, o‘rnak"],
           ["Muruvvat — saxovat, himmat."],
           77, "Odamgarchilik yuzasidan qilingan yaxshilik"),
    ],
)

sys.exit(finish())
