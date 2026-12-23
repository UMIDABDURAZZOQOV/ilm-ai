"""5-sinf, 2-qism. Zukko kitobxonning mutolaa daftari."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 15, "Zukko kitobxonning mutolaa daftari",
      "grade5/g5p2-ch15-mutolaa-daftari.json", first=68)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Kitob tanlash va mutolaa kundaligi",
    ("Suhbat mavzusi", "Suhbat nima haqida ekanini aniqlash uchun savol va javoblarda takrorlangan fikrni toping. Notanish iboralarni alohida yozing.", 128, "Suhbat mavzusini aniqlab"),
    ("Birinchi qadam", "Kitob tanlang, o‘qishni boshlang. Notanish so‘zlarni izohi bilan yozing. Jami bet, bir soat va bir kunda o‘qilgan betlar hamda taxminiy tugash muddatini qayd eting.", 130, "o‘qish tezligingizni aniqlashga"),
    ("Ibora lug‘ati", "“Tarvuzi qo‘ltig‘idan tushdi” iborasini qanday yozasiz?", ["Suhbatdagi shalpaygan bolaning kayfiyatini tasavvur qiling.","So‘zma-so‘z tasvir o‘rniga holatni ayting."], "Tarvuzi qo‘ltig‘idan tushdi degani hafsalasi pir bo‘ldi.", 129, "tarvuzing qo‘ltig‘ingdan"),
    [
        ("Dialog mavzusini nima ochadi?", ["Savol va javob mazmuni","Bet raqami","Harf kattaligi"], "Ikki tomon gapidan umumiy fikr topiladi.", 128, "Suhbat mavzusini aniqlab"),
        ("Iboradagi bola qanday kayfiyatda?", ["Tushkun","Quvnoq","Mag‘rur"], "Shalpaygan holat tushkunlikni ko‘rsatadi.", 129, "tarvuzing qo‘ltig‘ingdan"),
        ("Lug‘atga nima kiritiladi?", ["Notanish so‘z va izohi","Faqat betlar soni","Muqova rangi"], "Izoh so‘z ma’nosini eslatadi.", 130, "o‘qish tezligingizni aniqlashga"),
        ("96 betni kuniga 12 betdan necha kunda tugatasiz? Raqam yozing.", "8", "96 ni 12 ga bo‘lamiz.", 130, "o‘qish tezligingizni aniqlashga"),
        ("Bir soatda 6 bet, ikki soatda 12 bet o‘qildi. Soatlik ustunga necha bet yoziladi?", "6", "Bir soatlik va kunlik miqdor alohida yoziladi.", 130, "o‘qish tezligingizni aniqlashga"),
    ])

practice(
    "Kitobxonlar guruhi va mutolaa sur’ati",
    ("Kitobni tanitish", "Asar nomi kitobni, muallif uni yozgan kishini bildiradi. “Alamazon va uning piyodalari” asarining muallifi Anvar Obidjon.", 131, "Alamazon va uning piyodalari"),
    ("Ikkinchi qadam", "Bir kitobni tanlagan 8–10 o‘quvchi guruh bo‘ling. Bir soatlik ko‘rsatkichlarni qiyoslang. Tez va tushunib o‘qigan sherikdan usulini so‘rang, mutolaani davom ettiring.", 133, "jadvalingizni guruh"),
    ("Mutolaa usuli", "O‘quvchi kitobni ba’zan varaqlab ayrim parchalarni o‘qiydi. Bu to‘liq mutolaami?", ["U hamma sahifani o‘qiganmi, tekshiring.","O‘qilgan qismni belgilang."], "Bu tanlab o‘qish, kitobning ayrim qismlari o‘qilgan.", 132, "vaqti-vaqti bilan varaqlasam"),
    [
        ("“Alamazon va uning piyodalari”ni kim yozgan?", ["Anvar Obidjon","Jonatan Svift","Po‘lat Mo‘min"], "Nashr ma’lumotida Anvar Obidjon berilgan.", 131, "Alamazon va uning piyodalari"),
        ("Nashriyot nimaligini belgilang.", ["Kitobni nashr qiluvchi tashkilot","Asar qahramoni","Kitobxon"], "U kitobni nashrga tayyorlaydi.", 131, "Alamazon va uning piyodalari"),
        ("Guruh tuzishda nima asos bo‘ladi?", ["Tanlangan kitob","Daftar rangi","Ism uzunligi"], "Bitta asarni o‘qiganlar uni muhokama qiladi.", 133, "jadvalingizni guruh"),
        ("Sur’atni qiyoslash uchun qaysi ikki ko‘rsatkich mos?", ["Bir soatda 6 va 8 bet","Bir kun va bir bet","Bet soni va nashr yili"], "Vaqt birligi bir xil bo‘lishi kerak.", 133, "jadvalingizni guruh"),
        ("Faqat ayrim boblarni o‘qish nima?", ["Tanlab o‘qish","To‘liq o‘qish","Yoddan aytish"], "Barcha qismlar o‘qilmagan.", 132, "vaqti-vaqti bilan varaqlasam"),
    ])

practice(
    "Kitobxon bilan suhbat va xulosa",
    ("Iboraning mazmuni", "Kitobni “ko‘zlarimga surtguday” deyish uni juda ardoqlashni anglatadi. Suhbatdoshning munosabatini shunday ifodalardan bilamiz.", 134, "iborasiga mos fe"),
    ("Oilaviy suhbat", "Yaqiningizga kitob haqida ikki savol bering. Kim bilan gaplashganingizni, savol, javob va xulosangizni yozing. Kitobxon deb baholasangiz, sababini ayting.", 135, "Suhbatdan chiqargan"),
    ("Savolni oching", "“Kitob o‘qiysizmi?”ni batafsil javob talab qiladigan savolga aylantiring.", ["Muayyan kitobni so‘rang.","Tanlov sababini ham so‘rang."], "Oxirgi o‘qigan kitobingiz qaysi va uni nega tanladingiz?", 135, "Jurnalist sifatida yozuvchiga"),
    [
        ("“Ko‘zlarimga surtguday”ga qaysi fe’l yaqin?", ["Ardoqlamoq","Adashtirmoq","Unutmoq"], "Ardoqlash yuksak qadrlashdir.", 134, "iborasiga mos fe"),
        ("“Cho‘qilab o‘qish” nimani bildiradi?", ["Ayrim qismlarni o‘qish","Hamma betni yodlash","Kitobni ko‘chirish"], "O‘quvchi parchalarni tanlaydi.", 134, "iborasiga mos fe"),
        ("Yozuvchiga ijod haqida qaysi savol mos?", ["Qahramoningiz qanday tug‘ildi?","Soat nechada?","Xona issiqmi?"], "Savol asar yaratish jarayoniga oid.", 135, "Jurnalist sifatida yozuvchiga"),
        ("“Har oqshom o‘qiyman” javobidan qanday xulosa chiqadi?", ["Mutolaa odatga aylangan.","Faqat she’r o‘qiydi.","Barcha asarni biladi."], "Javob muntazamlikni ko‘rsatadi.", 135, "Suhbatdan chiqargan"),
        ("Xulosani nima bilan asoslash kerak?", ["Suhbatdosh javobi bilan","Taxmin bilan","Daftar hajmi bilan"], "Fikr dalilga tayanadi.", 135, "Suhbatdan chiqargan"),
    ])

practice(
    "“Yangi kitob” voqeasini qayd etish",
    ("Lavha va munosabat", "Lavhada nima bo‘lganini ayting, keyin bunga munosabatingizni yozing. “Nilufar dugonasini kechirdi” voqea, “Men uning mehriga qoyil qoldim” munosabat.", 138, "qiziqarli bo‘lgan voqealarni"),
    ("Uchinchi qadam", "Guruh bilan o‘qiyotgan kitobingizni muhokama qiling. Qiziqarli voqealarni yozib boring. Sevinch va Nilufar misolida xatoni qanday tuzatish mumkinligini ayting.", 139, "Dildora opadan birga uzr"),
    ("Ma’noni tanlash", "“Shoirning saylanmasi”dagi saylanma nimani bildiradi?", ["Gap kitob haqida ekanini aniqlang.","Asarlardan tanlangan qismlarni o‘ylang."], "Saylanma tanlab olingan asarlar to‘plamidir.", 140, "matndagi ma‘nosini"),
    [
        ("Dugonalar kimdan uzr so‘ramoqchi?", ["Dildora opadan","Shoirdan","Sinf sardoridan"], "Kutubxonaga birga borishga kelishishgan.", 139, "Dildora opadan birga uzr"),
        ("Nilufar qanday shart qo‘ydi?", ["Boshqa varaqlarni yirtmaslik","Kitob o‘qimaslik","Tanlovga bormaslik"], "Kitob asralishi kerak.", 139, "Dildora opadan birga uzr"),
        ("Qaysi gap munosabat bildiradi?", ["Menga yarashuv yoqdi.","Sevinch yig‘ladi.","Qizlar gaplashdi."], "“Menga yoqdi” shaxsiy bahodir.", 138, "qiziqarli bo‘lgan voqealarni"),
        ("Asarlar to‘plamini bildirgan so‘zni yozing. U “sayla”dan yasalgan.", "saylanma", "Tanlangan asarlar jamlanadi.", 140, "matndagi ma‘nosini"),
        ("Uchinchi bosqichda nima qayd etiladi?", ["Qiziqarli voqealar","Faqat nashr sanasi","Sinf jadvali"], "Keyinchalik lavhalar sharhga kiradi.", 138, "qiziqarli bo‘lgan voqealarni"),
    ])

practice(
    "Hikoya g‘oyasi va tovush tushishi",
    ("Tovushni kuzatish", "Asos va qo‘shimchali shaklni solishtiring. Shahar so‘ziga -im qo‘shilganda ikkinchi a tushadi va shahrim hosil bo‘ladi.", 142, "ikkinchi bo‘g‘indagi unli"),
    ("Muallif nimaga undaydi?", "Kitob varaqlari yirtilganidan Nilufar ranjidi. Kitobni asrash haqida ikki tavsiya yozing. “Mening kitobim”dagi birinchi so‘zni tahlil qiling.", 141, "Muallifning hikoya yozishdan"),
    ("Bir xil undoshlar", "Men + ning qanday yoziladi?", ["Asos n bilan tugaydi, qo‘shimcha n bilan boshlanadi.","Bitta n tushadi."], "Mening.", 142, "n tovushi tushadi"),
    [
        ("Hikoyadan olinadigan asosiy saboq nima?", ["Kitobni asrash","Tanlovni bekor qilish","She’rni unutish"], "Kitobga zarar yetishi muammoga sabab bo‘ladi.", 141, "Muallifning hikoya yozishdan"),
        ("Singil + ing shaklini yozing.", "singling", "Ikkinchi i tushadi.", 142, "ikkinchi bo‘g‘indagi unli"),
        ("Sen + niki shaklini yozing.", "seniki", "Bitta n tushadi.", 142, "n tovushi tushadi"),
        ("Burun + i shaklini yozing.", "burni", "Ikkinchi u tushadi.", 142, "ikkinchi bo‘g‘indagi unli"),
        ("“Meni”da qaysi undosh tushgan?", "n", "Men va -ni qo‘shilganda bitta n qoladi.", 142, "n tovushi tushadi"),
    ])

sys.exit(finish())
