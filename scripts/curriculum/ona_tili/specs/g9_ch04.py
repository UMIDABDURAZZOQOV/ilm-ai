"""Ona tili 9-sinf, 4-bo‘lim: Ergashgan qo‘shma gaplar (PDF 41–66).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 4, "Ergashgan qo‘shma gaplar", "grade9/g9-ch04-ergashgan.json", first=7)

# 7 ─ Ergashgan qo‘shma gap, bosh va ergash gap, bog‘lovchi vositalar
lesson(
    "Ergashgan qo‘shma gap: bosh va ergash gap",
    cards=[
        rule("Ergashgan qo‘shma gap",
             "Qismlari **ergashtiruvchi bog‘lovchilar** yoki shunday vazifadagi so‘zlar yordamida bog‘langan qo‘shma "
             "gap — **ergashgan qo‘shma gap**.",
             41, "Qismlari ergashtiruvchi bog‘lovchilar yoki shunday bog‘lovchi vazifasidagi so‘zlar"),
        rule("Bosh va ergash gap",
             "Ergashgan qo‘shma gap doimo **ikki qismdan** iborat. Mazmuni izohlanayotgan gap — **bosh gap**, bosh gap "
             "mazmunini izohlayotgan gap — **ergash gap**.",
             42, "Mazmuni izohlanayotgan gap bosh gap"),
        card("So‘z birikmasiga o‘xshashlik",
             "Ergashgan qo‘shma gap tuzilishiga ko‘ra **so‘z birikmasiga** o‘xshaydi: birikma ham doimo ikki qismdan — "
             "**hokim** va **tobe** so‘zdan iborat. Bosh gap — hokim, ergash gap — tobe qism kabi.",
             43, "hokim va tobe so‘zlardan tashkil topadi"),
        rule("Bog‘lovchi vositalar",
             "Ergash gap bosh gapga bog‘lanadi: 1) **ergashtiruvchi bog‘lovchilar**; 2) **ko‘makchili qurilmalar** "
             "(shuning uchun, shu sababli); 3) **-ki** yuklamasi; 4) **nisbiy so‘zlar** (kim — o‘sha, nima — shu); "
             "5) **deb** so‘zi.",
             45, "3) -ki yuklamasi; 4) nisbiy so‘zlar"),
    ],
    examples=[
        ex("Qismlarni ajratamiz",
           "«Kamtar bo‘l, chunki kamtarlik insonni kamolotga boshlaydi.»",
           ["«Kamtar bo‘l» — izohlanayotgan qism, bosh gap.", "«chunki ...» — sababni izohlaydi, ergash gap."],
           "bosh gap: Kamtar bo‘l; ergash gap: chunki ...", 41,
           "Kamtar bo‘l, chunki kamtarlik insonni kamolotga boshlaydi"),
        ex("Shart orqali",
           "«Erta eksang, erta o‘rasan.»",
           ["«Erta eksang» — shartni bildiradi, ergash gap.", "«erta o‘rasan» — bosh gap."],
           "ergash gap oldin, bosh gap keyin", 42, "Erta eksang, erta o‘rasan"),
    ],
    qs=[
        ch("Ergashgan qo‘shma gap qismlari nima yordamida bog‘lanadi?",
           ["ergashtiruvchi bog‘lovchilar va shunday vazifadagi so‘zlar", "faqat teng bog‘lovchilar", "faqat ohang",
            "faqat -u (-yu) yuklamasi"],
           ["Ergashtiruvchi vositalar."],
           41, "Qismlari ergashtiruvchi bog‘lovchilar yoki shunday bog‘lovchi vazifasidagi so‘zlar"),
        ch("Ergashgan qo‘shma gap necha qismdan tashkil topadi?",
           ["doimo ikki qismdan", "doimo uch qismdan", "bir qismdan", "gaplar soniga qarab"],
           ["Bosh gap va ergash gap."],
           42, "doimo ikki qismdan tashkil topadi: 1) bosh gap"),
        ch("Mazmuni izohlanayotgan gap nima deyiladi?",
           ["bosh gap", "ergash gap", "kiritma", "atov gap"],
           ["Bosh gap."],
           42, "Mazmuni izohlanayotgan gap bosh gap"),
        ch("Bosh gap mazmunini izohlayotgan gap nima deyiladi?",
           ["ergash gap", "bosh gap", "sodda gap", "undalma"],
           ["Ergash gap."],
           42, "bosh gap mazmunini izohlayotgan gap ergash gap"),
        ch("Ergashgan qo‘shma gap tuzilishiga ko‘ra nimaga o‘xshaydi?",
           ["so‘z birikmasiga", "uyushiq bo‘laklarga", "undalmaga", "atov gapga"],
           ["Hokim va tobe qismli so‘z birikmasiga."],
           43, "tuzilishiga ko‘ra so‘z birikmalariga o‘xshaydi"),
        ch("«Kamtar bo‘l, chunki kamtarlik insonni kamolotga boshlaydi.» Ergash gap qaysi?",
           ["chunki kamtarlik insonni kamolotga boshlaydi", "Kamtar bo‘l", "ikkalasi ham", "ergash gap yo‘q"],
           ["Sababni bildiruvchi qism."],
           41, "Kamtar bo‘l, chunki kamtarlik insonni kamolotga boshlaydi"),
        ch("«Erta eksang, erta o‘rasan.» Bosh gap qaysi?",
           ["erta o‘rasan", "Erta eksang", "ikkalasi ham", "bosh gap yo‘q"],
           ["Izohlanayotgan qism — «erta o‘rasan»."],
           42, "Erta eksang, erta o‘rasan"),
        ch("Qaysi biri ergash gapni bosh gapga bog‘lovchi vosita EMAS?",
           ["va", "-ki yuklamasi", "deb so‘zi", "nisbiy so‘zlar"],
           ["«va» — teng bog‘lovchi."],
           45, "3) -ki yuklamasi; 4) nisbiy so‘zlar"),
        ch("«Ikkinchi masala ancha jiddiy, shuning uchun u maxsus o‘rganishni talab qiladi.» Vosita qaysi?",
           ["ko‘makchili qurilma", "-ki yuklamasi", "nisbiy so‘z", "deb so‘zi"],
           ["«shuning uchun» — ko‘makchili qurilma."],
           45, "Ikkinchi masala ancha jiddiy, shuning uchun"),
        ch("«Tilagim shuki, tog‘a, ayam bilan ukalarim kishilarga muhtoj bo‘lmasin.» Vosita qaysi?",
           ["-ki yuklamasi", "deb so‘zi", "chunki", "shart mayli"],
           ["«shuki» — -ki yuklamasi."],
           45, "Tilagim shuki, tog‘a, ayam bilan"),
    ],
)

# 8 ─ Ergashtiruvchi bog‘lovchi, ko‘makchili qurilma, deb, shart mayli
lesson(
    "Ergashtiruvchi bog‘lovchi, ko‘makchili qurilma, deb va shart mayli",
    cards=[
        rule("Ergashtiruvchi bog‘lovchilar",
             "**Sabab** (chunki, negaki), **maqsad** (toki), **shart** (agar, agarda, basharti, mabodo). Sabab va maqsad "
             "bog‘lovchisi ergash gap boshida, ergash gap **bosh gapdan keyin**, vergul bilan. Shart bog‘lovchili "
             "ergash gap kesimi **shart maylida**, ergash gap **bosh gapdan oldin** keladi.",
             46, "sabab (chunki, negaki), maqsad (toki), shart (agar, agarda, basharti, mabodo)"),
        rule("Ko‘makchili qurilmalar",
             "Sabab bildiruvchi ergash gaplar bosh gapga **shuning uchun, shu sababli, shu tufayli** orqali bog‘lanadi. "
             "Bu qurilmalar **bosh gap tarkibida** keladi.",
             48, "shuning uchun, shu sababli, shu tufayli singari ko‘makchili qurilmalar vositasida bog‘lanadi"),
        rule("Deb so‘zi",
             "**Deb** maqsad yoki sabab ergash gapini bog‘laydi. Ergash gap kesimi buyruq, shart mayli yoki kelasi "
             "zamonda bo‘lsa — **maqsad**; o‘tgan zamonda bo‘lsa — ko‘proq **sabab** ma’nosi.",
             51, "maqsadini, sababini bildiruvchi ergash gaplar bosh gapga ko‘pincha deb so‘zi"),
        rule("Shart mayli",
             "Ergash gap kesimi shart maylida bo‘lsa, **-sa** qo‘shimchasining o‘zi bog‘lovchi vosita sanaladi. Ergash "
             "gap bosh gap mazmunining **shartini, paytini** bildiradi; vergul bilan ajratiladi.",
             52, "shart mayli qo‘shimchasi ergash gapni bosh gapga bog‘lovchi vosita ham sanaladi"),
    ],
    examples=[
        ex("Ko‘makchili qurilma",
           "«Yozi bilan tinimsiz mehnat qildik, shu sababli mo‘l hosil oldik.»",
           ["«shu sababli» ikkinchi qismda — bosh gapda.", "Birinchi qism sababni bildiradi — ergash gap."],
           "sabab ergash gapi; vosita — shu sababli", 49,
           "Yozi bilan tinimsiz mehnat qildik, shu sababli mo‘l hosil oldik"),
        ex("Deb bilan maqsad",
           "«Ukalarim bezovta bo‘lmasin deb, To‘ng‘ich botir to‘qayning bir chekkasiga qochdi.»",
           ["Ergash gap kesimi buyruq maylida: «bo‘lmasin».", "Demak, «deb» maqsadni bildiradi."],
           "maqsad ergash gapi", 50, "Ukalarim bezovta bo‘lmasin deb"),
    ],
    qs=[
        ch("Qaysi biri sabab bog‘lovchisi?",
           ["chunki", "toki", "agar", "mabodo"],
           ["Chunki, negaki — sabab."],
           46, "sabab (chunki, negaki), maqsad (toki)"),
        ch("«Toki» bog‘lovchisi qanday ma’noni bildiradi?",
           ["maqsad", "sabab", "shart", "zidlik"],
           ["Maqsad."],
           46, "sabab (chunki, negaki), maqsad (toki)"),
        ch("Qaysilar shart bog‘lovchilari?",
           ["agar, agarda, basharti, mabodo", "chunki, negaki", "toki", "shuning uchun, shu sababli"],
           ["Agar, agarda, basharti, mabodo."],
           46, "shart (agar, agarda, basharti, mabodo)"),
        ch("Shart bog‘lovchili ergash gap bosh gapga nisbatan qayerda keladi?",
           ["bosh gapdan oldin", "bosh gapdan keyin", "bosh gap ichida", "alohida gap bo‘lib"],
           ["Bosh gapdan oldin."],
           47, "Bunday ergash gaplar bosh gapdan oldin keladi"),
        ch("Sabab va maqsad bog‘lovchili ergash gap qayerda keladi?",
           ["bosh gapdan so‘ng", "bosh gapdan oldin", "bosh gap ichida", "gap boshida doim"],
           ["Bosh gapdan so‘ng, vergul bilan."],
           46, "ergash gap bosh gapdan so‘ng keladi"),
        ch("Shuning uchun, shu sababli kabi qurilmalar qaysi gap tarkibida keladi?",
           ["bosh gap tarkibida", "ergash gap tarkibida", "ikkalasidan tashqarida", "undalma tarkibida"],
           ["Bosh gap tarkibida."],
           48, "Ular bosh gap tarkibida keladi"),
        ch("Deb so‘zli ergash gap kesimi buyruq maylida yoki kelasi zamonda bo‘lsa, qanday ma’no anglashiladi?",
           ["maqsad", "sabab", "zidlik", "inkor"],
           ["Asosan maqsad."],
           51, "kelasi zamon fe‘llari bilan ifodalanganda, asosan, maqsad"),
        ch("Deb so‘zli ergash gap kesimi o‘tgan zamonda bo‘lsa, qanday ma’no anglashiladi?",
           ["ko‘proq sabab", "faqat maqsad", "shart", "galma-gallik"],
           ["Ko‘proq sabab."],
           51, "o‘tgan zamon fe‘llari bilan ifodalanganda, ko‘proq sabab"),
        ch("Shart mayli bilan bog‘langan ergash gap nimani bildiradi?",
           ["bosh gap mazmunining shartini, paytini", "zidlikni", "inkorni", "o‘xshatishni"],
           ["Shart va payt."],
           52, "yuzaga chiqish yoki chiqmaslik shartini, paytini bildiradi"),
        ch("«Qaldirg‘och pastlab uchsa, yog‘ingarchilik bo‘ladi.» Ergash gapni bosh gapga nima bog‘lagan?",
           ["shart mayli qo‘shimchasi -sa", "deb so‘zi", "-ki yuklamasi", "chunki"],
           ["«uchsa» — shart mayli."],
           53, "Qaldirg‘och pastlab uchsa, yog‘ingarchilik bo‘ladi"),
    ],
)

# 9 ─ Ko‘rsatish olmoshli va nisbiy so‘zli ergashgan qo‘shma gaplar
lesson(
    "Ko‘rsatish olmoshli va nisbiy so‘zli ergashgan qo‘shma gaplar",
    cards=[
        rule("Ko‘rsatish olmoshli bosh gap",
             "Bosh gapdagi **ko‘rsatish olmoshi** (shu, shunday) ma’nosini izohlovchi ergash gap bosh gapga **-ki** "
             "yuklamasi bilan bog‘lanadi. -ki **bosh gap kesimida** bo‘ladi, ergash gap vergul bilan ajratiladi: "
             "«Shuni bilingki, ...».",
             54, "Bosh gap tarkibidagi ko‘rsatish olmoshi ma‘nosini izohlash uchun"),
        rule("Nisbiy so‘zlar",
             "Ergash gapdagi so‘roq olmoshi (**kim, nima, qancha, qanchalik, qanday, qayer**) va bosh gapdagi javob "
             "olmoshi (**shu, o‘sha, shuncha, shunchalik, shunday**) — **nisbiy so‘zlar**. Ergash gap kesimi "
             "**shart maylida**: «Kim harakat qilsa, u baraka topadi».",
             56, "kim, nima, qancha, qanchalik, qanday, qayer kabi so‘roq olmoshlari"),
        rule("Sodda gap bilan ma’nodoshlik",
             "Ko‘rsatish olmoshli ergashgan qo‘shma gapni **sodda gapga** aylantirish mumkin: ergash gap olmosh o‘rniga "
             "qo‘yiladi. «Kim ko‘p o‘qisa, u ko‘p biladi» → «**Ko‘p o‘qigan ko‘p biladi**».",
             58, "Tarkibida ko‘rsatish olmoshi mavjud bo‘lgan ergashgan qo‘shma gaplar"),
    ],
    examples=[
        ex("Sodda gapga aylantiramiz",
           "«Baxtim shuki, seni uchratdim.»",
           ["«shu» olmoshi o‘rniga ergash gapni qo‘yamiz.", "«Baxtim — seni uchratganligim»."],
           "Baxtim — seni uchratganligim", 55, "Baxtim shuki, seni uchratdim"),
        ex("Nisbiy so‘zlar juftligi",
           "«Sen birodaringni qanchalik yaxshi ko‘rsang, Tangri ham seni shunchalik yaxshi ko‘radi.»",
           ["Ergash gapda «qanchalik», bosh gapda «shunchalik».", "Ergash gap kesimi shart maylida: «ko‘rsang»."],
           "qanchalik — shunchalik", 57, "qanchalik yaxshi ko‘rsang, Tangri ham seni shunchalik"),
    ],
    qs=[
        ch("Ko‘rsatish olmoshli bosh gapga ergash gap nima yordamida bog‘lanadi?",
           ["-ki yuklamasi", "deb so‘zi", "chunki", "va"],
           ["-ki yuklamasi."],
           54, "bosh gapga -ki yuklamasi yordamida bog‘lanadi"),
        ch("-ki yuklamasi qaysi gapning kesimi tarkibida bo‘ladi?",
           ["bosh gapning", "ergash gapning", "ikkalasining", "hech birining"],
           ["Bosh gap kesimida."],
           54, "Bu yuklama bosh gap kesimi tarkibida bo‘ladi"),
        ch("«Shunday odamlar borki, ular bilan gaplashib bahra olasan.» Bosh gapdagi ko‘rsatish olmoshi qaysi?",
           ["shunday", "ular", "odamlar", "bilan"],
           ["«Shunday»."],
           54, "Shunday odamlar borki, ular bilan gaplashib"),
        ch("Qaysi juftlik nisbiy so‘zlar?",
           ["kim — o‘sha, qancha — shuncha", "va — hamda", "chunki — shuning uchun", "goh — goh"],
           ["So‘roq olmoshi va unga javob olmoshi."],
           56, "kim, nima, qancha, qanchalik, qanday, qayer kabi so‘roq olmoshlari"),
        ch("Nisbiy so‘zli gapda ergash gap kesimi qanday shaklda bo‘ladi?",
           ["shart maylida", "buyruq maylida", "faqat o‘tgan zamonda", "ot bilan ifodalanadi"],
           ["Shart maylida."],
           56, "Bunda ergash gapning kesimi shart mayli shaklidagi"),
        ch("«Qayerda ish to‘g‘ri yo‘lga qo‘yilgan bo‘lsa, o‘sha yerda rivojlanish bo‘ladi.» Nisbiy so‘zlar qaysi?",
           ["qayerda — o‘sha yerda", "ish — rivojlanish", "to‘g‘ri — bo‘ladi", "yo‘lga — yerda"],
           ["Qayerda — o‘sha yerda."],
           57, "Qayerda ish to‘g‘ri yo‘lga qo‘yilgan bo‘lsa"),
        ch("«Kim ko‘p o‘qisa, u ko‘p biladi» gapining sodda gapdagi ma’nodoshi qaysi?",
           ["Ko‘p o‘qigan ko‘p biladi.", "Kim ko‘p biladi?", "U ko‘p o‘qiydi.", "Ko‘p biladi, ko‘p o‘qiydi."],
           ["«Ko‘p o‘qigan ko‘p biladi»."],
           58, "Ko‘p o‘qigan ko‘p biladi"),
        ch("Qo‘shma gapni sodda gapga aylantirishda ergash gap qayerga qo‘yiladi?",
           ["ko‘rsatish olmoshi o‘rniga", "gap oxiriga", "undalma o‘rniga", "bosh gapdan oldin"],
           ["Bosh gapdagi ko‘rsatish olmoshi o‘rniga."],
           58, "Ergash gapni bosh gap tarkibida tegishli ko‘rsatish olmoshi"),
        ch("«Baxtim shuki, seni uchratdim.» Sodda gap ko‘rinishi qaysi?",
           ["Baxtim — seni uchratganligim.", "Seni uchratdim, baxtim.", "Baxtim shu.", "Uchratdim baxtimni."],
           ["«Baxtim — seni uchratganligim»."],
           55, "Baxtim shuki, seni uchratdim"),
        ch("«Sofdil» so‘zining ma’nosi qaysi?",
           ["ko‘nglida kiri yo‘q, qalbi pok", "yaxshilik tilaydigan", "maqsadida mustahkam turadigan", "qadr-e’tibor"],
           ["Sofdil — qalbi pok."],
           66, "Ko‘nglida kiri yo‘q, dili, qalbi pok, sof"),
    ],
)

sys.exit(finish())
