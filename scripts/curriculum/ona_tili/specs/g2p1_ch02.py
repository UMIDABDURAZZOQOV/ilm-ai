"""Ona tili 2-sinf, 1-qism: harf birikmasi bilan ifodalanadigan undoshlar (PDF 77–86)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p1", 2, "Harf birikmalari: sh, ch, ng", "grade2/g2p1-ch02-harf-birikmalari.json", first=5)

# 6-mavzu ─ Mening mahallam
lesson(
    "Harf birikmasi bilan yoziladigan undoshlar: sh, ch, ng",
    cards=[
        rule("Harf birikmasi",
             "O‘zbek tilidagi **sh, ch, ng** undosh tovushlari **ikki harf** bilan — **harf birikmasi** bilan yoziladi. "
             "Ikki harf yozilsa ham, ular **bitta tovush**ni bildiradi.",
             79, "sh, ch, ng undosh tovushlari harf birikmasi bilan ifodalanadi"),
        rule("Bo‘g‘inga ajratish",
             "Harf birikmasi **bitta tovush** bo‘lgani uchun bo‘g‘inga ajratganda **bo‘linmaydi**: "
             "*teng-dosh, kul-rang, zang*. «za-ng», «ra-ng-dor» — xato.",
             83, "Namuna: teng-dosh"),
        card("Misollar",
             "*sh*: qo‘shni, dushanba, pashsha; *ch*: ko‘cha, kichik, chumoli; *ng*: tengdosh, jangchi, bodring.",
             79, "qo‘shni • chumoli • uchburchak"),
    ],
    examples=[
        ex("Harf birikmasini topish",
           "«qo‘shni», «chap», «yaxshilik» so‘zlarida qaysi tovush ikki harf bilan yozilgan?",
           ["qo‘**sh**ni — sh", "**ch**ap — ch", "yax**sh**ilik — sh"],
           "sh va ch harf birikmalari",
           78, "Qo‘shni, chap, yaxshilik kabi so‘zlarda"),
        ex("Bo‘g‘inga to‘g‘ri ajratish",
           "«rangdor» so‘zini bo‘g‘inga to‘g‘ri ajrating.",
           ["ng — bitta tovush, uni bo‘lmaymiz.", "Unlilar: a, o — demak ikki bo‘g‘in."],
           "rang-dor",
           86, "za-ng ko‘n-glim ra-ng-dor"),
    ],
    qs=[
        ch("Qaysi undosh tovushlar harf birikmasi bilan yoziladi?",
           ["sh, ch, ng", "b, d, g", "a, o, u", "k, q, x"],
           ["Kitobdagi qoida: sh, ch, ng harf birikmasi bilan ifodalanadi."],
           79, "sh, ch, ng undosh tovushlari harf birikmasi bilan ifodalanadi"),
        ch("«qo‘shni» so‘zida qaysi harf birikmasi bor?",
           ["sh", "ch", "ng", "harf birikmasi yo‘q"],
           ["qo‘-sh-ni: sh."],
           78, "Qo‘shni, chap, yaxshilik kabi so‘zlarda"),
        ch("«pashsha» so‘zida sh harf birikmasi necha marta yozilgan?",
           ["2 marta", "1 marta", "3 marta", "umuman yo‘q"],
           ["pa**sh**-**sh**a — ikki marta."],
           79, "ishchi • pashsha"),
        ch("«tengdosh» so‘zi bo‘g‘inga qanday ajratiladi?",
           ["teng-dosh", "te-ngdosh", "ten-gdosh", "tengd-osh"],
           ["ng bo‘linmaydi: teng-dosh."],
           83, "Namuna: teng-dosh"),
        ch("Qaysi so‘z bo‘g‘inga to‘g‘ri ajratilgan?",
           ["kul-rang", "za-ng", "ra-ng-dor", "ke-ng"],
           ["ng harf birikmasi bo‘linmaydi; zang va keng — bir bo‘g‘inli so‘zlar."],
           86, "za-ng ko‘n-glim ra-ng-dor"),
        ch("Maqolni to‘ldiring: «Yaxshi qo‘shni uzoq ... yaxshi».",
           ["qarindoshdan", "do‘stdan", "ko‘chadan", "mahalladan"],
           ["Maqol: Yaxshi qo‘shni uzoq qarindoshdan yaxshi."],
           80, "Yaxshi qo‘shni uzoq qarindoshdan"),
        ch("Kamolon mahallasi tarixda nega «Kamongaron» deb atalgan?",
           ["u yerda kamon yasaydigan hunarmandlar yashagan", "u yerda kamalak ko‘p chiqqan", "u yer kam odamli bo‘lgan", "u yerda bozor bo‘lgan"],
           ["Matnda: ilgari bu yerlarda kamon yasaydigan hunarmandlar yashagan."],
           82, "kamon yasaydigan hunarmandlar yashagan"),
        ch("Buvijonning aytishicha, kimlar qo‘shni hisoblanadi?",
           ["har tomondagi qirq hovlidagilar", "faqat yon qo‘shni", "faqat qarindoshlar", "faqat sinfdoshlar"],
           ["Old, orqa, chap va o‘ng tarafdagi qirq hovlidagilarning hammasi qo‘shni."],
           78, "orqa tarafidagi qirq hovli"),
        ch("«ko‘cha» so‘zidagi harf birikmasi qaysi?",
           ["ch", "sh", "ng", "o‘"],
           ["ko‘-**ch**a — ch."],
           79, "ko‘cha • dushanba • kichik"),
    ],
)

sys.exit(finish())
