"""5-sinf, 1-qism. Ertak, ixtiro va lug‘at loyihasi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 9, "Ertak, ixtiro va lug‘at loyihasi",
      "grade5/g5p1-ch09-ertak-ixtiro-lugat.json", first=43)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ertakdan ixtirogacha. G‘oyani qanday asoslaymiz?",
    ("Orzu va yechim", "Ertak qahramoni nimani orzu qilganini toping. So‘ng bugun shu ishni bajaradigan vositani ayting. Vazifasi o‘xshash bo‘lishi bir narsaning ikkinchisidan kelib chiqqanini o‘z-o‘zidan isbotlamaydi.", 54, "Barcha xalqlarning orzu-niyatlari"),
    ("Fikringizni himoya qiling", "Bir ertak tanlang. Undagi g‘aroyib buyum va zamonaviy vositaning bitta umumiy, bitta farqli jihatini yozing. «Menimcha» bilan fikringizni, «chunki» bilan asosini ayting.", 56, "Ertaklar chindan ham buyuk ixtirolar"),
    ("Uchar gilamni taqqoslaymiz", "Uchar gilam va samolyot qaysi jihatdan o‘xshaydi?", ["Ertakda gilam odamni havoda olib yuradi.","Samolyot ham yo‘lovchini havo orqali tashiydi. Gilamning uchishi esa xayoliy."], "Ikkalasining vazifasi o‘xshash. Biri ertakdagi buyum, ikkinchisi haqiqiy transport.", 55, "xalq ertaklaridan olgan"),
    [
        ("Ertakdagi uchar gilam qaysi orzuni ifodalaydi?", ["Havoda sayohat qilishni","Suvda suzishni","Tez hisoblashni"], "Gilam odamni havoda manziliga yetkazadi.", 54, "Barcha xalqlarning orzu-niyatlari"),
        ("Qaysi gap fikrni sabab bilan asoslaydi?", ["Ertak tasavvurni o‘stiradi, chunki unda noodatiy yechimlar bor.","Ertakni o‘qidim.","Menda ertak kitobi bor."], "Chunki so‘zidan so‘ng sabab aytilgan.", 56, "Ertaklar chindan ham buyuk ixtirolar"),
        ("G‘oyani tekshirish uchun qaysi savol foydali?", ["Ixtirochi o‘z xotiralarida ertakni tilga olganmi?","Kitobning muqovasi qizilmi?","Guruhda kim baland ovozda o‘qidi?"], "Ixtirochining o‘z so‘zi g‘oya manbasini aniqlashga yordam beradi.", 55, "xalq ertaklaridan olgan"),
        ("«Orzu» so‘ziga ma’nodoshni toping.", ["istak","javob","dalil"], "Istak ko‘ngildagi xohishni bildiradi.", 56, "O‘zaro ma‘nodosh so‘zlarni"),
        ("«Ikkala vosita ham odam tashiydi» gapida nima aytilgan?", ["Umumiy vazifa","Farqli belgi","Yaratilgan sana"], "Odam tashish har ikki vositaga xos vazifa.", 56, "Ertaklar chindan ham buyuk ixtirolar"),
    ])

practice(
    "O‘quvchiga murojaat va unlilar imlosi",
    ("Muallif kimga so‘zlayapti?", "Siz, sizga, o‘ylab ko‘ring, bilasiz kabi birliklar muallifning o‘quvchiga bevosita yuzlanishini bildirishi mumkin. Murojaatni topganda sizga ishora qilgan so‘zning tagiga chizing.", 57, "muallif ko‘proq sizga"),
    ("Talaffuzdan imloga", "Telefon va teatr so‘zlarida e tovushi i ga yaqin eshitilishi mumkin. Qovun va tovuq so‘zlarida ikkinchi bo‘g‘inda u saqlanadi. So‘zlarni talaffuz qilib, imlo lug‘ati bilan tekshiring.", 58, "Telefon, teatr, okean"),
    ("Sarlavha tanlash", "Ertakdagi orzularni ixtirolar bilan qiyoslaydigan matnni nomlang.", ["Asosiy tushunchalarni ajrataman. Ular ertak va ixtiro.","Ular orasidagi bog‘lanishni so‘roq gap bilan ifodalayman."], "Ertak ixtiroga qanday ilhom beradi?", 57, "Berilgan sarlavhalarning qaysi biri"),
    [
        ("«Siz ham shunday o‘ylaysizmi?» gapida o‘quvchini bildirgan olmoshni yozing.", "siz", "Siz suhbatdoshga ishora qiladi.", 57, "muallif ko‘proq sizga"),
        ("Qaysi sarlavha ertak bilan ixtironi birga ifodalaydi?", ["Uchar gilamdan samolyotgacha","Qadimgi daraxtlar","Sinfimiz kutubxonasi"], "Sarlavhada xayoliy va haqiqiy vositalar birga kelgan.", 57, "Berilgan sarlavhalarning qaysi biri"),
        ("«Tilivizor» so‘zini tuzatib yozing.", "televizor", "Birinchi ikki bo‘g‘inda e yoziladi.", 57, "Xato yozilgan so‘zlarni"),
        ("Qaysi yozuv to‘g‘ri?", ["teatr","tiatr","teatir"], "Talaffuzdan qat’i nazar, teatr deb yoziladi.", 58, "Telefon, teatr, okean"),
        ("«Qov…n» so‘zini to‘liq yozing.", "qovun", "Ikkinchi bo‘g‘inda u yoziladi.", 58, "qovun, tovuq kabi so‘zlarda"),
    ])

practice(
    "Kasblar haqidagi taxminlar va lug‘at kitobchasi",
    ("Qisqa unli va inkor", "Bir va fikr so‘zlarida i qisqa eshitilsa ham yoziladi. «Fikr bildirmadi» birikmasida esa -ma bajarilmagan ishni ko‘rsatadi. «Ehtiyoj qolmasligi mumkin» jumlasida mumkin so‘zi kelajak haqidagi taxminni bildiradi.", 59, "qisqa talaffuz qilinuvchi"),
    ("Lug‘at loyihasi. 1-bosqich", "To‘rt guruhga bo‘lining. Har bir guruh qarindoshlik, taom, murojaat yoki uy buyumlari kabi bitta mavzu tanlasin. Lug‘at kimga va nima uchun kerakligini bir gapda tushuntiring.", 59, "qanday lug‘at yaratish haqida"),
    ("2-bosqich. Kitobchani boshlaymiz", "Qarindoshlik lug‘ati uchun dastlabki sahifalarni qanday tuzamiz?", ["Muqovaga «Qarindoshlik so‘zlari» deb yozaman. Ichki sahifani so‘z va izoh ustunlariga bo‘laman.","Namuna yozaman. Tog‘a — onaning akasi yoki ukasi. Keyingi so‘zlar uchun joy qoldiraman."], "Guruhda to‘ldirish mumkin bo‘lgan lug‘at kitobchasi tayyor.", 61, "lug‘atingizni taqdim etish uchun kitobcha"),
    [
        ("Qaysi so‘zda qisqa eshitilgan i yozuvda saqlangan?", ["fikr","fkr","fikir"], "Adabiy yozuvda fikr shakli ishlatiladi.", 59, "qisqa talaffuz qilinuvchi"),
        ("«Ular hech qachon dam olmaydi» gapidagi bo‘lishsiz fe’lni yordamchi qismi bilan tanlang.", ["dam olmaydi","dam oladi","hech qachon"], "Dam olmoq birikmasidagi ol fe’liga -ma qo‘shilgan.", 60, "hech qachon dam olmaydi"),
        ("«Ehtiyoj qolmasligi mumkin» ifodasi nimani bildiradi?", ["Taxminni","Buyruqni","Tasdiqlangan natijani"], "Mumkin kelajak haqida ehtimol bildiryapti.", 60, "ehtiyoj qolmasligi mumkin"),
        ("Qarindoshlik lug‘atiga qaysi so‘z mos?", ["amma","piyola","osh"], "Amma otaning opasi yoki singlisi.", 59, "qanday lug‘at yaratish haqida"),
        ("Lug‘at sahifasida bosh so‘z yoniga nima yoziladi?", ["Uning izohi","Sahifalar soni","Guruhning shiori"], "Izoh o‘quvchiga so‘z ma’nosini tushuntiradi.", 61, "lug‘atingizni taqdim etish uchun kitobcha"),
    ])

practice(
    "Derazadagi naqshlar. Fakt va fikr",
    ("Tekshirish mumkinmi?", "Faktni kuzatish, o‘lchash yoki manba bilan tekshirish mumkin. «Bugun derazada qirov bor» degan xabarni kuzatib tekshiramiz. «Eng chiroyli naqsh shu» esa kishining shaxsiy bahosidir.", 64, "fakt yoki fikr ekanini aniqlang"),
    ("Jarayonni izohlang", "Qirov, sovuq oyna, nam havo va muz kristallari so‘zlari bilan tushuntirish yozing. Avval sharoitni, keyin natijani ayting. So‘ng bir gapda naqsh sizga nimani eslatganini yozing.", 63, "Qirovning hosil bo‘lish jarayoni"),
    ("Kuzatuv va taassurot", "«Oynada qirov bor. Naqsh menga yaproqni eslatdi». Ikki gapning vazifasi qanday?", ["Birinchi gapni oynaga qarab tekshira olaman.","Yaproqqa o‘xshatish kuzatuvchining tasavvuriga bog‘liq."], "Birinchi gap kuzatuvni, ikkinchisi taassurotni bildiradi.", 62, "qirov daraxt yaproqlariga"),
    [
        ("Derazadagi muz kristallaridan iborat qatlam qanday ataladi?", "qirov", "Matnda oynadagi naqshlar qirov deb atalgan.", 63, "Qirovning hosil bo‘lish jarayoni"),
        ("Qaysi jumlada shaxsiy baho bor?", ["Bu eng ajoyib naqsh.","Derazada qirov bor.","Oyna ikki qavatli."], "Eng ajoyib degan baho odamga qarab o‘zgaradi.", 64, "fakt yoki fikr ekanini aniqlang"),
        ("Sabablarni tushuntiruvchi matnga mos sarlavha qaysi?", ["Oynada qirov qanday hosil bo‘ladi?","Mening sevimli o‘yinim","Qishki ta’til rejasi"], "Savol tabiat hodisasining yuzaga kelishini so‘raydi.", 64, "asosiy maqsadi nima"),
        ("«Naqshlar yaproqqa o‘xshaydi» gapida naqsh nimaga qiyoslangan? Gapdagi shaklni yozing.", "yaproqqa", "O‘xshaydi fe’lidan nimaga? deb so‘raymiz.", 62, "qirov daraxt yaproqlariga"),
        ("Faktni bahodan ajratishga qaysi savol yordam beradi?", ["Xabarni tekshira olamanmi?","Gap nechta harfdan iborat?","Birinchi so‘z uzunmi?"], "Tekshirish imkoniyati xabarning dalilga tayanishini aniqlashga yordam beradi.", 64, "fakt yoki fikr ekanini aniqlang"),
    ])

sys.exit(finish())
