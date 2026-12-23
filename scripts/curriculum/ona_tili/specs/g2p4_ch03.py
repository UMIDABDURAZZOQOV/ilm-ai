"""2-sinf, 4-qism: 23–24-mavzulardagi nutq va suhbat mashqlari."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g2-p4", 3, "Nutq va suhbat mashqlari",
      "grade2/g2p4-ch03-nutq-va-suhbat-mashqlari.json", first=6)

NUTQ = "Nutq kishilarga shaxs va narsa haqida xabar berish yoki so‘rash uchun kerak"
TURLAR = "Og‘zaki va yozma nutqning farqini tushuntirib"
SUHBAT = "Ikki yoki undan ortiq odamning o‘zaro so‘zlashuvi suhbat deb ataladi"

lesson(
    "Dunyo tillari: nutq orqali so‘rash va xabar berish",
    cards=[
        rule("Nutq nima uchun kerak?", "Nutq orqali biror kishi yoki narsa haqida xabar beramiz yoki so‘raymiz.", 33, NUTQ),
        card("Og‘zaki va yozma nutq", "Gapirib bildirsak — og‘zaki nutq. Yozib bildirsak — yozma nutq.", 33, TURLAR),
    ],
    examples=[
        ex("Bir fikrni ikki usulda yetkazish", "Do‘stingizdan daftar qayerda ekanini qanday so‘raysiz?",
           ["Yonida bo‘lsangiz, ovoz chiqarib so‘raysiz.", "Uzoqda bo‘lsa, xabar yozib so‘rashingiz mumkin."],
           "«Daftar qayerda?» savolini og‘zaki yoki yozma shaklda yetkazish mumkin.", 33, NUTQ),
    ],
    qs=[
        ch("«Bugun dars bor» gapi nima vazifa bajaradi?", ["xabar beradi", "savol beradi", "sanoqni bildiradi"], ["Gap bugungi dars haqida ma’lumot beradi."], 33, NUTQ),
        ch("Qaysi gap yordamida ma’lumot so‘raladi?", ["Kutubxona qayerda?", "Kutubxona ochiq.", "Kutubxonada kitob bor."], ["Qayerda? savoli joy haqida ma’lumot so‘raydi."], 33, NUTQ),
        ch("Do‘stingizga xat yozdingiz. Bu qanday nutq?", ["yozma", "og‘zaki", "ikkalasi"], ["Xat yozuv orqali yetkaziladi."], 33, TURLAR),
        ch("Ustozingiz savolga gapirib javob berdi. Bu qanday nutq?", ["og‘zaki", "yozma", "ikkalasi"], ["Gapirib berilgan javob og‘zaki nutqdir."], 33, TURLAR),
        ch("Qaysi holat og‘zaki nutqqa misol?", ["telefon orqali gaplashish", "xabar yozish", "xat jo‘natish"], ["Telefon orqali ovoz bilan gaplashamiz."], 33, TURLAR),
    ],
)

lesson(
    "Mening shirin suhbatlarim: suhbat odobi",
    cards=[
        rule("Suhbat", "Ikki yoki undan ko‘p kishi bir-biri bilan gaplashsa, suhbat bo‘ladi.", 41, SUHBAT),
        card("Suhbatdoshni hurmat qilish", "Suhbatdoshni diqqat bilan tinglang. So‘zini tugatgach javob bering. Kattalarga siz deb murojaat qiling.",
             43, "Suhbatdoshingni qunt bilan eshit. Gapini bo‘lma"),
    ],
    examples=[
        ex("Kattadan yordam so‘rash", "Katta yoshli kishidan kutubxonaga yo‘l so‘rang.",
           ["Avval salomlashing.", "Keyin savolni hurmat bilan ayting va javobni tinglang."],
           "Assalomu alaykum. Kutubxonaga qanday borsam bo‘ladi, aytib yuborasizmi?",
           42, "ularni sensiramay, sizlab gapirishing kerak"),
    ],
    qs=[
        ch("Qaysi holat suhbatga misol?", ["ikki do‘st bir-biriga savol berib gaplashyapti", "bir bola kitob o‘qiyapti", "bir bola yolg‘iz rasm chizyapti"],
           ["Ikki do‘stning o‘zaro so‘zlashuvi suhbat bo‘ladi."], 41, SUHBAT),
        ch("Suhbatdoshingiz gapirayotganida nima qilasiz?", ["gapini oxirigacha tinglayman", "gapini bo‘laman", "ovozimni balandlataman"],
           ["Suhbatdoshning gapini bo‘lmay eshitish odobdir."], 43, "Suhbatdoshingni qunt bilan eshit. Gapini bo‘lma"),
        ch("Kattaga qaysi murojaat mos?", ["Siz o‘tiring.", "Sen o‘tir.", "Qani, o‘tir."],
           ["Siz deb murojaat qilish hurmatni bildiradi."], 42, "ularni sensiramay, sizlab gapirishing kerak"),
        ch("Sotuvchi bilan odobli suhbatni qanday boshlaymiz?", ["Assalomu alaykum.", "Tezroq xizmat qiling!", "Nega kelmadingiz?"],
           ["Salomlashish muloyim suhbat boshlashga yordam beradi."], 45, "Assalomu alaykum, do‘konimizga xush kelibsiz"),
        ch("Uch kishi bir-biri bilan gaplashsa, bu suhbatmi?", ["ha, uch kishi ham suhbatlashishi mumkin", "faqat ikki kishi bo‘lsa suhbat bo‘ladi", "faqat bir kishi bo‘lsa suhbat bo‘ladi"],
           ["Suhbatda ikki yoki undan ortiq kishi qatnashishi mumkin."], 41, SUHBAT),
    ],
)

sys.exit(finish())
