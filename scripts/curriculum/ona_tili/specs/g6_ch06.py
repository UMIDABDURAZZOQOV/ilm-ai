"""6-sinf, 1-qism. Matn tahlili va esse."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 6, "Matn tahlili va esse",
      "grade6/g6-ch06-matn-esse.json", first=22)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Optika matnida reja va to‘liqsiz fe’llar",
    ("Kesimning ma’nosi", "“Xona qorong‘i edi” o‘tgan holatni, “Xona qorong‘i ekan” keyin bilingan holatni, “Xona qorong‘i emish” eshitilgan xabarni bildirishi mumkin.", 51, "edi, emish, ekan"),
    ("Reja tuzing", "Ko‘z haqidagi matnni mazmuniga ko‘ra qismlarga ajrating. Tajriba tavsifiga “Qorong‘i kamera” nomini qo‘ying. Quti, teshik, ekran va teskari tasvir birliklari yordamida ikki gap yozing.", 49, "kichik sarlavhalar tanlash"),
    ("Takrorni kamaytirish", "“Ibn al-Haysam tajriba o‘tkazdi. Ibn al-Haysam nurni kuzatdi.”", ["Ikki gapda bir shaxs qatnashadi.","Ikkinchi ismni olmosh bilan almashtiring."], "Ibn al-Haysam tajriba o‘tkazdi. U nurni kuzatdi.", 53, "U optikaning otasi"),
    [
        ("“Uy jim edi”da qanday ma’no bor?", ["O‘tgan holat","Buyruq","Shart"], "Edi avvalgi holatni bildiradi.", 51, "edi, emish, ekan"),
        ("Eshitilgan xabarni qaysi shakl aniq ko‘rsatadi?", ["Kelarmish","Keldi","Kelsin"], "Kelarmish kelar emish shaklidan.", 51, "edi, emish, ekan"),
        ("“Ko‘rar ekan”ning qisqa shaklini yozing.", "ko‘rarkan", "Ekan qisqarganda -kan shakli keladi.", 51, "edi, emish, ekan"),
        ("Kamera chizmasidagi tasvirga mos belgi qaysi?", ["Teskari","Dumaloq","Harakatchan"], "Chizmada teskari tasvir deb yozilgan.", 52, "qutidagi teshik teskari tasvir"),
        ("Olim nomini almashtirgan “u” qaysi turkumga kiradi?", ["Olmosh","Sifat","Son"], "U shaxsga ishora qilgan.", 53, "U optikaning otasi"),
    ])

practice(
    "Rassom nega yig‘ladi?",
    ("Xulosa va dalil", "Rassom o‘z ishida nuqson topolmadi. U buni tanqidiy qarashi susayganidan deb tushundi. Matnda qahramon fikrini o‘z bahoyingizdan ajrating.", 54, "nuqson topa olmayapman"),
    ("Suhbat va qayd", "Oilada televizor ko‘rish vaqti haqida suhbat qiling. Natijani jadvalga kiriting. “Ko‘rdim” va “ko‘ryapmiz” fe’llarining zamoni hamda shaxs-sonini ajrating. Lug‘atdan olti ibora bilan gap tuzing.", 58, "Matnda qo‘llangan fe‘llarning"),
    ("Ta’sirchan gap", "“Onamning maktubini juda ehtiyot qilaman”ni ibora bilan ayting.", ["Qadrli narsani avaylashni ifodalang.","Ko‘zga oid iborani tanlang."], "Onamning maktubini ko‘z qorachig‘idek asrayman.", 56, "Ko‘z qorachig‘idek asramoq"),
    [
        ("Rassomni nima tashvishga soldi?", ["Kamchilik topolmagani","Bo‘yoq tugagani","Shogirdlar kelmagani"], "U xato ko‘ra olmay qolganidan xavotirda.", 54, "nuqson topa olmayapman"),
        ("“Ko‘zga ko‘ringan rassom” qanday rassom?", ["Taniqli","Baland bo‘yli","Yaqinda turgan"], "Ibora mashhurlikni bildiradi.", 55, "nutqni jozibador"),
        ("“Ko‘ziga cho‘p solmoq” nimani anglatadi?", ["Aldamoq","Avaylamoq","Kutmoq"], "Bu ibora birovni aldashni anglatadi.", 56, "Ko‘z qorachig‘idek asramoq"),
        ("“Ko‘rdim”ning shaxs-sonini toping.", ["Birinchi shaxs birlik","Birinchi shaxs ko‘plik","Ikkinchi shaxs birlik"], "So‘zlovchi o‘zi bajargan.", 58, "Matnda qo‘llangan fe‘llarning"),
        ("“Ko‘ryapmiz” qaysi zamonda?", ["Hozirgi","O‘tgan","Kelasi"], "-yap harakat davom etayotganini ko‘rsatadi.", 58, "Matnda qo‘llangan fe‘llarning"),
    ])

practice(
    "“Himoyachi jigar” matnidagi qiyos va yordamchi so‘zlar",
    ("Qiyos orqali izohlash", "Muallif tanani zavodga, jigarni ishchiga o‘xshatadi. Qiyos murakkab tushunchani tanish obraz bilan tushuntiradi.", 61, "Odam tanasini ulkan zavodga"),
    ("Bog‘langan matn", "Qontomirlar va bino ichidagi simlar qiyosida qanday umumiylik borligini yozing. Fikrlarni “va” bilan biriktiring, farqni “ammo” bilan ko‘rsating.", 60, "elektr simlariga"),
    ("Yordamchini aniqlash", "“Tana zavod kabi ishlaydimi?” gapini tahlil qiling.", ["Kabi o‘xshatish uchun xizmat qilgan.","-mi savol ma’nosini qo‘shgan."], "Kabi ko‘makchi, -mi yuklama.", 63, "o‘xshatish, qiyoslash"),
    [
        ("Zavodga nima qiyoslangan?", ["Odam tanasi","Bino devori","Qalam"], "Matnda tana bir butun tizim sifatida tasvirlangan.", 61, "Odam tanasini ulkan zavodga"),
        ("O‘xshatish ko‘makchisini tanlang.", ["singari","tufayli","sari"], "Singari qiyoslashga xizmat qiladi.", 63, "o‘xshatish, qiyoslash"),
        ("“Keldingmi?”da -mi qanday vazifada?", ["So‘roq yuklamasi","Zamon shakli","Ko‘makchi"], "Gapga savol ma’nosini qo‘shadi.", 62, "qo‘shimcha-yuklamalar"),
        ("Zid fikrlarni qaysi bog‘lovchi bog‘laydi?", ["lekin","va","hamda"], "Lekin qarama-qarshilikni ko‘rsatadi.", 60, "elektr simlariga"),
        ("“Maktab tomon”da ko‘makchi nimani ifodalaydi?", ["Yo‘nalishni","Sababni","Vositani"], "Tomon harakat yo‘nalishini ko‘rsatadi.", 63, "o‘xshatish, qiyoslash"),
    ])

practice(
    "“Meni hozirdan asra!” essesi",
    ("Esse tuzilishi", "Kirishda masalani oching. Fikringizni aytib, boshqa qarash bilan qiyoslang. Natijani dalil va misol bilan mustahkamlang. Boshqa muallifdan olingan gapni aynan bersangiz, qo‘shtirnoqqa oling va manbasini ayting.", 65, "SOLISHTIRISH VA FARQLASH"),
    ("Ijodiy ish", "“Meni hozirdan asra!” mavzusida a’zo tilidan esse yozing. Matndan bitta dalil tanlang. Yakunda taklifingizni yozib, uni sinfdoshingizga o‘qib bering.", 66, "mavzusida esse yozing"),
    ("Dalil keltirish", "Oilada bir-birini qo‘llash fikriga qanday misol bor?", ["Zulfizar mashq qilgan cholg‘uni toping.","Hikoyachi qanday ko‘maklashganini ayting."], "Hikoyachi singlisiga skripka chalish bo‘yicha bilganlarini o‘rgatgan.", 64, "Zulfizar skripka chalishni"),
    [
        ("Zulfizar qaysi cholg‘uni mashq qilgan?", "skripka", "Hikoyada skripka tilga olinadi.", 64, "Zulfizar skripka chalishni"),
        ("Boshqa qarashni keltirishdan maqsad nima?", ["Fikrlarni qiyoslash","Harf sanash","Sarlavhani takrorlash"], "Masala boshqa tomondan ham ko‘riladi.", 65, "SOLISHTIRISH VA FARQLASH"),
        ("Aynan keltirilgan so‘z qanday ajratiladi?", ["Qo‘shtirnoq bilan","Faqat bo‘sh joy bilan","Faqat nuqta bilan"], "Iqtibos chegarasi ko‘rsatiladi.", 65, "SOLISHTIRISH VA FARQLASH"),
        ("Qaysi gap yechim taklif qiladi?", ["Vazifalarni navbat bilan bajaraylik.","Ishlar ko‘p.","Vaqt o‘tdi."], "Taklifda amal ko‘rsatiladi.", 65, "YECHIMLAR TAKLIF QILISH"),
        ("A’zo o‘z nomidan so‘zlasa, qaysi olmosh mos?", ["men","sen","ular"], "Birinchi shaxs o‘zini bildiradi.", 66, "mavzusida esse yozing"),
    ])

practice(
    "Gap bo‘laklari va shifokor bilan dialog",
    ("Ikki xil tahlil", "So‘z turkumi so‘zning umumiy ma’nosiga, gap bo‘lagi uning gapdagi vazifasiga bog‘liq. “Ulkan zavod”da ulkan sifat bo‘lib, zavodning belgisini bildiradi.", 66, "ikkinchi darajali bo‘lak"),
    ("Guruhlash va dialog", "Darslikdagi ifodalarni sabab va alomat sarlavhalari ostida guruhlang. Bir ifodani tanlab, shifokor va bemorning to‘rt replikali suhbatini yozing. Har yangi replikani yangi satrdan boshlang.", 67, "ikki guruhga ajratib"),
    ("Bosh bo‘laklar", "“Jigar tana a’zosi hisoblanadi” gapida nima haqida xabar berilgan?", ["Gapning mavzusini toping.","Mavzuga berilgan tavsifni ajrating."], "Ega jigar, kesim tana a’zosi hisoblanadi.", 66, "Tuzgan gaplaringizda"),
    [
        ("“Ulkan”ning so‘rog‘i qaysi?", ["Qanday?","Kim?","Qachon?"], "Belgi so‘ralmoqda.", 66, "ikkinchi darajali bo‘lak"),
        ("“Zavodga” qaysi turkumga kiradi?", ["Ot","Sifat","Fe’l"], "Kelishik olgan ot.", 66, "ikkinchi darajali bo‘lak"),
        ("“Jigar haqida o‘qidim”da ko‘makchini yozing.", "haqida", "Haqida mavzuni bildiradi.", 66, "Tuzgan gaplaringizda"),
        ("Dialogda yangi suhbatdosh gapi qanday beriladi?", ["Yangi satrdan","So‘z o‘rtasidan","Oldingi gapga qo‘shib"], "Replikalar ajratiladi.", 67, "dialog matnini yozing"),
        ("“Nima sabab bo‘ldi?” savoli qaysi ustunga mos?", ["Sabab","Alomat","Sarlavha imlosi"], "Savol hodisa kelib chiqishini so‘raydi.", 67, "ikki guruhga ajratib"),
    ])

sys.exit(finish())
