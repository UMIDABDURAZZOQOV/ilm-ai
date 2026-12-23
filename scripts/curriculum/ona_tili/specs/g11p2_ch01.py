"""Ona tili 11-sinf, 2-qism, I fasl: Talaffuz va imlo me’yorlari (PDF 3–25)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p2", 1, "Talaffuz va imlo me’yorlari", "grade11/g11p2-ch01-talaffuz-imlo.json", first=1)

# 1 ─ Talaffuz va imlo: unli va undoshlar
lesson(
    "Talaffuz va imlo: nutqda o‘zgaruvchi tovushlar",
    cards=[
        rule("Ikki xil o‘zgarish",
             "Tovush o‘zgarishiga uchraydi: 1) **o‘zlashma so‘zlar** (*kitob* [kitop], *vaqt* [vaxt]) — bu **yozuvda "
             "aks etmaydi**; 2) **qo‘shimcha olgan** o‘z so‘zlar — ba’zan aks etadi (*yosh — yasha*), ba’zan yo‘q "
             "(*bog‘ga*, *boribdi*). O‘z so‘z **asos holatida** o‘zgarmaydi.",
             4, "Nutqda ikki xil so‘z tovush o‘zgarishiga uchrashi mumkin"),
        rule("Unlilar",
             "Og‘zaki nutqda ayrim unli **boshqacha aytiladi**: *kompyuter* [kampyuter], *mobil* [mabil]. Ba’zi unli "
             "aytilganidek **yozilmaydi**: [boho] — **baho**, [partret] — **portret**. Lekin *vahshiy, falokat, ravshan* "
             "so‘zlarini buzib aytish xato.",
             7, "Og‘zaki nutqda ayrim unli harflar yozilganidan boshqacha talaffuz"),
        rule("Undoshlar",
             "Hamma so‘z aytilganidek yozilsa, **imloni tartibga solib bo‘lmas** edi. [masxaravoz], [shamba], [pedagok] "
             "deb aytish noto‘g‘ri emas, lekin yozuvda **masxaraboz, shanba, pedagog**.",
             11, "Adabiy tilda barcha so‘zlar aytilganidek yozilsa edi"),
        rule("Lug‘atga tayanish",
             "Talaffuz yoki imloda ikkilanilsa — **talaffuz lug‘ati** va **imlo lug‘ati**ga qarash kerak.",
             8, "Og‘zaki va yozma nutqdagi bunday muammolarga duch kelganda"),
    ],
    examples=[
        ex("Yozuvda aks etmaydigan o‘zgarish",
           "[futbol] so‘zi [fudbol] deb aytiladi. Qanday yoziladi?",
           ["O‘zlashma so‘z asosidagi o‘zgarish.", "Yozuvda aks ettirilmaydi."],
           "futbol", 4, "Bu tovush o‘zgarishi o‘zbek tili imlo qoidalariga ko‘ra yozuvda aks ettirilmaydi"),
        ex("Unli imlosi",
           "[partret] deb aytiladigan so‘z qanday yoziladi?",
           ["Unli aytilganidek yozilmaydi.", "Imloda o."],
           "portret", 8, "partret (talaffuzda)"),
    ],
    qs=[
        ch("Qaysi so‘zlar tovush o‘zgarishiga uchraydi?",
           ["o‘zlashma so‘zlar va qo‘shimcha olgan o‘z so‘zlar", "faqat sonlar", "faqat olmoshlar", "hech qaysi"],
           ["Ikki xil so‘z."],
           4, "Nutqda ikki xil so‘z tovush o‘zgarishiga uchrashi mumkin"),
        ch("[kitop], [vaxt] kabi talaffuz yozuvda aks etadimi?",
           ["yo‘q", "ha", "faqat she’rda", "faqat lug‘atda"],
           ["Aks ettirilmaydi."],
           4, "Bu tovush o‘zgarishi o‘zbek tili imlo qoidalariga ko‘ra yozuvda aks ettirilmaydi"),
        ch("O‘z qatlam so‘zlarining asos holatida tovush o‘zgarishi bo‘ladimi?",
           ["yo‘q", "ha, doim", "faqat oxirida", "faqat boshida"],
           ["Yuz bermaydi."],
           4, "O‘z qatlam so‘zlarining asos holatida tovush o‘zgarishi yuz bermaydi"),
        ch("Adabiy tilda qaysi nutq me’yorlari farqlanadi?",
           ["og‘zaki va yozma", "ichki va tashqi", "katta va kichik", "eski va yangi"],
           ["Og‘zaki va yozma."],
           7, "Adabiy tilning og‘zaki nutq va yozma nutq me‘yorlari farqlanadi"),
        ch("[boho] deb aytiladigan so‘z qanday yoziladi?",
           ["baho", "boho", "bahо", "bohа"],
           ["baho."],
           8, "boho (talaffuzda)"),
        ch("Qaysi talaffuz noto‘g‘ri hisoblanadi?",
           ["ravshan so‘zini [rovshan] deyish", "kompyuter so‘zini [kampyuter] deyish",
            "shanba so‘zini [shamba] deyish", "kitob so‘zini [kitop] deyish"],
           ["ravshanni buzish xato."],
           8, "Ammo vahshiy, falokat, ravshan so‘zlarini"),
        ch("Talaffuz yoki imloda ikkilanilsa nimaga asoslanish kerak?",
           ["talaffuz va imlo lug‘atlariga", "do‘stlar fikriga", "ijtimoiy tarmoqqa", "taxminga"],
           ["Lug‘atlarga."],
           8, "Og‘zaki va yozma nutqdagi bunday muammolarga duch kelganda"),
        ch("Hamma so‘z aytilganidek yozilsa nima bo‘lardi?",
           ["imloni tartibga solib bo‘lmas, savodsizlik kuchayardi", "imlo osonlashardi", "hech narsa",
            "nutq boyirdi"],
           ["Savodsizlik."],
           11, "bir so‘zning o‘zini ham turlicha yozishga to‘g‘ri kelar"),
        ch("[shamba] deb aytish noto‘g‘rimi?",
           ["yo‘q, talaffuz noto‘g‘ri emas, lekin «shanba» yoziladi", "ha, taqiqlangan", "ha, va shunday yoziladi",
            "faqat sheva"],
           ["Talaffuz normal, imlo — shanba."],
           11, "Bu talaffuz, albatta, noto‘g‘ri emas"),
        ch("Qaysi so‘z to‘g‘ri yozilgan?",
           ["pedagog", "pedagok", "pedogog", "pedagogk"],
           ["pedagog."],
           11, "Ammo imloda so‘zlardagi bu undoshlarning qanday"),
    ],
)

# 2 ─ Urg‘u; qo‘shib va ajratib yozish
lesson(
    "Urg‘u talaffuzi; qo‘shma so‘zlar imlosi",
    cards=[
        rule("So‘z urg‘usi",
             "Bo‘g‘inning **kuchliroq** aytilishi. Urg‘uga rioya qilish — **madaniy nutq** belgisi; o‘zlashma so‘z urg‘usini "
             "o‘zbek tiliga moslashtirish — **me’yor**.",
             18, "So‘z urg‘usi so‘z tarkibidagi unli va undosh tovushdan iborat bo‘g‘inning kuchliroq aytilishidir"),
        rule("Urg‘u ko‘chishi",
             "O‘zlashma so‘zga **urg‘u oladigan** o‘zbekcha qo‘shimcha qo‘shilsa, urg‘u ko‘chadi: *diréktor — direktorní*, "
             "*métod — metodgá*. Yuklamalar **-chi, -mi, -ku, -dir, -gina, -da, -oq** urg‘u olmaydi.",
             17, "urg‘u oladigan o‘zbekcha qo‘shimcha qo‘shilganda, urg‘uning joyi o‘zgaradi"),
        rule("Qo‘shib yoki ajratib",
             "Qo‘shma so‘zda **urg‘u bitta** bo‘lsa — **qo‘shib**: *olibsotar, uchburchak*. Har qismda **alohida urg‘u** "
             "bo‘lsa — **ajratib**: *boshdan oyoq, olib kelmoq, xarid qilmoq*. To‘liq qo‘shma so‘zga aylangan — qo‘shib "
             "(*so‘zboshi*), aylanayotgani — ajratib (*temir yo‘l*).",
             20, "Chunki bunday qo‘shma so‘zda so‘z urg‘usi bitta bo‘ladi"),
        card("Ikki xil yozilishi mumkin",
             "Ba’zi so‘zlar ikki xil yoziladi: *beshikto‘y — beshik to‘yi*; juft so‘zlar: *katta-kichik — katta-yu kichik*.",
             21, "Juft so‘zlar ham ikki xil yoziladi: katta-kichik"),
    ],
    examples=[
        ex("Urg‘u ko‘chishi",
           "métod + -ga — urg‘u qayerga tushadi?",
           ["-ga urg‘u oladigan qo‘shimcha.", "Urg‘u qo‘shimchaga ko‘chadi."],
           "metodgá", 17, "métod – metodgá"),
        ex("Qo‘shib yoki ajratib",
           "«uch burchak» yoki «uchburchak»?",
           ["Qo‘shma so‘zda urg‘u bitta.", "Demak, qo‘shib yoziladi."],
           "uchburchak", 20, "1) qo‘shib yoziladigan qo‘shma so‘zlar: olibsotar, uchburchak"),
    ],
    qs=[
        ch("So‘z urg‘usi nima?",
           ["bo‘g‘inning kuchliroq aytilishi", "so‘zning uzun yozilishi", "katta harf", "tinish belgisi"],
           ["Kuchliroq aytilish."],
           18, "bo‘g‘inning kuchliroq aytilishidir"),
        ch("O‘zlashma so‘z urg‘usini o‘zbek tiliga moslashtirish qanday baholanadi?",
           ["nutqiy me’yor", "xato", "sheva", "taqiqlangan"],
           ["Me’yor."],
           18, "O‘zlashma so‘zlardagi urg‘uni o‘zbek tiliga moslashtirib talaffuz qilish nutqiy me‘yor hisoblanadi"),
        ch("diréktor + -ni da urg‘u qayerga tushadi?",
           ["qo‘shimchaga: direktorní", "di- ga", "-rek- ga", "urg‘u yo‘qoladi"],
           ["Qo‘shimchaga ko‘chadi."],
           17, "diréktor – direktorní"),
        ch("Qaysi qo‘shimchalar urg‘u olmaydi?",
           ["-chi, -mi, -ku, -gina yuklamalari", "-ni, -ga", "-lar", "-dan"],
           ["Yuklamalar."],
           17, "Qo‘shimcha ko‘rinishidagi -chi, -mi, -ku, -dir, -gina, -da, -oq(-yoq) yuklamalari urg‘u olmaydi"),
        ch("Urg‘uga rioya qilib gapirish nimaning belgisi?",
           ["madaniy nutqning", "shevaning", "tezlikning", "xatoning"],
           ["Madaniy nutq."],
           17, "So‘zlarni urg‘usiga rioya qilib talaffuz qilish"),
        ch("Qo‘shma so‘z qachon qo‘shib yoziladi?",
           ["urg‘usi bitta bo‘lsa", "har qismida urg‘u bo‘lsa", "har doim", "hech qachon"],
           ["Bitta urg‘u."],
           20, "Chunki bunday qo‘shma so‘zda so‘z urg‘usi bitta bo‘ladi"),
        ch("Qaysi so‘z qo‘shib yoziladi?",
           ["olibsotar", "olib kelmoq", "xarid qilmoq", "boshdan oyoq"],
           ["Bitta urg‘u."],
           20, "1) qo‘shib yoziladigan qo‘shma so‘zlar: olibsotar, uchburchak"),
        ch("Qaysi birikma ajratib yoziladi?",
           ["xarid qilmoq", "uchburchak", "so‘zboshi", "olibsotar"],
           ["Har qismda urg‘u."],
           20, "O‘zbekiston Respublikasi, boshdan oyoq, olib kelmoq, xarid qilmoq"),
        ch("Qaysi to‘g‘ri yozilgan?",
           ["temir yo‘l", "temiryo‘l", "temir-yo‘l", "temiryul"],
           ["Qo‘shma so‘zga aylanayotgani — ajratib."],
           20, "so‘zboshi, temir yo‘l, osma ko‘prik"),
        ch("Qaysi juft so‘z yozilishi to‘g‘ri?",
           ["katta-yu kichik", "katta-yu-kichik", "kattayu kichik", "katta yu kichik"],
           ["-yu chiziqcha bilan, keyin ajratib."],
           21, "Juft so‘zlar ham ikki xil yoziladi: katta-kichik"),
    ],
)

sys.exit(finish())
