"""10-sinf, 1-qism. Shaxs, tanlov va halollik."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 13, "Shaxs, tanlov va halollik",
      "grade10/g10-ch13-shaxs-tanlov.json", first=34)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "O‘zim haqimda ravon nutq",
    ("Nutq sofligi", "Mustaqil chiqishda asosiy fikrni birinchi gaplarda ayting. Keraksiz takror va gapni to‘ldiruvchi odatiy so‘zlarni qisqartiring. O‘zingizga bergan bahoni harakat bilan ko‘rsating.", 68, "nomli nutq tayyorlang"),
    ("Bir daqiqalik chiqish", "Qiziqishingizni ayting, bitta kichik yutug‘ingizni hikoya qiling. Yakunda bu ko‘nikma boshqalarga qanday naf berishini tushuntiring.", 68, "boshqalardan farq qiluvchi"),
    ("Umumiy foyda", "«Men foydali odamman»ni qanday aniqlashtirasiz?", ["Nima qilishingizni ayting.","Kimga foyda kelishini belgilang."], "Kitob o‘qishni yaxshi ko‘raman. Haftada bir marta ukamga ertak o‘qib beraman.", 66, "Ko‘plar baxti uchun"),
    [
        ("Nutq boshidagi qismni yozing.", "kirish", "Mavzu tanishtiriladi.", 68, "nomli nutq tayyorlang"),
        ("Qaysi gap aniq dalil?", ["Kecha ikki ko‘chat ekdim","Men juda yaxshiman","Men zo‘rman"], "Bajarilgan ish aytilgan.", 68, "boshqalardan farq qiluvchi"),
        ("«Men, haligi, kitob o‘qiyman»da ortiqcha birlikni yozing.", "haligi", "Bu yerda mazmun qo‘shmaydi.", 68, "nomli nutq tayyorlang"),
        ("«Ko‘plar baxti» qaysi fikrga yaqin?", ["umumiy manfaat","shaxsiy shuhrat","yolg‘izlik"], "Ko‘pchilik foydasi nazarda tutilgan.", 66, "Ko‘plar baxti uchun"),
        ("Xulosaga mos jumla qaysi?", ["Bu hunar bilan sinfimga yordam beraman","Salom, tanishaylik","Endi mavzuni boshlayman"], "Natija aytilgan.", 68, "boshqalardan farq qiluvchi")
    ])

practice(
    "Ommaviy madaniyat haqida muallif fikri",
    ("Baho va xabar", "Muallifning «xavf» kabi so‘zlari munosabatini bildiradi. Matnda davr ko‘rsatilishi esa tekshiriladigan xabardir. Ikkalasini alohida qayd eting.", 69, "millat ma‘naviyatiga xavf"),
    ("Matnni baholang", "Ommaviy madaniyat haqidagi parchadan davrni ko‘rsatuvchi gapni toping. Muallifning bahosini yozing va o‘z fikringizni aniq misol bilan bildiring.", 69, "Ommaviy madaniyat XX asr"),
    ("Fikr egasi", "«Bu odat, menimcha, foydali»ni tahlil qiling.", ["Kim baholayotganini toping.","Kirish so‘zning chegarasini belgilang."], "Menimcha muallifni ko‘rsatadi va ikki tomondan vergul bilan ajraladi.", 71, "Kiritmalar gapda ko‘pincha"),
    [
        ("Matnda qaysi asr aytilgan?", ["XX","XVIII","XV"], "Parchada XX asr o‘rtalari berilgan.", 69, "Ommaviy madaniyat XX asr"),
        ("Qaysi birlik baholashni bildiradi?", ["xavf","asr","o‘rta"], "Salbiy munosabat ifodalangan.", 69, "millat ma‘naviyatiga xavf"),
        ("«Menimcha» qanday birlik?", ["kirish so‘z","kesim","ega"], "Fikr kimga tegishli ekani bildiriladi.", 71, "Kiritmalar gapda ko‘pincha"),
        ("Qo‘shimcha izoh ko‘pincha qaysi belgi ichida keladi?", "qavs", "Kiritma qavs ichida berilishi mumkin.", 71, "Kiritmalar gapda ko‘pincha"),
        ("Asosli munosabat uchun nima kerak?", ["misol","takror","shior"], "Misol fikrni tekshirishga xizmat qiladi.", 69, "millat ma‘naviyatiga xavf")
    ])

practice(
    "Vijdon erkinligi haqidagi ta’rifni o‘qish",
    ("Muqobil harakatlar", "Yoki ikki imkoniyatni ajratib ko‘rsatadi. «Ishtirok etish yoki etmaslik» juftligida ikkinchi harakat bo‘lishsiz shaklda. Qisqa bayonda har ikki imkoniyat saqlansin.", 76, "ishtirok etish yoki etmaslik"),
    ("Matn bilan ishlang", "Ta’rifdan mustaqil tanlovni ko‘rsatadigan ikkita juftlikni ajrating. Ularni o‘z so‘zlaringiz bilan ayting. So‘ng ilm haqidagi parchaning bosh fikrini bir gapga jamlang.", 76, "Vijdon erkinligi har bir"),
    ("Qisqartirish", "«Tadbirda ishtirok etish yoki etmaslikni o‘zi hal qiladi»ni qisqartiring.", ["Qaror egasini saqlang.","Ikki imkoniyatni tanlov so‘zi bilan jamlang."], "Tadbirga qatnashish o‘z tanlovidir.", 76, "ishtirok etish yoki etmaslik"),
    [
        ("Juftlikni bog‘lagan so‘zni yozing.", "yoki", "Muqobil yo‘l ko‘rsatilgan.", 76, "ishtirok etish yoki etmaslik"),
        ("Etmaslik qaysi shakl?", ["bo‘lishsiz","bo‘lishli","ko‘plik"], "Harakat inkor etilgan.", 76, "ishtirok etish yoki etmaslik"),
        ("Tanlov kimga tegishli ekanini qaysi birlik bildiradi?", ["har bir fuqaro","faqat yozuvchi","faqat muallim"], "Ta’rif har bir shaxsni nazarda tutadi.", 76, "Vijdon erkinligi har bir"),
        ("«Mustaqil»ga mos ifoda qaysi?", ["o‘z ixtiyori bilan","majburan","bexabar"], "Tanlov shaxsga tegishli.", 76, "Vijdon erkinligi har bir"),
        ("Keyingi parchaning markaziy mavzusi nima?", ["ilm egallash","sayohat","sport"], "Ilm o‘rganish qadri aytiladi.", 79, "Ilm egallashga harakat qilish")
    ])

practice(
    "Mehmonxonadagi voqea va ko‘chma ma’no",
    ("Ko‘chma ma’no", "Qaynash odatda suyuqlikka xos. «Hayot qaynaydi» deyilganda odamlarning qizg‘in faoliyati obrazli ifodalanadi.", 81, "U yerda hayot qaynar edi"),
    ("Voqeani qayta yozing", "Safardagi do‘stlarning dastlabki kunlarini uchinchi kun bilan qiyoslang. Ammo yordamida qarama-qarshi holatni, chunki yordamida oqibat sababini bildiring.", 81, "Ammo uchinchi kuni"),
    ("Sababni ochish", "«Lift ishlamadi»ni parcha asosida kengaytiring.", ["Qurilma qanday o‘chishini toping.","Sababni keyin yozing."], "Lift ishlamadi, chunki u belgilangan vaqtda avtomatik o‘chgan edi.", 81, "lift avtomatik ravishda"),
    [
        ("Qaysi gap ko‘chma ma’noda?", ["Hayot qaynaydi","Suv qaynaydi","Sho‘rva qaynaydi"], "Faollik nazarda tutilgan.", 81, "U yerda hayot qaynar edi"),
        ("Burilish qaysi kuni bo‘ldi?", ["uchinchi","birinchi","ikkinchi"], "Uchinchi kuni kech qolishdi.", 81, "Ammo uchinchi kuni"),
        ("Zidlik bog‘lovchisini yozing. U a bilan boshlanadi.", "ammo", "Dastlabki tartibga qarshi holat keldi.", 81, "Ammo uchinchi kuni"),
        ("Lift nima uchun to‘xtagan?", ["vaqti kelgani uchun","buzilgani uchun","ta’mir sabab"], "Avtomatik o‘chgan.", 81, "lift avtomatik ravishda"),
        ("Sababni kiritgan bog‘lovchi qaysi?", ["chunki","yoki","va"], "Chunki sababni ochadi.", 81, "lift avtomatik ravishda")
    ])

practice(
    "Halollik hikoyasida dalil va ta’kid",
    ("Xatti-harakatga baho", "Hukmni tekshirish uchun olingan miqdor bilan to‘langan miqdorni qiyoslang. Ta’kidlanadigan bo‘lakni kesim oldiga yaqinlashtirish mumkin.", 85, "to‘rt-besh kilo ortiqcha"),
    ("Og‘zaki munozara", "Xaridorning qarorini baholang. So‘ng ko‘p gapirish haqidagi hukmni bir dalil bilan yoqlang yoki rad eting. Dalilingizni ortiqcha takrorsiz ayting.", 87, "Ko‘p gapirish – yomon odat"),
    ("Urg‘u", "«Xaridor o‘n kilo uchun pul to‘ladi»da to‘lovchini ta’kidlang.", ["Kim to‘ladi deb so‘rang.","Ega o‘rnini o‘zgartiring."], "O‘n kilo uchun pulni xaridor to‘ladi.", 85, "xaltasini taroziga"),
    [
        ("Xaridor necha kilo uchun to‘ladi? Raqam yozing.", "10", "Faqat o‘n kilo haqi berilgan.", 85, "to‘rt-besh kilo ortiqcha"),
        ("Qancha ortiqcha olgan?", ["to‘rt-besh kilo","bir kilo","yigirma kilo"], "Parchada taxminiy miqdor bor.", 85, "to‘rt-besh kilo ortiqcha"),
        ("Halollik buzilganini nima ko‘rsatadi?", ["olingan va to‘langan miqdor farqi","yo‘l uzunligi","salomlashish"], "Ortiqcha yemga haq berilmagan.", 85, "to‘rt-besh kilo ortiqcha"),
        ("«Pulni xaridor to‘ladi»da kesimdan avvalgi so‘zni yozing.", "xaridor", "To‘lovchi ta’kidlangan.", 85, "xaltasini taroziga"),
        ("Munozarada nima zarur?", ["asosli fikr","uzun takror","baland ovoz"], "Dalil hukmni quvvatlaydi.", 87, "Ko‘p gapirish – yomon odat")
    ])

practice(
    "Novvoy va baqqol hikoyasida gumon",
    ("Xabarning manbasi", "Emishki xabarning boshqalardan eshitilganini bildiradi. Aftidan taxminni anglatadi. Ikkalasini ham tekshirilgan xabar sifatida berish mazmunni o‘zgartiradi.", 88, "emishki, baqqol"),
    ("Munozara", "Novvoyning shikoyatini va baqqolning javobini alohida yozing. Qaysi gapni tekshirish kerakligini ayting. Dalil yetishmasa qat’iy hukm chiqarmang.", 88, "Kichik qishloqda gap tez"),
    ("Taxmin", "«Aftidan, bolalar tarozini o‘ynashgan»dan kirish so‘zni olib tashlang.", ["Gumon bildiruvchi birlikni toping.","Qolgan gapning ohangini tekshiring."], "Bolalar tarozini o‘ynashgan. Endi fikr qat’iyroq eshitiladi.", 88, "Aftidan, bolalar"),
    [
        ("Eshitilgan xabarga qaysi birlik ishora qiladi?", ["emishki","aniq","shubhasiz"], "Gap boshqalardan eshitilgan.", 88, "emishki, baqqol"),
        ("Taxminni bildirgan kirish so‘zni yozing.", "aftidan", "Gumon bor.", 88, "Aftidan, bolalar"),
        ("Aftidan so‘zidan keyin qaysi belgi bor?", "vergul", "Kirish so‘z ajratilgan.", 88, "Aftidan, bolalar"),
        ("Kim shikoyat qildi?", "novvoy", "U qoziga murojaat qilgan.", 88, "Kichik qishloqda gap tez"),
        ("Xolis qayta bayonni tanlang.", ["Novvoyning aytishicha, shakar kam","Baqqol albatta aybdor","Hamma yolg‘onchi"], "Fikr manbasi ko‘rsatilgan.", 88, "emishki, baqqol")
    ])

sys.exit(finish())
