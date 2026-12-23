"""3-sinf, 2-qism: so‘z tarkibini mustahkamlash va tabriknoma yozish."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p2", 4, "Asosdosh so‘zlar va tabriknoma",
      "grade3/g3p2-ch04-asosdosh-sozlar-va-tabriknoma.json", first=12)


def practice(title, rule_card, work_card, example, questions):
    lesson(title, cards=[rule(*rule_card), card(*work_card)], examples=[ex(*example)],
           qs=[ch(prompt, options, [solution], page, quote)
               for prompt, options, solution, page, quote in questions])


ASOS = "Asosdosh so‘zlar uchun umumiy bo‘lgan qism asos deb nomlanadi"
GURUH = "Berilgan so‘zlarni mazmunan mos"
TOGRI = "Tushirib qoldirilgan asoslarni toping va yozing"
YASOVCHI = "Har bir so‘zning asosi va so‘z yasovchi qo‘shimchasini toping"
TURLASH = "So‘z yasovchi qo‘shimchasi bir xil bo‘lgan so‘zlarni guruhlarga ajratib yozing"
TABRIK = "do‘stingizga yoki tanishingizga tabriknoma yozing"

practice(
    "Asos va asosdosh so‘zlar: so‘z oilalarini tuzish",
    ("Umumiy asos", "Asosdosh so‘zlarda bir xil ma’no bilan bog‘langan umumiy qism bor. Shu qism asos bo‘ladi.", 44, ASOS),
    ("Ma’no bo‘yicha guruhlash", "Avval bir-biriga ma’nosi yaqin so‘zlarni to‘plang. So‘ng ularda umumiy bo‘lgan qismni belgilang.", 48, GURUH),
    ("Sut so‘zining oilasi", "«Sutchi, sutli, sutsiz, zargar» qatoridan sutga asosdosh so‘zlarni tanlang.",
     ["Sutchi sut bilan ishlaydigan shaxsni, sutli va sutsiz tarkibda sut bor yoki yo‘qligini bildiradi.",
      "Zargar esa zar bilan bog‘liq."], "sutchi, sutli, sutsiz", 48, "sutchi, sutli, sutsiz"),
    [
        ("«Sutchi» va «sutli» so‘zlarining umumiy qismi qaysi?", ["sut", "sutl", "chi"], "Ikki so‘zda ham sut asosi bor.", 48, "sutchi, sutli, sutsiz"),
        ("«Zargar» qaysi guruhga kiradi?", ["zar, zarli, zarsiz", "pul, pulli, pulsiz", "sut, sutli, sutsiz"], "Zargar so‘zining asosi zar.", 48, "Zar, zargar, zarli, zarsiz"),
        ("«Pulli» va «pulsiz» nimasi bilan asosdosh?", ["ikkalasi ham pul asosidan yasalgan", "ikkalasi bir xil narsani bildiradi", "ikkalasida bir xil qo‘shimcha bor"], "Qo‘shimchalar boshqa, ammo asos bitta.", 48, "Pul, pulli, pulsiz"),
        ("Qaysi so‘z «sutchi»ga asosdosh emas?", ["suvli", "sutsiz", "sutli"], "Suvli so‘zining asosi suv.", 48, GURUH),
        ("«Bog‘bon» va «bog‘ga» so‘zlarida qaysi qism umumiy?", ["bog‘", "bon", "ga"], "Bog‘ — har ikkala so‘zning asosi.", 46, "Bog‘bon o‘quvchilarni bog‘ga taklif qildi"),
    ],
)

practice(
    "Asosdosh so‘zlar: jadvaldagi xatolarni tuzatish",
    ("Yozilishi bir xil asos", "Asosdosh so‘zlarda asos bir xil yoziladi. Boshqa qismlari ularning ma’nosiga o‘zgarish kiritishi mumkin.", 51, TOGRI),
    ("O‘xshash yozuvning o‘zi yetmaydi", "Ikki so‘zning boshi o‘xshasa, ma’nosini ham tekshiring. O‘xshash harflar tasodifan kelishi mumkin.", 62, "ko‘prik so‘zi asosdosh so‘z emas"),
    ("Yolg‘on fikrni tuzatish", "«Ko‘p va ko‘prik asosdosh» fikrini tekshiring.",
     ["So‘zlar boshidagi harflar o‘xshaydi.", "Ko‘p miqdorni, ko‘prik o‘tish uchun qurilgan inshootni bildiradi."],
     "Ko‘p va ko‘prik asosdosh so‘zlar emas.", 62, "ko‘prik so‘zi asosdosh so‘z emas"),
    [
        ("Qaysi fikr to‘g‘ri?", ["Asosdosh so‘zlarda ma’no jihatdan umumiy asos bor.", "Asosdosh so‘zlarda ma’no mutlaqo boshqa bo‘ladi.", "Birinchi harfi bir xil so‘zlarning hammasi asosdosh."], "Shakl bilan birga ma’no ham tekshiriladi.", 44, ASOS),
        ("«Gulli», «gulsiz», «gulladi» so‘zlarining asosini toping.", ["gul", "gull", "li"], "Gul uchalasiga umumiy qism.", 51, TOGRI),
        ("«Gulchi, gulzor, ko‘prik» qatoridagi ortiqcha so‘z qaysi?", ["ko‘prik", "gulchi", "gulzor"], "Ko‘prik gul asosidan yasalmagan.", 51, TOGRI),
        ("«…li» va «…siz» shakllariga bir xil asos qo‘yib, pul bilan bog‘liq ikki so‘z yasang.", ["pul", "sut", "zar"], "Pulli va pulsiz so‘zlarining asosi pul.", 48, "Pul, pulli, pulsiz"),
        ("Qaysi qatorda ikkala so‘z bir xil asosga ega?", ["temir, temirchi", "sinf, temirchi", "xatarsiz, kuchli"], "Temirchi so‘zi temirdan yasalgan.", 45, "Bog‘bon - Kim? Temirchi - Kim?"),
    ],
)

practice(
    "Yasovchi qo‘shimcha: matndan asos va yasovchini ajratish",
    ("Yangi ma’no", "Yasovchi qo‘shimcha asosga qo‘shilib yangi ma’noli so‘z yasaydi. Masalan, do‘st va do‘stsiz boshqa-boshqa ma’noni bildiradi.", 59, "inson ham do‘stsiz yashay olmaydi"),
    ("Matnda tahlil qilish", "So‘zning yangi ma’nosi qaysi asosga bog‘langanini aniqlang. So‘ng yangi ma’no yasagan qo‘shimchani ajrating.", 57, YASOVCHI),
    ("Asos va yasovchini ajratish", "«Qush qanotsiz yashay olmaydi» gapidagi yasama so‘zni tahlil qiling.",
     ["Qanot — asos.", "Yo‘qlik ma’nosini -siz qo‘shimchasi hosil qiladi."], "qanot + -siz", 59, "qush qanotsiz yashay olmaganidek"),
    [
        ("«Suvsiz» so‘zining asosi qaysi?", ["suv", "suvs", "siz"], "Suvsiz — suvi yo‘q degani. Umumiy asos suv.", 59, "Baliq suvsiz, qush qanotsiz"),
        ("«Do‘stsiz» so‘zining yasovchisi qaysi?", ["-siz", "-ga", "-dosh"], "Bu yerda -siz do‘st yo‘qligini bildiradi.", 59, "inson ham do‘stsiz yashay olmaydi"),
        ("«Sababchi» so‘zini qanday tahlil qilamiz?", ["sabab + -chi", "saba + -bchi", "sababch + -i"], "Sabab — asos, -chi — yasovchi.", 58, "kasallikning paydo bo‘lishiga ham sababchi"),
        ("«Eng yaqin do‘stim» haqida yozilgan matnda qaysi juftlikni asosdosh deb belgilash mumkin?", ["do‘st, do‘stsiz", "yaqin, do‘st", "do‘st, sirdosh"], "Do‘st ikkala so‘zga umumiy asos.", 60, "Tuzgan matningizdagi asos va asosdosh so‘zlarni"),
        ("«Sirdosh» so‘zidagi -dosh qanday vazifa bajaradi?", ["yangi ma’noli so‘z yasaydi", "harakatning joyini bildiradi", "harakatning yo‘nalishini bildiradi"], "Sirdosh sirni baham ko‘radigan kishini bildiradi.", 59, "do‘st deb atalmish sirdosh, hamdard"),
    ],
)

practice(
    "Yasovchi qo‘shimcha: bir xil yasovchili so‘zlarni guruhlash",
    ("Guruhning belgisi", "Turli asoslardan yasalgan so‘zlar bir xil yasovchiga ega bo‘lishi mumkin: ilmli va nurli so‘zlarida -li bir xil.", 61, TURLASH),
    ("Asosdosh va bir xil yasovchili so‘zlarni farqlang", "Asosdosh so‘zlarda asos bitta. Bir xil yasovchili so‘zlarda qo‘shimcha bitta, asoslari boshqa bo‘lishi mumkin.", 62, "o‘g‘il bolalarga asosdosh so‘z aytadilar"),
    ("Ikki xil guruh", "«Ovchi, ovsiz, aqlli, ilmli» so‘zlarini solishtiring.",
     ["Ovchi va ovsiz bir asosdan yasalgan.", "Aqlli va ilmli bir xil -li yasovchisini olgan."],
     "Asosdosh: ovchi, ovsiz. Bir xil yasovchili: aqlli, ilmli.", 63, "ovsiz aqlli besh nurli"),
    [
        ("«Ixtiyorsiz» va «mashaqqatsiz»da qaysi yasovchi takrorlangan?", ["-siz", "-li", "-chi"], "Ikkala so‘z ham -siz bilan yasalgan.", 61, "ixtiyorsiz, mashaqqatsiz"),
        ("Qaysi juftlikda -li qo‘shimchasi bir xil?", ["aqlli, nurli", "ovchi, ovsiz", "oqla, ishla"], "Aqlli va nurli so‘zlarida -li bor.", 63, "ovsiz aqlli besh nurli"),
        ("«Ishla, gulla» juftligining umumiy yasovchisi qaysi?", ["-la", "-li", "-chi"], "Ish + -la, gul + -la.", 63, "ishla ovchi gulla"),
        ("«Ovchi» va «ovsiz» qanday bog‘langan?", ["asosi bir xil, yasovchisi boshqa", "asosi boshqa, yasovchisi bir xil", "asosi va yasovchisi bir xil"], "Ov — umumiy asos. -chi va -siz — ikki xil yasovchi.", 63, "ovsiz aqlli besh nurli"),
        ("-li guruhi uchun yana qaysi so‘z mos?", ["ilmli", "oqla", "ovchi"], "Ilmli so‘zining oxirida -li yasovchisi bor.", 63, "urdi oqla ilmli"),
    ],
)

practice(
    "Ijodkorlik soati: tabriknoma yozish",
    ("Tabriknoma tuzilishi", "Salom va murojaat bilan boshlang. Qaysi voqea munosabati bilan tabriklayotganingizni ayting. Samimiy tilak yozing.", 64, TABRIK),
    ("Mustaqil topshiriq", "Kimga tabriknoma yozishingizni tanlang. Salom, tabrik va tilakni yozing. Oxirida ismingizni qo‘yib, ixcham matnni qayta o‘qing.", 64, "Assalomu alaykum, aziz ustozim!"),
    ("Ustozga tabrik", "Ustozingizga tug‘ilgan kuni uchun tabriknoma yozing.",
     ["Hurmat bilan salom bering.", "Tabrik sababini va ikkita tilakni ayting."],
     "Assalomu alaykum, aziz ustozim! Tug‘ilgan kuningiz muborak! Sizga sog‘lik va quvonch tilayman. Hurmat bilan, Dilnoza.",
     64, "Assalomu alaykum, aziz ustozim!"),
    [
        ("Ustozga tabriknomani qanday boshlash mumkin?", ["Assalomu alaykum, aziz ustozim!", "Kitobni kecha oldim.", "Bugun yomg‘ir yog‘di."], "Salom va murojaat tabriknomani boshlab beradi.", 64, "Assalomu alaykum, aziz ustozim!"),
        ("Qaysi gap tabrik sababini aniq bildiradi?", ["Tug‘ilgan kuningiz bilan tabriklayman!", "Sizga bir xat yozdim.", "Yutuqlar haqida o‘yladim."], "Gap qaysi voqea bilan tabriklayotganimizni bildiradi.", 64, TABRIK),
        ("Qaysi jumla tilak bildiradi?", ["Sizga sog‘lik va quvonch tilayman.", "Men kitobni oldim.", "Ustozimiz dars o‘tdilar."], "Tilakda boshqaga yaxshi narsa istaymiz.", 64, TABRIK),
        ("Tabriknoma uchun qaysi tartib mos?", ["salom, tabrik, tilak, imzo", "imzo, tilak, tabrik, salom", "tilak, imzo, salom, tabrik"], "Avval murojaat, so‘ng tabrik va tilak yoziladi.", 64, TABRIK),
        ("«Gulli tabriknoma»dagi «gulli» so‘zining asosi qaysi?", ["gul", "gull", "li"], "Gul asosiga -li qo‘shilgan.", 65, "asos va asosdosh so‘zlar bo‘lishi mumkin"),
    ],
)

sys.exit(finish())
