"""3-sinf, 4-qism: son turlari, imlosi va topishmoqlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p4", 3, "Sonni qo‘llash, yozish va mustahkamlash",
      "grade3/g3p4-ch03-sonni-qollash-va-imlo.json", first=6)


def practice(title, definition, activity, example, questions):
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=[ch(prompt, options, [solution], page, quote)
               for prompt, options, solution, page, quote in questions])


SON = "Ko‘rsatilgan sonlar ishtirokida so‘z birikmalari hosil qiling"
TARTIB = "narsalarning joylashish tartibini ham bildirib"
HARF = "Harfiy ifoda bilan: to‘rtinchi qavat, oltinchi uy"
ARAB = "Arab raqamlari bilan: 2003-yil 1-sentabr"
RIM = "Rim raqamlari bilan: VI sinf, XXI asr"
AJRATISH = "Narsalarning sanog‘ini, tartibini bildirgan sonlarni aniqlab"
TOPISHMOQ = "Topishmoqdagi sonlarni o‘zi bog‘langan so‘z bilan birga yozing"
MAQOL = "Maqollarning ikkinchi qismini toping va ko‘chiring"

practice(
    "Son va sifatni ma’nosi hamda so‘rog‘iga ko‘ra farqlash",
    ("Sanoq bildirgan so‘z", "Son miqdorni bildirsa nechta? yoki qancha? so‘rog‘iga javob beradi. Masalan, to‘rtta daftar.", 11, SON),
    ("Son va sifat", "Ikkalasi ham otga bog‘lana oladi. Son nechtaligini aytadi, sifat esa belgini bildiradi: uchta katta kitob.", 11, "Son va sifat so‘z turkumini Venn diagrammasi orqali taqqoslang"),
    ("Bir ot, ikki savol", "«To‘rtta yangi qalam» birikmasida son va sifatni toping.",
     ["Nechta qalam? To‘rtta.", "Qanday qalam? Yangi."],
     "to‘rtta — son, yangi — sifat", 11, SON),
    [
        ("«Uchta qizil olma» birikmasida son qaysi?", ["uchta", "qizil", "olma"], "Uchta olmalarning miqdorini bildiradi.", 11, SON),
        ("«Uchta qizil olma» birikmasidagi sifat qaysi?", ["qizil", "uchta", "olma"], "Qizil olmaning rangini bildiradi.", 11, "Son va sifat so‘z turkumini Venn diagrammasi orqali taqqoslang"),
        ("«Og‘iz bir, quloq ikki» maqolida nechta son bor?", ["ikkita", "bitta", "uchta"], "Bir va ikki — son.", 10, "Og‘iz bir, quloq ikki"),
        ("Qaysi birikma sifatni ham, sonni ham o‘z ichiga oladi?", ["yettita qalin daftar", "qalin daftar", "yettita daftar"], "Yettita — son, qalin — sifat.", 11, "Son va sifat so‘z turkumini Venn diagrammasi orqali taqqoslang"),
        ("«Yetti o‘lchab, bir kes» maqolida necha marta kesish aytilgan?", ["bir marta", "yetti marta", "ikki marta"], "Bir kes iborasi bir marta kesish ma’nosida.", 10, "Yetti o‘lchab, bir kes"),
    ],
)

practice(
    "Sanoq va tartib sonni matnda ajratish",
    ("Tartib son", "Tartib son narsaning qatordagi o‘rnini bildiradi. U nechanchi? so‘rog‘iga javob beradi: yettinchi xona.", 16, TARTIB),
    ("Bir sonning ikki vazifasi", "Yetti xona xonalarning miqdorini, yettinchi xona ularning qaysi birini nazarda tutayotganimizni bildiradi.", 16, "Yettinchi xona"),
    ("Sinf haqida yozish", "«Uchta sinf kutubxonaga bordi. Ahmadjon to‘rtinchi sinfda o‘qiydi.» gaplaridagi sonlarni taqqoslang.",
     ["Nechta sinf? Uchta.", "Nechanchi sinf? To‘rtinchi."],
     "uchta — sanoq son, to‘rtinchi — tartib son", 18, "Ahmadjon uch yuz ikkinchi maktabning to‘rtinchi sinfida"),
    [
        ("«Yettinchi xona»dagi son qanday savolga javob beradi?", ["nechanchi?", "nechta?", "qayerda?"], "Yettinchi xonaning tartibini bildiradi.", 16, TARTIB),
        ("Qaysi birikmada miqdor bildirilgan?", ["olti harf", "oltinchi harf", "uzun harf"], "Olti harf nechta harf borligini aytadi.", 17, "Alifboda nechta unli harf bor"),
        ("«Uch yuz ikkinchi maktab»dagi son nimani bildiradi?", ["maktabning tartib raqamini", "maktablar miqdorini", "o‘quvchilar sonini"], "Uch yuz ikkinchi maktabning raqamini bildiradi.", 18, "Ahmadjon uch yuz ikkinchi maktabning to‘rtinchi sinfida"),
        ("«21-asr»ni so‘z bilan yozing.", ["yigirma birinchi asr", "yigirma bitta asr", "yigirma bir asr"], "Asrning o‘rni tartib son bilan yoziladi.", 18, "yigirma birinchi asming"),
        ("«O‘n ikkita rangli qalam»dagi son qaysi turga kiradi?", ["sanoq son", "tartib son", "rang sifati"], "O‘n ikkita qalamlar miqdorini bildiradi.", 26, "rangli qalam, o‘ninchi bino, qirq kun"),
    ],
)

practice(
    "Son imlosi: so‘z, arab va rim raqamlari",
    ("Uch xil yozuv", "Sonlar so‘z bilan, arab raqami yoki rim raqami bilan yozilishi mumkin: oltinchi uy, 1-sentabr, VI sinf.", 23, "Sonlar yozuvda uch xil ifodalanadi"),
    ("Gapdan shaklni aniqlash", "Avval sonning vazifasini tushuning. Sanoq son nechta?, tartib son nechanchi? so‘rog‘iga javob beradi. Yozuv almashtirilganda ma’no saqlanadi.", 26, AJRATISH),
    ("Rim raqamini o‘qish", "«VI sinf»ni so‘z bilan yozing.",
     ["V — besh, I — bir. V dan keyin I kelsa, unga bir qo‘shiladi.", "Sinfning tartibi bildirilgan."],
     "oltinchi sinf", 23, RIM),
    [
        ("Qaysi birikma harfiy ifodada berilgan?", ["to‘rtinchi qavat", "4-qavat", "IV qavat"], "To‘rtinchi harflar bilan yozilgan.", 23, HARF),
        ("Qaysi yozuvda arab raqamlari bor?", ["2003-yil 1-sentabr", "XXI asr", "oltinchi uy"], "2003 va 1 — arab raqamlari bilan yozilgan.", 23, ARAB),
        ("Qaysi yozuvda rim raqami bor?", ["XXI asr", "21-asr", "yigirma birinchi asr"], "XXI rim raqami bilan yozilgan.", 23, RIM),
        ("«O‘ninchi bino»ning arab raqami bilan yozilishi qaysi?", ["10-bino", "10 ta bino", "1-bino"], "O‘ninchi tartibni bildiradi, shuning uchun 10-bino yoziladi.", 26, "o‘ninchi bino, qirq kun, ikkinchi hosil"),
        ("«To‘qqizinchi may»dagi son qanday vazifada?", ["oyning qaysi kuni ekanini bildiradi", "oy necha kunligini bildiradi", "may oyining yildagi tartibini bildiradi"], "To‘qqizinchi so‘zi may oyidagi kunning tartibini bildiradi.", 25, "To‘qqizinchi may"),
    ],
)

practice(
    "Mustahkamlash: sonli topishmoq va maqollar",
    ("Sonni oti bilan yozing", "Matndan sonni topganda u qaysi narsaning miqdori yoki tartibini bildirayotganini aniqlang. Masalan, ikki qanot.", 27, TOPISHMOQ),
    ("Maqolning ikkala qismini o‘qing", "Ikkinchi qism birinchi fikrni tugallaydi. To‘la maqoldagi sonlarni toping va asosiy fikrni o‘z so‘zingiz bilan ayting.", 28, MAQOL),
    ("Ikkita birikmani ajrating", "«Pastakkina bo‘yi bor, yetti qavat to‘ni bor» topishmog‘ida son qaysi otga tegishli?",
     ["Necha qavat? Yetti qavat.", "Pastakkina miqdorni bildirmaydi."],
     "yetti qavat", 27, "Yetti qavat to‘ni bor"),
    [
        ("«Bir qushim bor ikki qanotli» topishmog‘ida miqdor bildiruvchi so‘zlar qaysi?", ["bir va ikki", "qushim va qanotli", "bor va ikki"], "Bir qushning, ikki esa qanotning miqdorini aytadi.", 27, "Bir qushim bor ikki qanotli"),
        ("«Ikkinchi qanoti qora»da «ikkinchi» nimani bildiradi?", ["qanotning tartibini", "qanotning rangini", "qanotlarning umumiy sonini"], "Nechanchi qanot? Ikkinchi.", 27, "ikkinchi qanoti qora"),
        ("«Uch kishi bilgan sirni …» maqolini yakunlang.", ["yuz kishi bilar", "uchta kitob yozar", "bir hunar yetar"], "Maqol sirning tez yoyilishi mumkinligini anglatadi.", 28, "Uch kishi bilgan sirni"),
        ("«Yuz hunarni chala bilgandan, bir hunarni to‘la bil» maqolining fikri qaysi?", ["bir ishni puxta o‘rganish", "faqat yuzgacha sanash", "o‘rganishni umuman boshlamaslik"], "Maqol ko‘p ishni chala bilishdan ko‘ra, bitta ishni puxta bilishni qadrlaydi.", 28, "Bir hunarni to‘la bil"),
        ("Qaysi birikmada topishmoqdagi son o‘z otiga bog‘langan?", ["yetti qavat", "qavat to‘ni", "pastakkina bo‘yi"], "Yetti qavat miqdorini ko‘rsatadi.", 27, "Yetti qavat to‘ni bor"),
    ],
)

sys.exit(finish())
