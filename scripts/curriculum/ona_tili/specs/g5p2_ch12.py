"""5-sinf, 2-qism. Orzular sari dadil qadamlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 12, "Orzular sari dadil qadamlar",
      "grade5/g5p2-ch12-orzular-rejasi.json", first=56)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Hikmat va iboralar bilan maqsadni ifodalash",
    ("Ibora ma’nosi", "“Temirni qizig‘ida bosmoq” ishni ayni vaqtida qilishni anglatadi. Ibora yaxlit ma’noda tushuniladi.", 93, "temirni qizig‘ida bosmoq"),
    ("Hikmatdan amalga", "Maqsadingizni yozing. Unga erishishda diqqat, intizom va harakat qanday yordam berishini uch gapda izohlang.", 92, "diqqat, intizom va harakat"),
    ("Ikki bosqich", "“Bel bog‘lamoq” va “uddasidan chiqmoq” bilan voqea tuzing.", ["Avval qarorni ayting.","Keyin natijani bildiring."], "Tanlovga tayyorlanishga bel bog‘ladim. Mashqlarni bajarishning uddasidan chiqdim.", 93, "bel bog‘lamoq"),
    [
        ("Imkonni boy bermay darhol ish boshlashga mos ibora qaysi?", ["Temirni qizig‘ida bosmoq","Ko‘z yummoq","Hafsalasi pir bo‘lmoq"], "Bunda ish o‘z vaqtida bajariladi.", 93, "temirni qizig‘ida bosmoq"),
        ("“Uddasidan chiqdi” qanday ma’no beradi?", ["Epladi","Kechiktirdi","Unutdi"], "Ish muvaffaqiyatli bajarilgan.", 93, "bel bog‘lamoq"),
        ("“Ishi o‘ngidan keldi” nimani anglatadi?", ["Muvaffaqiyatga erishdi.","Yo‘ldan qaytdi.","O‘ngga burildi."], "Birikma yaxshi natijani bildiradi.", 93, "bel bog‘lamoq"),
        ("“Har kuni belgilangan vaqtda mashq qilaman” qaysi jihatni ko‘rsatadi?", ["Intizomni","Ikkilanishni","Beparvolikni"], "Jadvalga muntazam amal qilinmoqda.", 92, "diqqat, intizom va harakat"),
        ("“Orzuni ro‘yobga chiqarmoq”ni boshqa so‘z bilan ifodalang.", ["Amalga oshirmoq","Yoddan chiqarmoq","Keyinga surmoq"], "Orzu haqiqatga aylanadi.", 93, "bel bog‘lamoq"),
    ])

practice(
    "Yondaftar yordamida kunni rejalash",
    ("Xabar va tavsiya", "“Rejamni yozaman” so‘zlovchining odatini bildiradi. “Rejangizni yozing” o‘quvchiga maslahat beradi.", 94, "Har kecha uyqudan oldin"),
    ("Sabab va natija", "Muallif ishlarini rejalab, vaqtini unumli sarflagan va o‘ziga ishonchi ortgan. O‘z kuningizdan ikkita misol yozing.", 95, "O‘zimga ishonchim ortdi"),
    ("Chala qolgan vazifa", "Bugungi uch ishdan ikkitasini bitirdingiz. Endi nima qilasiz?", ["Bajarilgan ikkitasini belgilang.","Qolganiga yangi vaqt ajrating."], "Uchinchi vazifani keyingi kun rejasiga kiritaman.", 94, "Har kecha uyqudan oldin"),
    [
        ("Muallif ertangi ishlarni qachon yozadi?", ["Uyqudan oldin","Tushlik payti","Dars o‘rtasida"], "Kechqurun keyingi kunni rejalaydi.", 94, "Har kecha uyqudan oldin"),
        ("Qaysi gap tavsiya?", ["Ishlarni yozib boring.","Men yozdim.","U yozgan edi."], "“Boring” tinglovchiga yo‘nalgan.", 94, "Har kecha uyqudan oldin"),
        ("Muallifga ko‘ra esda saqlashga nima yordam beradi?", ["Ma’lumotni yozish","Daftarni bezash","Varaqni sanash"], "Yozish paytida ma’lumot xotirada qoladi.", 96, "xotirani mustahkamlaydi"),
        ("Matnda qaysi natija aytilgan?", ["Ishonch ortdi.","Qiziqish yo‘qoldi.","Bo‘sh vaqt qolmadi."], "Muallif ish unumidan mamnun.", 95, "O‘zimga ishonchim ortdi"),
        ("Chala qolgan ish qayerga yoziladi?", ["Keyingi kun rejasiga","Bajarilganlar qatoriga","Muqovaga"], "Tugallanmagan ishga yangi vaqt kerak.", 94, "Har kecha uyqudan oldin"),
    ])

practice(
    "Orzu ro‘yxati va imkoniyatlar",
    ("Gapni kengaytirish", "Ikkinchi darajali bo‘laklar asosiy fikrni aniqlaydi. “Kitob o‘qiyman”ga “qachon?” so‘rog‘i orqali “har kuni”ni qo‘shing.", 98, "Ikkinchi darajali bo‘laklar"),
    ("Dastlabki ikki qadam", "Yondaftarga uch orzu yozing. Eng muhimini tanlang. Bir ustunga mavjud imkoniyatni, ikkinchisiga yana nima zarurligini yozing.", 97, "Orzularingiz ro‘yxatini"),
    ("Kitobxonlik", "Tanlovga qanday tayyorlanish mumkin?", ["Bor manbani belgilang.","Kerakli manbani ham yozing."], "Uyda hikoyalar bor. Yana kutubxonadan qissalar topishim kerak.", 99, "eng muhim orzungizga"),
    [
        ("Loyiha nimadan boshlanadi?", ["Orzular ro‘yxatidan","Yakuniy nutqdan","Taqrizdan"], "Birinchi qadam istaklarni yozish.", 97, "Orzularingiz ro‘yxatini"),
        ("“Uyda kitoblarim bor” qaysi ustunga kiradi?", ["Mavjud imkoniyat","Kutilayotgan imkoniyat","Erishilgan g‘alaba"], "Kitoblardan hozir foydalanish mumkin.", 99, "eng muhim orzungizga"),
        ("“Qiziqarli kitob”da sifatning so‘rog‘i qaysi?", ["Qanday?","Kimga?","Qachon?"], "Kitobning belgisi so‘ralmoqda.", 98, "Ikkinchi darajali bo‘laklar"),
        ("“Bugun orzum amalga oshdi”da vaqtni bildirgan so‘zni yozing.", "bugun", "Qachon amalga oshdi degan savol beriladi.", 98, "Ikkinchi darajali bo‘laklar"),
        ("“Akamning rejasi”da birinchi so‘z qaysi so‘roqqa javob?", ["Kimning?","Kimni?","Nimadan?"], "Reja egasi so‘ralmoqda.", 98, "Ikkinchi darajali bo‘laklar"),
    ])

practice(
    "Bola Alisherning majlisdagi odobi",
    ("Qahramonni kuzatish", "Alisher majlisni odob bilan kuzatdi. G‘azal o‘qish oldidan otasiga qarashi ham uning hurmatini ko‘rsatadi.", 100, "majlisni odob ila kuzatar"),
    ("Rollar bo‘yicha", "Mirsaid jiyanidan g‘azal so‘raydi. G‘iyosiddin o‘g‘lini rag‘batlantiradi. Taklif, ruxsat va ijroni uch kishi bo‘lib ifodalang.", 101, "tog‘asi shoir Mirsaid"),
    ("Bugungi shakl", "“Otni yaxshi ko‘rarmisen?”ni hozirgi tilda ayting.", ["Ot va harakat ma’nosini saqlang.","Savol shaklini yangilang."], "Otni yaxshi ko‘rasanmi?", 102, "Otni yaxshi ko‘rarmisen"),
    [
        ("Alisherdan g‘azal so‘ragan tog‘asi kim?", "Mirsaid", "Shoir jiyanini she’r o‘qishga undaydi.", 101, "tog‘asi shoir Mirsaid"),
        ("G‘iyosiddin nima qildi?", ["O‘qishga undadi.","Majlisdan chiqdi.","O‘qishni taqiqladi."], "U o‘g‘liga ixlos bilan o‘qishni aytdi.", 101, "tog‘asi shoir Mirsaid"),
        ("Majlisni odob bilan kuzatish qaysi fazilatga dalil?", ["Hurmatga","Shoshqaloqlikka","Befarqlikka"], "Bola kattalar davrasida odob saqlagan.", 100, "majlisni odob ila kuzatar"),
        ("“Ne deysiz?”dagi “ne”ning bugungi muqobili nima?", "nima", "Fikr so‘ralmoqda.", 102, "Otni yaxshi ko‘rarmisen"),
        ("“Quloq solurdi”ni hozirgi adabiy shaklga keltiring.", ["Quloq solardi","Quloq solaman","Quloq soling"], "O‘tgan zamon va uchinchi shaxs saqlanadi.", 102, "Otni yaxshi ko‘rarmisen"),
    ])

practice(
    "Dalil, maqol va oilaviy maslahat",
    ("Reja va tavsiya", "Rejada nima va qachon bajarilishi ko‘rsatiladi. Tavsiya esa ishni qanday yaxshilashni bildiradi.", 103, "orzungiz sari olib boruvchi"),
    ("Uchinchi va to‘rtinchi qadam", "Oilangiz bilan maqsad sari reja tuzing. Yaqinlaringizdan besh tavsiya so‘rab, har birini yondaftarga yozing.", 105, "foydali boladigan 5 ta"),
    ("Fikrni dalillang", "“Alisher otasini hurmat qilgan” fikriga misol toping.", ["G‘azal o‘qishdan oldingi holatni eslang.","Qarashning ma’nosini oching."], "Alisher otasiga ruxsat so‘ragandek qaragan.", 104, "Alisher otasiga qanday"),
    [
        ("Qaysi reja aniq?", ["Har kuni yarim soat o‘qiyman.","Kitob yaxshi.","Balki o‘qirman."], "Amal va vaqt belgilangan.", 103, "orzungiz sari olib boruvchi"),
        ("Oila a’zolaridan nechta maslahat so‘raladi? Raqam yozing.", "5", "To‘rtinchi bosqichda besh tavsiya yig‘iladi.", 105, "foydali boladigan 5 ta"),
        ("“Mehnat ... gavhari”da kimning so‘rog‘iga mos javobni toping.", ["insonning","insonni","insonga"], "Qaratqich shakli kerak.", 105, "foydali boladigan 5 ta"),
        ("“Ish seni yengmasin, sen ... yeng”da nimani so‘rog‘iga mos so‘zni yozing.", "ishni", "Ish so‘ziga -ni qo‘shiladi.", 105, "foydali boladigan 5 ta"),
        ("Qaysi fikr dalilga tayangan?", ["Ruxsat kutgani odobini ko‘rsatadi.","Alisher hech qachon gapirmagan.","U faqat savdoga qiziqqan."], "Ruxsat kutish voqeada ko‘rsatilgan.", 104, "Alisher otasiga qanday"),
    ])

sys.exit(finish())
