"""Ona tili 8-sinf, 4-bo‘lim: Gap (PDF 40–49).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 4, "Gap", "grade8/g8-ch04-gap.json", first=8)

# 8 ─ Gapning ifoda maqsadiga ko‘ra turlari
lesson(
    "Gapning ifoda maqsadiga ko‘ra turlari",
    cards=[
        rule("Gap",
             "So‘z yoki so‘zlar vositasida anglashilgan **fikr** — **gap**.",
             40, "So‘z yoki so‘zlar vositasida anglashilgan fikr gap deyiladi"),
        rule("To‘rt maqsad, to‘rt tur",
             "Gaplar quyidagi maqsadlardan biri uchun ishlatiladi: 1) **xabar** berish — **darak** gap; 2) **so‘rash**, "
             "aniqlash — **so‘roq** gap; 3) **buyurish**, undash — **buyruq** gap; 4) **istak**, xohish bildirish — "
             "**istak** gap.",
             41, "darak gap, so‘roq gap, buyruq gap, istak gap"),
        card("Ko‘rning javobi",
             "Ko‘r Sayyorga «Xudodan tila, ko‘zing evaziga biror nima bersin» deyishdi. U: «So‘radim — berdi... "
             "Senga o‘xshagan ahmoqlarning **basharasini ko‘rmaslikni**!» — dedi. Matnda darak, so‘roq va buyruq gaplar "
             "bor.",
             41, "Senga o‘xshagan ahmoqlarning basharasini"),
        card("Imom G‘azzoliy",
             "«Ilmda yuksak darajaga qanday yetishding?» — «**Bilmagan narsamni so‘rab o‘rganishdan uyalmadim**». "
             "Sa’diy: «Bilmaganingni so‘ra, so‘rash nomusi, bilki, bilimdonlik va hurmatga yo‘l».",
             43, "Bilmagan narsamni so‘rab o‘rganishdan uyalma"),
    ],
    examples=[
        ex("Gap turini aniqlaymiz",
           "«Nima berdi?» qaysi gap?",
           ["Savol so‘ralmoqda.", "Oxirida so‘roq belgisi."],
           "so‘roq gap", 41, "2) so‘rash, aniqlash; 3) buyurish"),
        ex("Buyruq gapni topamiz",
           "«Hoy, Sayyor, Xudodan tila» — gapning turi?",
           ["So‘zlovchi undamoqda.", "Kesim buyruq shaklida: tila."],
           "buyruq gap", 41, "Hoy, Sayyor, Xudodan tila"),
    ],
    qs=[
        ch("Gapning ifoda maqsadiga ko‘ra nechta turi bor?",
           ["4", "2", "3", "5"],
           ["Darak, so‘roq, buyruq, istak."],
           41, "darak gap, so‘roq gap, buyruq gap, istak gap"),
        ch("Xabar berish uchun ishlatiladigan gap qaysi?",
           ["darak gap", "so‘roq gap", "buyruq gap", "istak gap"],
           ["Darak gap."],
           41, "1) xabar berish; 2) so‘rash, aniqlash"),
        ch("Istak, xohish bildiruvchi gap qanday ataladi?",
           ["istak gap", "darak gap", "buyruq gap", "so‘roq gap"],
           ["Istak gap."],
           41, "4) istak, xohish bildirish"),
        ch("«So‘radim — berdi» qaysi gap?",
           ["darak gap", "so‘roq gap", "buyruq gap", "istak gap"],
           ["Xabar beradi."],
           41, "So‘radim – berdi"),
        ch("So‘z yoki so‘zlar vositasida anglashilgan fikr nima deyiladi?",
           ["gap", "so‘z birikmasi", "ibora", "matn"],
           ["Gap."],
           40, "So‘z yoki so‘zlar vositasida anglashilgan fikr gap deyiladi"),
        ch("Imom G‘azzoliy ilmda yuksalish sirini nimada ko‘rdi?",
           ["bilmaganini so‘rab o‘rganishdan uyalmaslikda", "ko‘p uxlashda", "kam gapirishda", "boylikda"],
           ["So‘rab o‘rganishdan uyalmadi."],
           43, "Bilmagan narsamni so‘rab o‘rganishdan uyalma"),
        ch("«Sayyor» so‘zining ma’nosi qaysi?",
           ["sayr qiluvchi, sayohatchi", "ko‘r", "donishmand", "savdogar"],
           ["Sayyor — sayr qiluvchi."],
           42, "sayr qiluvchi, sayohatchi"),
        ch("«Evaz» so‘zining ma’nosi qaysi?",
           ["o‘rniga to‘lanadigan haq, badal", "xunuk qiyofa", "mo‘jiza", "sayohat"],
           ["Evaz — badal."],
           42, "badaliga to‘lanadigan yoki olinadigan haq"),
        ch("Matndagi «karomat» so‘zining ma’nosi qaysi?",
           ["mo‘jizasimon holat", "tegajoqlik", "badal", "qiyofa"],
           ["Karomat — mo‘jizasimon holat."],
           42, "mo‘jizasimon holat"),
        txt("Buyurish, undash maqsadida aytilgan gap qanday ataladi? (bir so‘z: ... gap)",
            "buyruq", ["Buyruq gap."],
            41, "3) buyurish, undash"),
    ],
)

# 9 ─ Sodda va qo‘shma gap
lesson(
    "Gapning tuzilishiga ko‘ra turlari: sodda va qo‘shma gap",
    cards=[
        rule("Sodda va qo‘shma gap",
             "**Bir xabarni** ifodalovchi gap — **sodda gap**. **Birdan ortiq** xabarni yaxlit ifodalaydigan gap — "
             "**qo‘shma gap**. Sodda gapda shakllangan kesim **bitta**, qo‘shma gapda **birdan ortiq**.",
             45, "Bir xabarni ifodalovchi gap sodda gap hisoblanadi"),
        card("Shakllangan kesim",
             "Shakllangan kesim **zamon, shaxs-son, mayl, tasdiq-inkor** belgisiga ega bo‘ladi. Shunday kesimlar "
             "sonini sanab, gap sodda yoki qo‘shma ekanini bilamiz.",
             45, "zamon, shaxs-son, mayl, tasdiq-inkor belgisiga ega"),
        card("Bir sahifa sharhi",
             "Ota yoshligida noyob kitobning bir **sahifasini yirtib olgan** edi. Donishmand buni tush orqali aytgach, "
             "u tavba qildi, sahifa sharhiga ulkan kitob yozib, «Bir sahifa sharhi» deb nom qo‘ydi va kutubxonaga "
             "homiy bo‘ldi.",
             45, "Yirtilgan sa- hifa sharhiga bag‘ishlab"),
        card("Tilshunos va qayiqchi",
             "Tilshunos qayiqchiga: «Nahv o‘qimagan bo‘lsang, yarim umring behuda». Bo‘ronda qayiqchi: «Suzishni "
             "bilasanmi? Bu yerda **nahv emas, mahv** ilmi lozim». Nahv — grammatika.",
             46, "bu yerda hozir nahv (grammatika) emas, mahv ilmi lozim"),
        card("Hilm",
             "Buzurgmehr: hilm — **axloq dasturxonining tuzi**. Teskari o‘qilsa, arabcha **milh** — tuz. Hilm — "
             "muloyimlik, halimlik.",
             47, "Hilm – axloq dasturxonining tuzi"),
    ],
    examples=[
        ex("Kesimlarni sanaymiz",
           "«Savol — kumush, javob — oltin.» Sodda gapmi, qo‘shma gapmi?",
           ["Ikki xabar: savol — kumush; javob — oltin.", "Ikki kesim."],
           "qo‘shma gap", 45, "Savol – kumush, javob – oltin"),
        ex("Sodda gapni ko‘ramiz",
           "«Kitob — aql qayrog‘i.» Gapning tuzilishi?",
           ["Bitta xabar.", "Bitta kesim: qayrog‘i."],
           "sodda gap", 46, "Kitob – aql qayrog‘i"),
    ],
    qs=[
        ch("Sodda gapda shakllangan kesim nechta bo‘ladi?",
           ["bitta", "ikkita", "uchta", "kesim bo‘lmaydi"],
           ["Bitta."],
           45, "Sodda gapda shakllangan"),
        ch("Birdan ortiq xabarni yaxlit ifodalaydigan gap qaysi?",
           ["qo‘shma gap", "sodda gap", "so‘roq gap", "atov gap"],
           ["Qo‘shma gap."],
           45, "Birdan ortiq xabarni yaxlitlashtirib ifodalaydigan gap"),
        ch("Shakllangan kesim qaysi belgilarga ega bo‘ladi?",
           ["zamon, shaxs-son, mayl, tasdiq-inkor", "faqat zamon", "faqat son", "kelishik"],
           ["Zamon, shaxs-son, mayl, tasdiq-inkor."],
           45, "zamon, shaxs-son, mayl, tasdiq-inkor belgisiga ega"),
        ch("«Ko‘p bilgan oz so‘zlar, oz bo‘lsa ham, soz so‘zlar» qanday gap?",
           ["qo‘shma gap", "sodda gap", "atov gap", "so‘z-gap"],
           ["Ikki kesim: so‘zlar ... so‘zlar."],
           45, "Ko‘p bilgan oz so‘zlar"),
        ch("«Bir sahifa sharhi»da ota yoshligida nima qilgan edi?",
           ["kitobning bir sahifasini yirtib olgan", "kitobni yondirgan", "kitobni sotgan", "kitob yozgan"],
           ["Sahifani yirtib olgan."],
           44, "kitobning shu varag‘ini yirtib oldim"),
        ch("Ota oxirida qanday kitob yozdi?",
           ["«Bir sahifa sharhi»", "«Guliston»", "«Masnaviy»", "«Mahbub ul-qulub»"],
           ["«Bir sahifa sharhi» deb nom qo‘ydi."],
           45, "Bir sahifa sharhi» deb nom qo‘ydi"),
        ch("«Nahv» so‘zining ma’nosi qaysi?",
           ["grammatika", "suzish", "dengiz", "qayiq"],
           ["Nahv — grammatika."],
           46, "nahv (grammatika) emas"),
        ch("Bo‘ronda qayiqchi tilshunosga qaysi ilm lozimligini aytdi?",
           ["mahv (suzish) ilmi", "nahv ilmi", "hisob ilmi", "yulduz ilmi"],
           ["Suzishni bilish — mahv ilmi."],
           46, "mahv ilmi lozim"),
        ch("Buzurgmehr hilmni nimaga o‘xshatdi?",
           ["axloq dasturxonining tuziga", "qimmatbaho libosga", "langarga", "tarozi toshiga"],
           ["Axloq dasturxonining tuzi."],
           47, "Hilm – axloq dasturxonining tuzi"),
        txt("«Hilm» so‘zi teskari o‘qilsa, arabcha qaysi so‘z hosil bo‘ladi? (bir so‘z)",
            "milh", ["Milh — tuz."],
            47, "arabchada milh, ya‘ni «tuz» so‘zi"),
    ],
)

sys.exit(finish())
