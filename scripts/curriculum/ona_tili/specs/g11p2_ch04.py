"""Ona tili 11-sinf, 2-qism, IV fasl: Madaniy nutqning grammatik va punktuatsion me’yorlari (PDF 59–93)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p2", 4, "Madaniy nutqning grammatik va punktuatsion me’yorlari",
      "grade11/g11p2-ch04-grammatik-punktuatsion.json", first=7)

# 7 ─ Ortiqcha qo‘shimchalar; qo‘shimchalar tanlovi
lesson(
    "Ortiqcha qo‘shimchalar va qo‘shimchalar tanlovi",
    cards=[
        rule("Ortiqcha qo‘shimcha",
             "Ortiqcha qo‘shimcha nutq uchun **yuk**: *o‘nta o‘quvchilar* → **o‘nta o‘quvchi** (son bilan ko‘plik "
             "qo‘shimchasi ortiqcha); *qo‘llanib kelinmoqda* → **qo‘llanib kelmoqda**. Qo‘shimchada ham **tejamkorlik**.",
             60, "o‘nta o‘quvchilar birikmasida ko‘plik qo‘shimchasi ortiqcha"),
        rule("Qo‘shimcha variantlari",
             "Bir qo‘shimchaning turli ko‘rinishlari — **variantlar**: jo‘nalish **-ga, -ka, -g‘a, -qa, -a**; chiqish "
             "**-dan, -din**. Har biri o‘z o‘rniga ega; o‘rinli variantni tanlash — nutq madaniyati. Variantlikni "
             "**omonimlikdan** farqlash kerak.",
             64, "chiqish kelishigi ko‘rinishlari: -dan, -din"),
        rule("Qo‘shimchalar ma’nodoshligi",
             "Ba’zan kelishik shakllari **sinonim** bo‘ladi: *kelganiga xursand — kelganidan xursand*; "
             "*gapingizga tushunmadim — gapingizni tushunmadim*.",
             64, "Nutqiy vaziyatlarda qo‘shimchalar ma‘nodoshligi ham kuzatiladi"),
    ],
    examples=[
        ex("Ortiqchani olib tashlash",
           "«beshta kitoblar» birikmasini tuzating.",
           ["Son miqdorni bildirib turibdi.", "-lar ortiqcha."],
           "beshta kitob", 60, "o‘nta o‘quvchilar birikmasida ko‘plik qo‘shimchasi ortiqcha"),
    ],
    qs=[
        ch("«o‘nta o‘quvchilar» birikmasida qaysi qo‘shimcha ortiqcha?",
           ["ko‘plik qo‘shimchasi -lar", "-ta", "-chi", "hech qaysi"],
           ["-lar ortiqcha."],
           60, "o‘nta o‘quvchilar birikmasida ko‘plik qo‘shimchasi ortiqcha"),
        ch("Qaysi shakl to‘g‘ri?",
           ["qo‘llanib kelmoqda", "qo‘llanib kelinmoqda", "qo‘llanilib kelinmoqda", "qo‘llanib kelinilmoqda"],
           ["kelmoqda."],
           60, "qo‘llanib kelmoqda deyish to‘g‘ri"),
        ch("Qo‘shimchalarning ortiqchaligi nutq madaniyatiga qanday ta’sir qiladi?",
           ["salbiy", "ijobiy", "ta’sir qilmaydi", "nutqni boyitadi"],
           ["Salbiy."],
           60, "Qo‘shimchalarning ortiqchaligi nutq madaniyatiga salbiy ta‘sir qiladi"),
        ch("Qo‘shimcha qo‘llashda nimaga rioya qilish lozim?",
           ["nutqiy tejamkorlikka", "ko‘proq qo‘shishga", "takrorga", "uzunlikka"],
           ["Tejamkorlik."],
           60, "Qo‘shimcha qo‘llashda ham nutqiy tejamkorlikka rioya qilish lozim"),
        ch("-dan va -din nima?",
           ["chiqish kelishigining variantlari", "omonim qo‘shimchalar", "ko‘plik qo‘shimchalari", "yuklamalar"],
           ["Variantlar."],
           64, "chiqish kelishigi ko‘rinishlari: -dan, -din"),
        ch("Qaysi qator jo‘nalish kelishigi variantlari?",
           ["-ga, -ka, -qa", "-dan, -din", "-ni, -ning", "-da, -ta"],
           ["Jo‘nalish."],
           64, "chiqish kelishigi ko‘rinishlari: -dan, -din"),
        ch("«gapingizga tushunmadim» ga ma’nodosh shakl qaysi?",
           ["gapingizni tushunmadim", "gapingizda tushunmadim", "gapingizdan tushunmadim", "gapingiz tushunmadim"],
           ["Kelishiklar sinonimligi."],
           64, "gapingizga tushunmadim"),
    ],
)

# 8 ─ Shakl va mazmun mosligi; tinish belgilari; ish qog‘ozlari
lesson(
    "Shakl va mazmun mosligi; tinish belgilari",
    cards=[
        rule("Ixchamlik",
             "Fikrni **ixcham** ifodalash — madaniy nutq belgisi. Uzun, ko‘p jumlali ifoda ko‘pincha ijobiy qabul "
             "qilinmaydi. Uzilgan jumlani **mantiqan va usluban to‘g‘ri** davom ettirish — so‘zlovchi mahorati.",
             67, "Shuning uchun gaplarni ixchamlashtirish"),
        card("Shakl mosligi",
             "Maqoldagi juftlik buzilmasin: *Aqli ko‘pni dov olmas, do‘sti ko‘pni **yov** olmas* (*dushman* emas — "
             "ohang va qofiya saqlanadi).",
             68, "Aqli ko‘pni dov olmas, Do‘sti ko‘pni yov olmas"),
        rule("Tinish belgilari",
             "Tinish belgilari **gap mazmunidan kelib chiqib** qo‘yiladi; ular gap mazmuni va qurilishiga ta’sir qiladi va "
             "**mazmun aniqligining sharti**dir.",
             71, "Tinish belgilari gap mazmuni aniqligining shartidir"),
        card("Ish qog‘ozlari",
             "Har bir ish hujjatining **o‘z qolipi** bor — unga qat’iy rioya qilinadi; namunalar muayyan **mantiqqa** "
             "asoslanadi.",
             81, "Ularga qat‘iy rioya qilish zarur"),
    ],
    examples=[
        ex("Maqolni tiklash",
           "«Aqli ko‘pni dov olmas, do‘sti ko‘pni dushman olmas» — qaysi so‘z almashtirilgan?",
           ["Juftlikda dov — yov qofiyadosh.", "dushman o‘rnida yov bo‘lishi kerak."],
           "dushman → yov", 68, "Aqli ko‘pni dov olmas, Do‘sti ko‘pni yov olmas"),
    ],
    qs=[
        ch("Madaniy nutq belgisi qaysi?",
           ["fikrni ixcham ifodalash", "fikrni cho‘zish", "ko‘p takror", "uzun jumlalar"],
           ["Ixchamlik."],
           67, "Fikrni ixcham ifodalash"),
        ch("Uzilgan jumlani qanday davom ettirish so‘zlovchi mahoratidir?",
           ["mantiqan va usluban to‘g‘ri", "tasodifiy", "boshqa mavzuda", "faqat savol bilan"],
           ["Mantiqan va usluban."],
           67, "mantiqan va usluban to‘g‘ri"),
        ch("Gaplarni ixchamlashtirish nima hisoblanadi?",
           ["madaniy nutq mezoni", "xato", "sheva", "ortiqchalik"],
           ["Mezon."],
           67, "Shuning uchun gaplarni ixchamlashtirish"),
        ch("Maqolning to‘g‘ri shakli qaysi?",
           ["Aqli ko‘pni dov olmas, do‘sti ko‘pni yov olmas", "Aqli ko‘pni dov olmas, do‘sti ko‘pni dushman olmas",
            "Aqli ko‘pni yov olmas, do‘sti ko‘pni dov olmas", "Do‘sti ko‘pni dov olmas"],
           ["dov — yov."],
           68, "Aqli ko‘pni dov olmas, Do‘sti ko‘pni yov olmas"),
        ch("Tinish belgilari nimadan kelib chiqib qo‘llanadi?",
           ["gap mazmunidan", "gap uzunligidan", "so‘z sonidan", "harf sonidan"],
           ["Mazmundan."],
           71, "Tinish belgilari yozma nutqda gap mazmunidan kelib chiqqan holda"),
        ch("Tinish belgilari nimaning sharti?",
           ["gap mazmuni aniqligining", "gap uzunligining", "chiroyli yozuvning", "tez o‘qishning"],
           ["Aniqlik."],
           71, "Tinish belgilari gap mazmuni aniqligining shartidir"),
        ch("Ish hujjatini yozishda nimaga rioya qilinadi?",
           ["hujjatning o‘z qolipiga", "erkin uslubga", "she’riy shaklga", "hech narsaga"],
           ["Qolip."],
           81, "Ularga qat‘iy rioya qilish zarur"),
    ],
)

sys.exit(finish())
