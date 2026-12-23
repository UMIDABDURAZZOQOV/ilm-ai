"""Ona tili 7-sinf, 1-mavzu: Ijtimoiy tarmoqlar (PDF 5–13)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 1, "Ijtimoiy tarmoqlar", "grade7/g7-ch01-tarmoqlar.json", first=1)

D = "ona-tili-7/"
belgilar = pic(D + "p005-ijtimoiy-tarmoqlar.webp", 5, "2")
diagramma = pic(D + "p006-diagramma.webp", 6, "68,99,550,340", raw=True)
yozishma = pic(D + "p006-yozishma.webp", 6, "230,405,392,650", raw=True)
mutolaa = pic(D + "p007-internetda.webp", 7, "1")
bahs = pic(D + "p008-dahanaki-jang.webp", 8, "1")
izohlar = pic(D + "p009-soz-izohlari.webp", 9, "40,95,521,312", raw=True)
sarlavhalar = pic(D + "p009-sarlavhalar.webp", 9, "43,371,516,550", raw=True)
imlo = pic(D + "p010-imlo.webp", 10, "133,507,487,755", raw=True)
intellekt = pic(D + "p011-suniy-intellekt.webp", 11, "40,140,522,575", raw=True)
jadval = pic(D + "p012-tarmoqlar-orni.webp", 12, "70,117,549,555", raw=True)

lesson(
    "Olinma so‘zlar va ularning imlosi",
    figures=[belgilar, imlo, diagramma, yozishma, mutolaa, bahs, izohlar, sarlavhalar, intellekt, jadval],
    cards=[
        rule("O‘zbek tili «uch daryodan suv ichgan»",
             "Tilimizga boshqa tillardan so‘zlar kirgan (**olinma so‘zlar**). Diniy, ilmiy, ijtimoiy atamalar "
             "**arab tilidan**; jomadon, xokandoz, dastshu, dazmol, qog‘oz kabi hunarmandlikka oid so‘zlar va "
             "yuksak she’riy so‘zlar **fors tilidan** kirgan (Erkin Vohidov, «So‘z latofati»).",
             13, "O‘zbek tili uch daryodan suv ichgan"),
        rule("Olinma so‘zlar imlosi",
             "To‘g‘ri yozilishi: **video** (vidiyo emas), **kompyuter**, **intellekt**, **avtomobil**, **suxandon**, "
             "**haydovchi**, **ta’mirlovchi**, **hisobchi**, **muzlatgich**. Olinma so‘z talaffuz qilinganicha emas, "
             "imlo qoidasiga ko‘ra yoziladi.",
             10, "Imlo qoidalari asosida yozilgan so‘zlarni aniqlang", fig="p010-imlo"),
        card("«So‘z uvoli» (Durdona Alimova)",
             "Internetda bir-birini tanimaganlar ham dahanaki jangga kirishadi, haqoratli so‘z ishlatadi. Muallif "
             "fikricha, munozarada ustun kelgan emas, **befoyda tortishuvga kirishmagan odam g‘olib**. Muloqot "
             "imkoniyati — ne’mat, uni suiiste’mol qilmaslik kerak.",
             7, "befoyda tortishuvga kirishmagan odam g‘olibdir", figs=["p007-internetda", "p008-dahanaki-jang"]),
        card("Matndagi so‘zlar",
             "**izn** — biror ishga berilgan rozilik; **reallik** — aniq mavjud voqea-hodisa, haqiqat; **haqorat** — "
             "or-nomusni pastga uradigan so‘z; **mot qilish** — bahsda raqibini yengish; **fakt** — xulosa uchun asos, "
             "dalil.",
             9, "Bahsda raqibini yengish", fig="p009-soz-izohlari"),
        card("Ijtimoiy tarmoqlar: ijobiy va salbiy",
             "Ijobiy: izlash va muloqotda qulaylik, oson axborot topish, biznesda yordam. Salbiy: bog‘lanib qolish "
             "xavfi, yakkalanish, hasad; virtual muloqot jonli muloqot o‘rnini bosmaydi.",
             12, "Virtual muloqot jonli muloqot o‘rnini bosmaydi", figs=["p012-tarmoqlar-orni", "p011-suniy-intellekt"]),
        card("«Qoyil!»",
             "«Qoyil» asli **so‘zlovchi** degani: gap bilgan — qoyil, ish bilgan — **omil** deyilgan. Keyin «qoyil» "
             "ish ustasiga ham ishlatiladigan bo‘ldi, yaxshi bajarilgan ish esa **qoyilmaqom** deyiladi.",
             13, "Gap bilgan qoyil, ish bilgan omil deb atalgan"),
    ],
    examples=[
        ex("Qaysi tildan kirgan?",
           "«dazmol» so‘zi qaysi tildan kirgan?",
           ["dazmol — hunarmandlikka oid so‘z.", "Hunarmandlikka oid so‘zlarning ko‘pi fors tilidan kirgan."],
           "fors tilidan", 13, "hunarmandlikka oid so‘zlarimiz"),
    ],
    qs=[
        ch("Diniy, ilmiy, ijtimoiy atamalarimiz asosan qaysi tildan kirgan?",
           ["arab tilidan", "fors tilidan", "rus tilidan", "ingliz tilidan"],
           ["Diniy, ilmiy, ijtimoiy atamalarimiz arab tilidan kirgan."],
           13, "ilmiy, ijtimoiy atamalarimiz arab tilidan"),
        ch("jomadon, xokandoz, dazmol, qog‘oz so‘zlari qaysi tildan kirgan?",
           ["fors tilidan", "arab tilidan", "yunon tilidan", "rus tilidan"],
           ["Hunarmandlikka oid so‘zlar fors tilidan kirgan."],
           13, "hunarmandlikka oid so‘zlarimiz"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["kompyuter", "kampyuter", "kompyutir"],
           ["To‘g‘ri yozilishi: kompyuter."],
           10, "kampyuter kompyuter intelekt"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["intellekt", "intelekt", "intilekt"],
           ["To‘g‘ri yozilishi: intellekt."],
           10, "intelekt intellekt avtomobil"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["avtomobil", "aftomobil", "avtamobil"],
           ["To‘g‘ri yozilishi: avtomobil."],
           10, "avtomobil aftomobil suhandon"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["suxandon", "suhandon", "suxondon"],
           ["To‘g‘ri yozilishi: suxandon."],
           10, "suhandon suxandon haydovchi"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["muzlatgich", "muzlatkich", "muzlatgish"],
           ["To‘g‘ri yozilishi: muzlatgich."],
           10, "muzlatkich muzlatgich"),
        ch("«Qoyil» so‘zining asl ma’nosi qaysi?",
           ["so‘zlovchi, gap bilgan", "ish bilgan usta", "hayron qolgan", "g‘olib"],
           ["«Qoyil» so‘zlovchi degani; ish bilgan — omil."],
           13, "so‘zlovchi degani. Bu so‘z aslida so‘zamol odamga"),
        ch("«mot qilish» qanday ma’noni bildiradi?",
           ["bahsda raqibini yengish", "biror ishga rozilik berish", "or-nomusni pastga urish",
            "xulosa uchun dalil keltirish"],
           ["mot qilish — bahsda raqibini yengish."],
           9, "Bahsda raqibini yengish"),
        ch("Durdona Alimova fikricha, munozarada kim g‘olib?",
           ["befoyda tortishuvga kirishmagan odam", "eng ko‘p fakt keltirgan odam", "oxirgi so‘zni aytgan odam",
            "eng ta’sirchan so‘z ishlatgan odam"],
           ["Munozarada ustun kelgan emas, befoyda tortishuvga kirishmagan odam g‘olib."],
           7, "befoyda tortishuvga kirishmagan odam g‘olibdir"),
    ],
)

sys.exit(finish())
