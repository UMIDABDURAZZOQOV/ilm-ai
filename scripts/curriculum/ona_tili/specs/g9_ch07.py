"""Ona tili 9-sinf, 7-bo‘lim: Matn (PDF 90–98).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 7, "Matn", "grade9/g9-ch07-matn.json", first=13)

# 13 ─ Matn va uning turlari
lesson(
    "Matn va uning turlari",
    cards=[
        rule("Matn",
             "O‘zaro va tarkiban bog‘langan **gaplar ketma-ketligidan** iborat yozma yoki og‘zaki yaxlit birlik — "
             "**matn**. Maqsadiga ko‘ra uch turi bor: **hikoya**, **tasviriy**, **muhokama** matni.",
             90, "O‘zaro va tarkiban bog‘langan gaplar ketma-ketligidan iborat"),
        rule("Hikoya matni",
             "Voqea-hodisa, narsa yoki shaxs haqida **hikoya qilish** maqsadidagi matn. Ko‘proq **so‘zlashuv va badiiy** "
             "asarlarda qo‘llanadi.",
             91, "haqida hikoya qilish maqsadida tuzilgan matn hikoya matni sanaladi"),
        rule("Tasviriy matn",
             "Voqea, narsa yoki shaxsni **tasvirlash, tavsiflash, ta’riflash** maqsadidagi matn: qiyofa, manzara, "
             "holat chiziladi.",
             92, "tasvirlash, tavsiflash, ta‘riflash maqsadida tuzilgan matn"),
        rule("Muhokama matni",
             "Voqea, narsa yoki shaxs haqida **muhokama yuritish, mulohaza bildirish** maqsadidagi matn. Ko‘proq "
             "**ilmiy asarlarda**, shuningdek badiiy va so‘zlashuv nutqida qo‘llanadi.",
             95, "muhokama yuritish, mulohaza bildirish maqsadida tuzilgan matn"),
        rule("Matn va gap",
             "Matndagi gaplar **sodda ham, qo‘shma ham** bo‘ladi. Ular mazmunan va mantiqan bog‘lanadi; bu bog‘lanishni "
             "muayyan **so‘z va grammatik shakllar** ko‘rsatib turadi.",
             97, "Matn tarkibidagi gaplar tuzilishiga ko‘ra sodda ham, qo‘shma ham"),
    ],
    examples=[
        ex("Matn turini aniqlaymiz",
           "«Temurbek qaddi-qomati raso, baland bo‘yli, keng peshonali, qoshlari quyuq... yigit edi.»",
           ["Matnda shaxsning tashqi qiyofasi chizilgan.", "Maqsad — ta’riflash."],
           "tasviriy matn", 92, "Temurbek qaddi-qomati raso, baland bo‘yli"),
        ex("Mulohaza",
           "«Dunyoda shunday hunarlar borki, xatosini hech kim tuzata olmaydi. Bular — shifokor va huquqshunos.»",
           ["Muallif hunarlar haqida fikr yuritib, xulosa chiqaradi.", "Maqsad — mulohaza bildirish."],
           "muhokama matni", 96, "Dunyoda shunday hunarlar borki, xatosini hech kim tuzata olmaydi"),
    ],
    qs=[
        ch("Matn nima?",
           ["o‘zaro bog‘langan gaplar ketma-ketligidan iborat yaxlit birlik", "bitta sodda gap", "so‘z birikmasi",
            "so‘zlar ro‘yxati"],
           ["Bog‘langan gaplar ketma-ketligi."],
           90, "O‘zaro va tarkiban bog‘langan gaplar ketma-ketligidan iborat"),
        ch("Maqsadiga ko‘ra matnning qaysi turlari farqlanadi?",
           ["hikoya, tasviriy, muhokama", "sodda, qo‘shma", "rasmiy, ilmiy", "darak, so‘roq, buyruq"],
           ["Uch turi."],
           90, "1) hikoya matni; 2) tasviriy matn; 3) muhokama matni"),
        ch("Voqea haqida hikoya qilish maqsadida tuzilgan matn qaysi?",
           ["hikoya matni", "tasviriy matn", "muhokama matni", "ish qog‘ozi"],
           ["Hikoya matni."],
           91, "haqida hikoya qilish maqsadida tuzilgan matn hikoya matni sanaladi"),
        ch("Hikoya matni ko‘proq qayerda qo‘llanadi?",
           ["so‘zlashuv va badiiy asarlarda", "faqat ilmiy asarlarda", "faqat hujjatlarda", "lug‘atlarda"],
           ["So‘zlashuv va badiiy asarlarda."],
           91, "Hikoya matni ko‘proq so‘zlashuv va badiiy asarlarda"),
        ch("Shaxsni tasvirlash, ta’riflash maqsadida tuzilgan matn qaysi?",
           ["tasviriy matn", "hikoya matni", "muhokama matni", "e’lon"],
           ["Tasviriy matn."],
           92, "tasvirlash, tavsiflash, ta‘riflash maqsadida tuzilgan matn"),
        ch("«Temurbek qaddi-qomati raso, baland bo‘yli, keng peshonali...» qanday matn?",
           ["tasviriy", "hikoya", "muhokama", "rasmiy"],
           ["Qiyofa tasviri."],
           92, "Temurbek qaddi-qomati raso, baland bo‘yli"),
        ch("Mulohaza bildirish maqsadida tuzilgan matn qaysi?",
           ["muhokama matni", "tasviriy matn", "hikoya matni", "she’r"],
           ["Muhokama matni."],
           95, "muhokama yuritish, mulohaza bildirish maqsadida tuzilgan matn"),
        ch("Muhokama matni ko‘proq qayerda qo‘llanadi?",
           ["ilmiy asarlarda", "ertaklarda", "faqat she’rda", "e’lonlarda"],
           ["Ilmiy asarlarda."],
           95, "Muhokama matni ko‘proq ilmiy asarlarda"),
        ch("«Mirshikor» so‘zi qaysi qismlardan yasalgan?",
           ["mir + shikor (ov)", "mirish + kor", "mir + ishkor", "mirsh + ikor"],
           ["To‘g‘ri shakl — mirshikor: ovchilar boshlig‘i."],
           95, "«mir» va «shikor» so‘zlaridan yasalgandir"),
        ch("Matndagi gaplar tuzilishiga ko‘ra qanday bo‘ladi?",
           ["sodda ham, qo‘shma ham", "faqat sodda", "faqat qo‘shma", "faqat so‘roq"],
           ["Ikkalasi ham bo‘laveradi."],
           97, "Matn tarkibidagi gaplar tuzilishiga ko‘ra sodda ham, qo‘shma ham"),
    ],
)

sys.exit(finish())
