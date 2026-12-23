"""Ona tili 11-sinf, 2-qism, II fasl: So‘z qo‘llash me’yorlari (PDF 26–45)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p2", 2, "So‘z qo‘llash me’yorlari", "grade11/g11p2-ch02-soz-qollash.json", first=3)

# 3 ─ O‘rinli va noo‘rin so‘zlar; nutqdagi taqiqlar
lesson(
    "O‘rinli va noo‘rin so‘zlar; nutqdagi taqiqlar",
    cards=[
        rule("Noo‘rin so‘z",
             "So‘zni tanlash **bilim va farosat** talab qiladi. *«Mening joyimga o‘tirib olibsiz»* — noo‘rin; "
             "*«Kechirasiz, bu joyni men band qilgan edim»* — o‘rinli. *«Talashib qolishibdi»* o‘rniga — "
             "*«Ular tortishib qolishibdi»*.",
             27, "So‘zlarni anglash, farqlash, tanlash va qo‘llash bilim va farosatni talab qiladi"),
        rule("Nutqiy taqiq (tabu)",
             "Ayrim tushunchalarni madaniy me’yorga ko‘ra **ochiq aytib bo‘lmaydi** — bu **taqiq** (tabu; polineziya "
             "tilidan). O‘rniga **yumshoq**, madaniy ifoda qo‘llanadi.",
             31, "polineziya tilidan olingan"),
        rule("Taqiq turlari",
             "**Qo‘rquv** asosida: *chayon → gajak*, *o‘lmoq → ketmoq*; **uyat** asosida: *tug‘moq → farzandli "
             "bo‘lmoq*; **hurmat** asosida: *sen → siz*, *bor → boring*.",
             31, "qo‘rquv asosida (chayon so‘zi o‘rnida gajak"),
    ],
    examples=[
        ex("Taqiq turi",
           "«chayon» o‘rniga «gajak» deyilsa — bu qaysi asosdagi taqiq?",
           ["Odamlar chayondan qo‘rqadi.", "Nomi aytilmaydi."],
           "qo‘rquv asosida", 31, "qo‘rquv asosida (chayon so‘zi o‘rnida gajak"),
    ],
    qs=[
        ch("So‘zlarni tanlash va qo‘llash nimani talab qiladi?",
           ["bilim va farosatni", "faqat tezlikni", "faqat ovozni", "hech narsani"],
           ["Bilim va farosat."],
           27, "So‘zlarni anglash, farqlash, tanlash va qo‘llash bilim va farosatni talab qiladi"),
        ch("«Ikki kishi talashib qolishibdi» gapida qaysi so‘z noo‘rin?",
           ["talashmoq", "ikki", "kishi", "qolmoq"],
           ["talashmoq o‘rniga tortishmoq."],
           27, "jumlasida talashmoq so‘zlari noo‘rin qo‘llangan"),
        ch("Qaysi gap farosatli, o‘rinli?",
           ["Ular tortishib qolishibdi.", "Ular talashib qolishibdi.", "Ular urishib ketishibdi.",
            "Ular yulishib qolishibdi."],
           ["tortishmoq — o‘rinli."],
           27, "Ular tortishib qolishibdi"),
        ch("Nutqiy taqiq fanda qanday nomlanadi?",
           ["tabu", "sinonim", "omonim", "metafora"],
           ["Polineziya tilidan — tabu."],
           31, "polineziya tilidan olingan"),
        ch("Taqiq so‘z o‘rniga qanday ifoda qo‘llanadi?",
           ["yumshoq, madaniy ifoda", "qo‘pol ifoda", "chet so‘z", "raqam"],
           ["Madaniy ifoda."],
           31, "Madaniy nutqning o‘z qoidalari bor"),
        ch("«o‘lmoq» o‘rniga «ketmoq» deyish qaysi asosdagi taqiq?",
           ["qo‘rquv", "hurmat", "uyat", "hazil"],
           ["Qo‘rquv."],
           31, "o‘lmoq so‘zi o‘rnida ketmoq so‘zlari qo‘llanishi"),
        ch("«sen» o‘rniga «siz» deyish qaysi asosdagi taqiq?",
           ["hurmat", "qo‘rquv", "uyat", "sheva"],
           ["Hurmat."],
           31, "hurmat asosida (sen-siz, bor-boring kabi)"),
        ch("«tug‘moq» o‘rniga «farzandli bo‘lmoq» deyish qaysi asosda?",
           ["uyat", "qo‘rquv", "hurmat", "ilmiy"],
           ["Uyat."],
           31, "uyat asosida (tug‘moq"),
    ],
)

# 4 ─ Evfemizm, disfemizm; olmoshlar uslubiyati
lesson(
    "Evfemizm va disfemizm; olmoshlar uslubiyati",
    cards=[
        rule("Evfemizm",
             "Fikrni **og‘ir botmaydigan**, yumshoq qilib ifodalash vositasi (grekcha «yumshoq gapirmoq»). "
             "O‘rinli qo‘llash — **madaniyatlilik** belgisi. Sizlash, turmush o‘rtog‘ini *dadasi, oyisi* deyish ham "
             "evfemizm.",
             36, "Fikrni og‘ir botmaydigan, tinglovchiga malol"),
        rule("Disfemizm",
             "Evfemizmning **aksi** — qo‘pol ifoda (grekcha «qo‘pol gapirmoq»): *rasvo bo‘libdi*, *dard uribdi*. "
             "Ko‘p qo‘llash **madaniyatsizlik**ni ko‘rsatadi. **Betaraf** ifoda o‘rtada: *joni chiqdi — o‘ldi — uzildi*.",
             36, "Evfemizmning aksi disfemizm"),
        rule("Olmoshlar uslubiyati",
             "1) *men, sen* — kesimdagi shaxs-son qo‘shimchasi bor, shuning uchun ta’kidsiz qo‘llash **o‘rinli emas**. "
             "2) *biz* — kamtarlik: *Bu ishni biz qildik*. 3) *Siz* — hurmat; yozuvda gap orasida **bosh harf**: "
             "*Hazrat, Sizga ixlosim baland*. 4) *ular, o‘zlari* — ism o‘rnida hurmat bilan.",
             40, "Ayrim olmoshlar evfemizm sifatida qo‘llanadi"),
        card("Ortiqcha olmosh",
             "Badiiy matnda kishilik olmoshlarini **ortiqcha** qo‘llash matn saviyasini tushiradi.",
             40, "kishilik olmoshlarining ortiqcha qo‘llanishi matn uslubiyatiga ta‘sir qiladi"),
    ],
    examples=[
        ex("Evfemizm, betaraf, disfemizm",
           "«uzildi», «o‘ldi», «joni chiqdi» — qaysi biri betaraf?",
           ["uzildi — yumshoq (evfemizm).", "joni chiqdi — qo‘pol (disfemizm).", "o‘rtadagisi — betaraf."],
           "o‘ldi", 36, "disfemizm va evfemizm ikki chekkada, betaraf ifoda esa ular o‘rtasida turadi"),
    ],
    qs=[
        ch("Evfemizm nima?",
           ["fikrni og‘ir botmaydigan qilib ifodalash vositasi", "qo‘pol ifoda", "chet so‘z", "qisqartma"],
           ["Yumshoq ifoda."],
           36, "Fikrni og‘ir botmaydigan, tinglovchiga malol"),
        ch("Evfemizmning aksi nima?",
           ["disfemizm", "sinonim", "antonim", "omonim"],
           ["Disfemizm."],
           36, "Evfemizmning aksi disfemizm"),
        ch("«dard uribdi» qanday ifoda?",
           ["disfemizm", "evfemizm", "betaraf", "ibora emas"],
           ["Qo‘pol — disfemizm."],
           36, "kasal tushunchasi uchun qo‘llangan dard uribdi ifodalari disfemizmga misol"),
        ch("Disfemizmni ko‘p qo‘llash nimani ko‘rsatadi?",
           ["madaniyatsizlikni", "bilimdonlikni", "kamtarlikni", "hurmatni"],
           ["Madaniyatsizlik."],
           36, "Nutqda disfemizmni ko‘p qo‘llash kishining madaniyatsiz ekanini ko‘rsatadi"),
        ch("Sizlash nimaga misol?",
           ["evfemizmga", "disfemizmga", "jargonga", "dialektizmga"],
           ["Evfemizm."],
           36, "sizlash kabilarni ham evfemizmga misol qilish mumkin"),
        ch("Nega so‘zlashuvda ta’kidsiz «men, sen» qo‘llash unchalik o‘rinli emas?",
           ["shaxs-son kesimdagi qo‘shimchadan bilinib turadi", "ular eskirgan", "ular chet so‘z", "qoida yo‘q"],
           ["Kesim shaxsni ko‘rsatadi."],
           40, "bu olmoshlarni qo‘llash unchalik o‘rinli emas"),
        ch("«Bu ishni biz qildik» — biz olmoshi qanday ma’noda?",
           ["kamtarlik", "manmanlik", "ko‘plik", "qo‘pollik"],
           ["Kamtarlik."],
           40, "to‘g‘ri qo‘llash so‘zlovchi madaniyatidan darak beradi"),
        ch("Hurmat uchun yozuvda gap orasida «Siz» qanday yoziladi?",
           ["bosh harf bilan", "kichik harf bilan", "qo‘shtirnoqda", "qavsda"],
           ["Bosh harf."],
           40, "yozuvda gap orasida uni bosh harf bilan yozish ham suhbatdoshga hurmat"),
        ch("Kishilik olmoshlarini badiiy matnda ortiqcha qo‘llash nimaga olib keladi?",
           ["matn saviyasini tushiradi", "matnni boyitadi", "ta’sir qilmaydi", "matnni qisqartiradi"],
           ["Saviya tushadi."],
           40, "kishilik olmoshlarining ortiqcha qo‘llanishi matn uslubiyatiga ta‘sir qiladi"),
    ],
)

sys.exit(finish())
