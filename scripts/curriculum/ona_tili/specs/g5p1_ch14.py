"""5-sinf, 1-qism. Ism, murojaat va lug‘at bilan ishlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 14, "Ism, murojaat va lug‘at bilan ishlash",
      "grade5/g5p1-ch14-ism-murojaat-lugat.json", first=66)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ismlar jadvalidan matn tuzamiz",
    ("Jadvalni o‘qish", "Darslikdagi 2023-yil jadvalida Muhammadali ismi 9806 marta, Muhammadamin 4202 marta berilgan. Ma’lumotdan gap tuzishda ism, yil va miqdorni bir qatordan oling. Keyingi yil haqidagi taxminni alohida yozing.", 114, "Muhammadali 2023 9806"),
    ("Ism ortidagi niyat", "Azizbek misolida ism ma’nosini tushuntiring. Ismni kim tanlaganini va qanday niyat bildirganini ayting. So‘ng jadvaldagi ikkita ismni son jihatidan taqqoslang.", 112, "Ismingiz qanday ma‘noni bildiradi"),
    ("Bir qatordan ikki gap", "Muhammadamin jadvalda oltinchi, Nurmuhammad 3186 ta bilan yettinchi o‘rinda. Farqni so‘z bilan tushuntiring.", ["4202 dan 3186 ni ayiraman. Farq 1016.","Qaysi ism ko‘proq qo‘yilganini tekshiraman."], "2023-yil jadvalida Muhammadamin oltinchi o‘rinda. Uni Nurmuhammadga qaraganda 1016 nafar ko‘proq bolaga qo‘yishgan.", 114, "Muhammadamin 2023 4202"),
    [
        ("Azizbek ismi haqidagi namunada qaysi niyat aytiladi?", ["Qadrli inson bo‘lishi","Uzoqqa borishi","Yaxshi suzishi"], "Aziz va qadrli yaqin ma’noli.", 112, "Ismingiz qanday ma‘noni bildiradi"),
        ("Jadvalda 9806 soni qaysi ismga tegishli?", "Muhammadali", "Bu son 2023-yilgi Muhammadali qatorida turadi.", 114, "Muhammadali 2023 9806"),
        ("«Oltinchi o‘rin» birikmasidagi son qanday ma’noni bildiradi?", ["Tartibni","Miqdorni","Narxni"], "Nechanchi o‘rin? Oltinchi.", 114, "Muhammadamin 2023 4202"),
        ("Qaysi jumla taxminni bildiradi?", ["Ehtimol, ism kelasi yili ham ko‘p qo‘yilar.","Jadvalda yil ko‘rsatilgan.","Ism bosh harf bilan yozilgan."], "Ehtimol keyingi yilga oid farazni bildiradi.", 114, "matn yozib keling"),
        ("Atoqli ot to‘g‘ri yozilgan gapni tanlang.", ["Muhammadali kitob o‘qidi.","muhammadali kitob o‘qidi.","Muhammadali Kitob O‘qidi."], "Ism bosh harf, turdosh ot gap o‘rtasida kichik harf bilan yoziladi.", 114, "Muhammadali 2023 9806"),
    ])

practice(
    "Qulunim va qo‘zichog‘im. Erkalash ma’nosi",
    ("Murojaat vaziyatini tekshiring", "«Qo‘zichoq yaylovda yuribdi» gapida jonivor tasvirlangan. «Qo‘zichog‘im, kel» gapini ona bolasiga aytsa, bu mehrli murojaatdir. Kim kimga gapirayotganiga qarang.", 116, "Qo‘zichoq va qo‘zi so‘zlari"),
    ("Ikki vaziyat yozing", "Qulun va toychoq so‘zlaridan birini tanlang. Avval hayvon bolasi haqida xabar yozing. Keyin kattalarning bolaga erkalab aytgan gapini tuzing. Murojaatni vergul bilan ajrating.", 116, "qulunim deb erkalashi"),
    ("Ism o‘rnidagi erkalash", "«Toychog‘im, ovqating sovib qoldi» gapida ona kimni chaqirmoqda?", ["Ovqatga chaqirish vaziyatini aniqlayman.","Onaning bolaga gapirishi so‘zning mehr anglatishini ko‘rsatadi."], "Toychog‘im bu yerda bolaga aytilgan erkalash so‘zi.", 115, "bolalarni erkalab"),
    [
        ("«Qo‘zichoq qo‘yning yonida turdi» gapida qo‘zichoq nimani anglatadi?", ["Jonivorni","Erkalashni","Joy nomini"], "Gap yaylovdagi jonivor haqida.", 116, "Qo‘zichoq va qo‘zi so‘zlari"),
        ("«Qulunim, bu yoqqa kel» gapida murojaatni yozing.", "qulunim", "Kimga murojaat qilinayotgani boshida aytilgan.", 116, "qulunim deb erkalashi"),
        ("Murojaat qanday ajratilgan?", ["Qo‘zichog‘im, kel.","Qo‘zichog‘im kel.","Qo‘zichog‘im kel,"], "Gap boshidagi murojaatdan so‘ng vergul yoziladi.", 116, "Qo‘zichoq va qo‘zi so‘zlari"),
        ("Qulun o‘sgach, darslikda qanday atalgan?", "toychoq", "Qulun ot bolasining ilk yoshidagi nomi.", 117, "Matn asosida quyidagi"),
        ("«Oppog‘im» va «shirinim» bolaga aytilganda nimani bildiradi?", ["Mehrni","Tartibni","Yilni"], "Bular erkalash uchun ishlatilgan.", 115, "bolalarni erkalab"),
    ])

practice(
    "Ravon jumla uchun so‘z tanlaymiz",
    ("Aniq son va ot", "«G‘olibga o‘nta kitoblar topshirildi» jumlasida miqdor o‘nta so‘zi bilan berilgan. Kitob otidan -lar ni olib tashlang. G‘olibga o‘nta kitob topshirildi.", 119, "G‘olibga o‘nta kitoblar"),
    ("Suhbatdan qisqa qayd", "Bir ism nima niyat bilan tanlanishini kattalardan so‘rang. Javobni ikki gapda qayd eting. Bir ma’noni takrorlagan so‘zlarni tekshiring. Shaxsiy tafsilotlarsiz ism ma’nosini aytib bering.", 118, "ismlar haqida suhbatlashing"),
    ("Takrorni qisqartirish", "«Pulning teng yarmi seniki» gapini ravonlashtiring.", ["Yarmi so‘zi teng ikkiga bo‘lingan ulushlardan birini anglatadi.","Teng so‘zi shu ma’noni takrorlamoqda."], "Pulning yarmi seniki.", 119, "qaysi so‘z ortiqcha"),
    [
        ("«Sabr qilsang, tuyaning yukini … ko‘tarar» maqoliga mos so‘zni tanlang.", ["bo‘ta","uloq","qulun"], "Bo‘ta tuyaning bolasidir.", 118, "Sabr qilsang, tuyaning yukini"),
        ("Ism tanlash sababini bilish uchun qaysi savol mos?", ["Bu ismni qanday niyat bilan tanlashgan?","Bugun kim keldi?","Kitob nechta?"], "Savol ism tanlovining sababini so‘raydi.", 118, "ismlar haqida suhbatlashing"),
        ("«Uchta qalamlar» birikmasini ravon yozing.", "uchta qalam", "Son miqdorni bildirgani uchun qalam birlikda keladi.", 119, "G‘olibga o‘nta kitoblar"),
        ("«Teng yarmi» birikmasida ortiqcha so‘zni yozing.", "teng", "Yarmi so‘zi teng ulush ma’nosini beradi.", 119, "qaysi so‘z ortiqcha"),
        ("Ravon jumlani tanlang.", ["Navoiyning har bir g‘azalida ma’no bor.","Har bir Navoiyning g‘azalida ma’no bor.","Navoiy har birning g‘azalida ma’no bor."], "Har bir g‘azalga tegishli.", 119, "qaysi so‘z ortiqcha"),
    ])

practice(
    "Dard. Ism, qarindoshlik va ishora",
    ("Qaysi kishiga nisbatan?", "Do‘stmurod ota o‘g‘liga Komron deb ism qo‘ygan. Endi Komronning o‘zi ikki farzandning otasi. Jadvalda kimning kimga qarindoshligini yozishdan oldin savol qaysi kishi nomidan berilganini tekshiring.", 122, "qarindoshlik darajasini"),
    ("Gap o‘rniga ishora", "Nasim savol berganida Do‘stmurod ota chap lunjini qimirlatadi. Hikoyada bu «yo‘q» ma’nosini bildiradi. Shu o‘rinni so‘zli javob bilan qayta yozing. Ishora ma’nosini qaysi jumladan anglaganingizni tushuntiring.", 121, "chap lunjini qimirlatib"),
    ("Bir kishi, ikki munosabat", "Komron ham o‘g‘il, ham ota bo‘lishi mumkinmi?", ["Do‘stmurod otaga nisbatan Komron o‘g‘il.","Farzandlariga nisbatan u ota."], "Munosabat qaysi kishi nuqtayi nazaridan qaralishiga bog‘liq.", 121, "Komron o‘qidi, ishga kirdi"),
    [
        ("Komron Do‘stmurod otaga kim bo‘ladi?", ["O‘g‘il","Aka","Bobo"], "Ota o‘g‘liga Komron deb ism qo‘ygan.", 122, "qarindoshlik darajasini"),
        ("Komron nechta farzandning otasi?", ["Ikkita","Uchta","Bitta"], "Matnda ikki farzand tilga olingan.", 121, "Komron o‘qidi, ishga kirdi"),
        ("Hikoyada ota ishora bilan qaysi javobni berdi?", ["Yo‘q","Ha","Albatta"], "Hikoyachi bu ishorani inkor deb tushuntiradi.", 121, "chap lunjini qimirlatib"),
        ("Qaysi shakl to‘g‘ri yozilgan?", ["ketdi","ketti","ketdiq"], "Talaffuzda t eshitilsa ham -di yoziladi.", 122, "doim d yoziladi"),
        ("«Ozo…» so‘zini erkin ma’nosida to‘ldirib yozing.", "ozod", "Ozod oxirida d yoziladi.", 122, "doim d yoziladi"),
    ])

practice(
    "Lug‘at so‘zining ikki ma’nosi va askiya izohi",
    ("Lug‘at nimani bildiradi?", "«Tilning lug‘ati boyidi» deganda so‘zlar jamlanmasi nazarda tutiladi. «Lug‘atni ochdim» deganda so‘zlar tartib bilan berilgan qo‘llanma tushuniladi.", 125, "bir tilda mavjud so‘zlar"),
    ("Matn tartibini tiklang", "«Maxsus lug‘atlar ham mavjud» gapidagi ham oldin boshqa turlar aytilganiga ishora qiladi. Avval lug‘atni ta’riflang, keyin oddiy turlarini sanang, so‘ng maxsus turlariga o‘ting.", 124, "maxsus lug‘atlar ham mavjud"),
    ("Lug‘at maqolasi", "«Askiya — so‘z o‘yiniga asoslangan bellashuv. Bobom askiyaga usta» yozuvida qismlarni ajrating.", ["Askiya bosh so‘z. Bellashuv haqidagi qism izoh.","Bobom haqidagi jumla so‘zning gapda qo‘llanishini ko‘rsatadi."], "Bosh so‘z, izoh va misol ajratildi. Ko‘chirilgan misol bo‘lsa, manbasi ham ko‘rsatiladi.", 125, "Asosiy so‘z, izoh, misol"),
    [
        ("«Lug‘atni javondan oldim» jumlasida lug‘at nimani anglatadi?", ["Qo‘llanmani","Tilning barcha so‘zlarini","Bitta iborani"], "Javondan olinadigan narsa kitobdir.", 125, "bir tilda mavjud so‘zlar"),
        ("«Til lug‘ati boyidi» gapida nima ko‘paygan?", ["So‘zlar","Sahifalar","Muqovalar"], "Bu yerda tilning so‘z boyligi nazarda tutilgan.", 125, "bir tilda mavjud so‘zlar"),
        ("«Bobom askiyaga usta» jumlasi lug‘at maqolasida nima vazifa bajaradi?", ["Misol","Bosh so‘z","Manba nomi"], "Jumla so‘zning nutqdagi ishlatilishini ko‘rsatadi.", 125, "Asosiy so‘z, izoh, misol"),
        ("«Maxsus lug‘atlar ham mavjud» jumlasida oldingi fikrga bog‘laydigan so‘zni yozing.", "ham", "Ham qo‘shimcha ma’lumot berilayotganini bildiradi.", 124, "maxsus lug‘atlar ham mavjud"),
        ("«Askiya»ning ma’nosini topish uchun qaysi lug‘at mos?", ["Izohli lug‘at","Imlo lug‘ati","Faqat familiyalar ro‘yxati"], "Izohli lug‘at so‘zning ma’nosini tushuntiradi.", 123, "izohli lug‘atlardan"),
    ])

sys.exit(finish())
