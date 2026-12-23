"""3-sinf, 3-qism: 11–20-mavzulardagi otlarning shakli va yasalishi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p3", 3, "Otlarning imlosi, ko‘pligi va yasalishi",
      "grade3/g3p3-ch03-otlarning-kopligi-va-yasalishi.json", first=11)


def practice(title, definition, activity, example, questions):
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=[ch(prompt, options, [solution], page, quote)
               for prompt, options, solution, page, quote in questions])


NOM = "Hayvon va parrandalarga qo‘yilgan nomlar bosh harf bilan yoziladi"
BIRLIK = "Otlar birlik (o‘quvchi, kitob) va ko‘plik (o‘quvchilar, kitoblar) shaklida qo‘llanadi"
TURLAR = "Birlik va ko‘plikdagi otlarni guruhlarga ajratib yozing"
OT_YASASH = "Ot yasovchi qo‘shimchali so‘zlarning asos va qo‘shimchalarini"
QOSHISH = "ot yasovchi qo‘shimchalarini qo‘shib so‘z hosil qiling"
TEST = "o‘zingiz mustaqil mavzuga oid uchta test tuzib yozing"

practice(
    "Hayvon va parranda nomlari: umumiy nom va atab qo‘yilgan nom",
    ("Bosh harf", "Hayvon yoki parrandaga atab qo‘yilgan nom bosh harf bilan yoziladi. Hayvon turining nomi gap o‘rtasida kichik harf bilan yoziladi.", 33, NOM),
    ("Ot va harakat", "Hayvonning nomi uning qanday ovoz chiqarishi bilan bir xil vazifada emas. Nom ot bo‘ladi, ovoz chiqarish harakati fe’l bilan ifodalanadi.", 34, "uy hayvonlarining ovoziga taqlid qiling"),
    ("Tur va nomni ajratish", "«Hovlida Mushukvoy ismli mushuk bor» gapida ikki otning farqini izohlang.",
     ["Mushuk — hayvon turi.", "Mushukvoy — muayyan mushukka atab qo‘yilgan nom."],
     "Mushukvoy bosh harf, mushuk kichik harf bilan yoziladi.", 37, "Mushukvoy qochib ketdi"),
    [
        ("Qaysi yozuvda hayvonga atab qo‘yilgan nom to‘g‘ri yozilgan?", ["mushuk Mushukvoy", "mushuk mushukvoy", "Mushuk mushukvoy"], "Atab qo‘yilgan nom Mushukvoy bosh harf bilan yoziladi.", 33, NOM),
        ("«Itlar vovullab ketdi» gapida hayvonni bildirgan ot qaysi?", ["itlar", "vovullab", "ketdi"], "Itlar — nimalar? savoliga javob.", 36, "Itlar vovullab ketdi"),
        ("«Otlar gijinglab ketdi» gapida hayvon nomi qaysi?", ["otlar", "gijinglab", "ketdi"], "Otlar hayvon nomining ko‘plik shakli.", 36, "Otlar gijinglab ketdi"),
        ("«Ayiq do‘stlariga maqtandi» gapida qaysi so‘z hayvon nomi?", ["ayiq", "do‘stlariga", "maqtandi"], "Ayiq — hayvon nomini bildirgan ot.", 32, "Ayiq do‘stlariga maqtandi"),
        ("«Qushimizga bulbula deb nom qo‘ydik» gapidagi nomni to‘g‘ri yozing.", ["Bulbula", "bulbula", "bulBula"], "Qushga atab qo‘yilgan Bulbula nomi bosh harfdan boshlanadi.", 33, NOM),
    ],
)

practice(
    "Birlik va ko‘plikdagi otlarni matndan ajratish",
    ("So‘roqlar", "Kim? va nima? birlikdagi otlarga, kimlar? va nimalar? ko‘plikdagi otlarga beriladi.", 47, BIRLIK),
    ("Matn bilan ishlash", "Matndan har bir otni toping. Birlikdagi va ko‘plikdagi otlarni ikki guruhga yozing; -lar ko‘plik shaklini ko‘rsatishini tekshiring.", 43, TURLAR),
    ("Ikki otni solishtiring", "«Qushlar qanday inlarda yashaydilar?» gapidagi otlarga savol bering.",
     ["Nimalar yashaydilar? Qushlar.", "Qayerda yashaydilar? Inlarda. Inlar ham ko‘plikda."],
     "qushlar va inlarda — ko‘plikdagi otlar", 42, "Qushlar qanday inlarda yashaydilar"),
    [
        ("«Askarlar doim Vatan xizmatidalar» gapida ko‘plikdagi ot qaysi?", ["askarlar", "Vatan", "doim"], "Askarlar kimlar? so‘rog‘iga javob beradi.", 40, "Askarlar doim Vatan xizmatidalar"),
        ("«Baliqchi qush uchib yuribdi» gapida «qush» birlikdami yoki ko‘plikda?", ["birlikda", "ko‘plikda", "sonni bildirgan so‘z"], "Qush bir hayvonni bildiradi.", 42, "Baliqchi qush uchib yurib"),
        ("«Inlarda»ning ko‘plik qo‘shimchasini toping.", ["-lar", "-da", "-larda bir butun ko‘plik qo‘shimchasi"], "In + -lar + -da: -lar ko‘plik, -da o‘rin ma’nosini bildiradi.", 42, "Qushlar qanday inlarda yashaydilar"),
        ("«Askar» va «askarlar» juftligida qaysi so‘zga kimlar? deb so‘raladi?", ["askarlar", "askar", "ikkalasi"], "Askarlar ko‘plik shaklida.", 40, "Kim? Kimlar? Nima? Nimalar?"),
        ("Qaysi qatorda ikkala ot ham birlikda?", ["o‘quvchi, kitob", "o‘quvchi, kitoblar", "o‘quvchilar, kitob"], "O‘quvchi va kitob birlik shaklida.", 47, BIRLIK),
    ],
)

practice(
    "Birlikdagi otni ko‘plikka aylantirish",
    ("-lar qo‘shimchasi", "Otni ko‘plik shakliga o‘tkazish uchun -lar qo‘shiladi: uy — uylar, o‘quvchi — o‘quvchilar.", 47, BIRLIK),
    ("Gapda yangi shakl", "Otni ko‘plikka aylantirgach, gapni yana o‘qing. Gap ko‘p shaxs yoki narsa haqida bo‘lishiga e’tibor bering.", 44, "Shu otlarni qatnashtirib, gaplar tuzing"),
    ("So‘zni gapda o‘zgartirish", "«Qush janubga uchdi» gapini ko‘p qush haqida yozing.",
     ["Qush so‘ziga -lar qo‘shamiz.", "Ko‘plikdagi otga nimalar? deb so‘raymiz."],
     "Qushlar janubga uchdi.", 45, "janubga uchib ketdilar"),
    [
        ("«O‘quvchi»ning ko‘plik shakli qaysi?", ["o‘quvchilar", "o‘quvchiga", "o‘quvchidan"], "O‘quvchi so‘ziga -lar qo‘shilgan.", 47, BIRLIK),
        ("«Kitoblar» so‘ziga qaysi so‘roq beriladi?", ["nimalar?", "kimlar?", "nima qildi?"], "Kitob narsa nomi, kitoblar uning ko‘plik shakli.", 47, BIRLIK),
        ("«Uy» so‘zini ko‘plikda yozing.", ["uylar", "uyda", "uyga"], "Uy + -lar.", 44, "uy so‘ziga 3-4 ta gap"),
        ("«… sayohatga chiqdilar» gapini ko‘plikdagi ot bilan to‘ldiring.", ["O‘quvchilar", "O‘quvchiga", "O‘quvchida"], "Kimlar sayohatga chiqdilar? O‘quvchilar.", 45, "sayohatga chiqdilar"),
        ("«O‘quvchilar»ning birlik shakli qaysi?", ["o‘quvchi", "o‘quvchilarni", "o‘quvchilarimiz"], "Birlik shaklida -lar qo‘shimchasi bo‘lmaydi.", 47, BIRLIK),
    ],
)

practice(
    "Ot yasovchi qo‘shimchalar: shaxs va joy otlari",
    ("Yasama ot", "Asosga ot yasovchi qo‘shimcha qo‘shilsa, yangi ot yasaladi. Paxtakor — shaxs, o‘tloq — joy nomini bildiradi.", 53, "Paxtakor dalada oppoq, lo‘ppi bo‘lib ochilgan paxtalarga"),
    ("Qo‘shimchani vazifasi bilan belgilang", "Yasama otning asosini ajrating. Shaxs otiga kim? deb, joy otiga nima? deb so‘rash mumkin.", 49, OT_YASASH),
    ("Ikki ma’no", "«Kasbdosh» va «o‘tloq» so‘zlarining tarkibini yozing.",
     ["Kasb + -dosh — bir kasbdagi shaxs.", "O‘t + -loq — o‘t o‘sadigan joy."],
     "kasbdosh — shaxs oti, o‘tloq — joy oti", 51, "O‘rin-joy ma‘nosini bildirgan otni belgilang"),
    [
        ("«Paxtakor» so‘zining ot yasovchisi qaysi?", ["-kor", "-ga", "-lar"], "Paxta + -kor — paxta yetishtirish bilan shug‘ullanuvchi kishi.", 53, "Paxtakor dalada oppoq"),
        ("Qaysi yasama ot joyni bildiradi?", ["o‘tloq", "sirdosh", "paxtakor"], "O‘tloq — o‘t o‘sadigan joy.", 51, "O‘rin-joy ma‘nosini bildirgan otni belgilang"),
        ("«Kasbdosh» so‘zining asosi qaysi?", ["kasb", "kasbd", "dosh"], "-dosh qo‘shimchasi kasb asosiga qo‘shilgan.", 49, "Vatandosh, zamondosh, sirdosh, kasbdosh, suhbatdosh"),
        ("«Suhbatdosh» qaysi savolga javob beradi?", ["kim?", "qanaqa?", "nechta?"], "Suhbatdosh — birga suhbatlashadigan kishi.", 49, "Vatandosh, zamondosh, sirdosh, kasbdosh, suhbatdosh"),
        ("«Shifokor bemorni davoladi» gapida yasama shaxs oti qaysi?", ["shifokor", "bemorni", "davoladi"], "Shifo + -kor kishi nomini bildiradi.", 50, "Insonlarni davolaydi"),
    ],
)

practice(
    "Ot yasovchi qo‘shimchalar: yasama otlar bilan kichik matn",
    ("Mos yasovchini tanlang", "-chi shaxs oti, -zor joy oti yasashi mumkin. Tanlov yangi so‘zning ma’nosiga mos bo‘lsin.", 56, QOSHISH),
    ("Hikoya rejasini tuzing", "Avval joy va qahramonni tanlang. Voqealarni tartib bilan yozing va o‘zingiz ishlatgan yasama otlarni belgilang.", 54, "Ular asosida matn tuzing. Matnga sarlavha qo‘ying"),
    ("Ikki yasama ot", "«Qo‘shiq» va «gul» asoslaridan yasama otlar yasab, bitta gap tuzing.",
     ["Qo‘shiq + -chi shaxsni bildiradi.", "Gul + -zor joyni bildiradi."], "Qo‘shiqchi gulzor yonida kuyladi.",
     56, "ot yasovchi qo‘shimchalarini qo‘shib so‘z hosil qiling"),
    [
        ("«Temir» asosidan qaysi shaxs oti yasaladi?", ["temirchi", "temirga", "temirlar"], "Temirchi — temir bilan ishlovchi kishi.", 56, QOSHISH),
        ("«Gulzor»dagi yasovchi qaysi?", ["-zor", "-ni", "-dan"], "Gul + -zor — gul o‘sadigan joy.", 56, QOSHISH),
        ("Qaysi gapda yasama shaxs va joy oti bor?", ["Qo‘shiqchi gulzor yonida kuyladi.", "Qo‘shiq baland eshitildi.", "Gullar ochildi."], "Qo‘shiqchi shaxsni, gulzor joyni bildiradi.", 56, QOSHISH),
        ("Ikki gapli hikoyaga qaysi davom mos? «Temirchi eshik yasadi. …»", ["U eshikni ustaxonada bo‘yadi.", "Baliqlar suvda yashaydi.", "Men kecha qalam sotib oldim."], "Birinchi davom temirchi va eshik haqidagi voqeani saqlaydi.", 54, "Berilgan rasmlarni ketma-ketlikda joylashtiring"),
        ("Matn yozilgach, qaysi qismlarni belgilash topshirilgan?", ["ot yasovchi qo‘shimchalarni", "faqat gap boshidagi harflarni", "faqat barcha unlilarni"], "Mashqda yasalgan otlarning qo‘shimchalari belgilanadi.", 54, "So‘zlardagi ot yasovchi qo‘shimchalarni tegishlicha belgilang"),
    ],
)

practice(
    "Yasama otlarning imlosi va qo‘shimchani tanish",
    ("Asos va yasovchini birga yozing", "Ot yasovchi qo‘shimcha asosga qo‘shib yoziladi. Masalan, navbat + -chi — navbatchi, teng + -dosh — tengdosh.", 59, "navbatchi, tengdosh, baxtli"),
    ("O‘zingiz test tuzing", "Asosi bir xil uchta shakl yozing. Qaysi birida yangi ot yasalganini so‘raydigan savol tuzing va javobini izohlang.", 59, TEST),
    ("Bir asos, ikki vazifa", "«Gulchi» va «gulga» shakllarini solishtiring.",
     ["-chi gul bilan shug‘ullanadigan shaxs nomini yasaydi.", "-ga gul so‘zini gapga bog‘laydi."], "Gulchi — yasama ot. Gulga — otning bog‘langan shakli.",
     61, "Ot yasovchi qo‘shimchalar"),
    [
        ("Qaysi so‘z qo‘shib yoziladi?", ["navbatchi", "navbat chi", "navbat-chi"], "Yangi ot yasagan -chi asosga qo‘shib yoziladi.", 59, "navbatchi, tengdosh, baxtli"),
        ("«Tengdosh» tarkibi qaysi?", ["teng + -dosh", "tengd + -osh", "ten + -gdosh"], "Teng asosiga -dosh qo‘shilib shaxs oti yasalgan.", 59, "navbatchi, tengdosh, baxtli"),
        ("Qaysi qatorda birinchi qo‘shimcha ot yasovchi, ikkinchisi bog‘lovchi?", ["-dosh, -ga", "-ga, -dosh", "-ga, -ning"], "-dosh yangi ot yasaydi, -ga so‘zni gapda bog‘laydi.", 61, "Ot yasovchi qo‘shimchalar"),
        ("Qaysi so‘z -kor bilan yasalgan ot?", ["binokor", "binosi", "binoda"], "Bino + -kor — imorat quruvchi shaxs.", 58, "ot yasovchi qo‘shimchalardir"),
        ("«Gul, gulga, gulchi» qatorida yasama ot qaysi?", ["gulchi", "gul", "gulga"], "-chi yangi shaxs oti yasaydi, -ga esa so‘zni bog‘laydi.", 61, "So‘zlarni o‘zaro bog‘lovchi qo‘shimchalar"),
    ],
)

sys.exit(finish())
