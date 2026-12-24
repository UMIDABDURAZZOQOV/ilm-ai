"""8-sinf, 1-qism. Nazm, tarixiy matn va nutq sinovi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 12, "Nazm, tarixiy matn va nutq sinovi",
      "grade8/g8-ch12-nazm-nutq.json", first=40)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Nazmning surati va ma’nosi",
    ("Shakl va mazmun", "Nazmda surat so‘zi tashqi shaklni, ma’ni esa mazmunni bildiradi. Navoiy ma’noni asos deb biladi, shakl bilan mazmun uyg‘unligini qadrlaydi.", 53, "Nazmda ham asl anga"),
    ("Bahsga tayyorgarlik", "Bir baytni tanlab, undagi fikr va ifodani ikki ustunga yozing. Insonning surati va siyrati haqida qiyosiy xulosa chiqaring.", 54, "«Suratga emas, siyratga boq»"),
    ("Sarlavha tanlash", "She’rning fikri ham, ifodasi ham muhokama qilinsa, uni qanday nomlaysiz?", ["Mazmun bildirgan so‘zni toping.","Shakl bildirgan so‘zni qo‘shing."], "«Surat va ma’ni» ikkala jihatni ham aks ettiradi.", 54, "Surat va ma‘ni"),
    [
        ("Nazm qaysi nutqqa tegishli?", ["she’riy","idoraviy","ilmiy hisobot"], "Nazm she’riy shakldir.", 53, "Nazmda ham asl anga"),
        ("Ma’ni so‘ziga yaqin so‘zni tanlang.", ["mazmun","vazn","tovush"], "Ma’ni fikrni bildiradi.", 54, "Surat va ma‘ni"),
        ("Surat bu o‘rinda nimani bildiradi?", ["shakl","joy","payt"], "Tashqi ifoda nazarda tutiladi.", 54, "Surat va ma‘ni"),
        ("Inson ichki dunyosini bildiruvchi s bilan boshlanadigan so‘zni yozing.", "siyrat", "Siyrat ichki fazilatlarni anglatadi.", 54, "«Suratga emas, siyratga boq»"),
        ("Navoiy nazmda nimani asos deb biladi?", ["ma’noni","uzunlikni","harf sonini"], "Asl so‘zi mazmunning o‘rnini ko‘rsatadi.", 53, "Nazmda ham asl anga"),
    ])

practice(
    "Zamona va tavorix tilini o‘qish",
    ("Davr tili", "Badiiy asardagi eski yozuvni aynan ko‘chirish bilan bugungi tilda qayta bayon qilish farqlanadi. Qayta bayonda hozirgi imloni ishlating.", 57, "Talaffuzi va yozilishi bugungi"),
    ("Ikki ustun", "Parchadan uchta farqli shaklni yozing. Yoniga bugungi muqobilini qo‘ying. So‘ng Hasanalining holatini o‘z so‘zlaringiz bilan tasvirlang.", 58, "yuqoridag‘i javobni eshitkan"),
    ("Joy nomi", "«Toshkand, Samarqand va Buxoro»ni hozirgi me’yorda yozing.", ["Birinchi joy nomining oxirini tekshiring.","Qolgan nomlarni saqlang."], "Toshkent, Samarqand va Buxoro.", 57, "Toshkand, Samarqand va Buxoro"),
    [
        ("Toshkandning bugungi shaklini yozing.", "Toshkent", "Bugungi joy nomi Toshkent.", 57, "Toshkand, Samarqand va Buxoro"),
        ("«Eshitkan»ni hozirgi shaklga keltiring.", "eshitgan", "Bu fe’lga -gan qo‘shiladi.", 58, "yuqoridag‘i javobni eshitkan"),
        ("«Yuqoridag‘i»ning bugungi ko‘rinishi qaysi?", ["yuqoridagi","yuqorida","yuqoriga"], "-gi belgini ifodalaydi.", 58, "yuqoridag‘i javobni eshitkan"),
        ("Aynan iqtibosda qaysi shakl saqlanadi?", ["asliyatdagi","erkin tanlangan","qisqartirilgan"], "Iqtibos matnga sodiq bo‘ladi.", 57, "Talaffuzi va yozilishi bugungi"),
        ("«Qurilg‘an»ni hozirgi me’yorda yozing.", "qurilgan", "Quril asosiga -gan qo‘shiladi.", 57, "Talaffuzi va yozilishi bugungi"),
    ])

practice(
    "Sabr haqida dalilli chiqish",
    ("Ikki xil lug‘aviy aloqa", "Ma’nodoshlar yaqin tushunchani bildiradi. Uyadoshlarni bir mavzu birlashtiradi. G‘alaba va zafar ma’nodosh, murabbiy va sportchi sportga oid uyadoshlardir.", 59, "ma‘nodosh va uyadosh so‘zlar"),
    ("Nutq sinovi", "Mashq qilishdagi sabr va natija haqida bir daqiqa gapiring. Hikmatni voqea bilan asoslang. Sherigingizdan talaffuz va so‘z tanlashingizga baho so‘rang.", 59, "Har sabrning oxiri zafar"),
    ("Takrorsiz yakun", "«Jamoa g‘alaba qozondi. Bu g‘alaba sabr mevasi»ni sayqallang.", ["Takrorni toping.","Ikkinchi o‘rinda ma’nodosh qo‘llang."], "Jamoa g‘alaba qozondi. Bu zafar sabr mevasi.", 59, "ma‘nodosh va uyadosh so‘zlar"),
    [
        ("Zafarning g bilan boshlanadigan ma’nodoshini yozing.", "g‘alaba", "Ikkisi ham yutuqni ifodalaydi.", 59, "ma‘nodosh va uyadosh so‘zlar"),
        ("Qaysi juftlik sport uyasiga kiradi?", ["stadion va murabbiy","qalam va yomg‘ir","bulut va daftar"], "Ikkisi ham sportga daxldor.", 59, "ma‘nodosh va uyadosh so‘zlar"),
        ("Sabrga dalil qaysi?", ["Har kuni mashq qildim","Bir urinishda tashladim","Mashqdan qochdim"], "Davomlilik sabrni ko‘rsatadi.", 59, "Har sabrning oxiri zafar"),
        ("Tinglovchi nimani qayd etadi?", ["talaffuz va uslubni","qog‘oz narxini","faslni"], "Og‘zaki ijro baholanadi.", 60, "Guruhdoshingiz o‘qiyotgan matnni"),
        ("Mavzuga mos yakun qaysi?", ["Tinimsiz mashq samara berdi","Maydon keng edi","Uyim uzoq"], "Xulosa sabr va natijani bog‘laydi.", 59, "Har sabrning oxiri zafar"),
    ])

practice(
    "Og‘zaki javobni baholash",
    ("Uch mezon", "Tovush yoki urg‘u buzilishi talaffuzga, hududiy shakl dialektga, noo‘rin so‘z tanlash uslubga tegishli. Sheva o‘z muhitida tabiiy, adabiy chiqishda umumiy me’yor tanlanadi.", 60, "talaffuzga doir xato"),
    ("Tejamkorlik haqida so‘zlang", "Ehtiyoj va isrof farqini bir voqea bilan tushuntiring. Tinglovchi siz ishlatgan iborani aynan qayd etib, kamchilik turini asoslasin.", 60, "Ehtiyoj va isrof"),
    ("Xatoni aniqlash", "«Men suvni tejamkorlik qildim» jumlasini tekshiring.", ["So‘zlarning bog‘lanishini sinang.","Suvni so‘ziga mos fe’l tanlang."], "Uslubiy xato bor. Men suvni tejadim.", 60, "Og‘zaki nutq xatoliklari ustida ishlash"),
    [
        ("Urg‘uni noto‘g‘ri qo‘yish nimaga taalluqli?", ["talaffuzga","uslubga","rejaga"], "Urg‘u og‘zaki me’yordir.", 60, "talaffuzga doir xato"),
        ("Hududiy so‘z qaysi guruhda tekshiriladi?", ["dialektal","uslubiy","ishoraviy"], "Sheva hudud bilan bog‘liq.", 60, "talaffuzga doir xato"),
        ("Noo‘rin so‘z tanlash qanday xato?", ["uslubiy","imloviy","ishoraviy"], "Uslubda so‘zning mosligi tekshiriladi.", 60, "Og‘zaki nutq xatoliklari ustida ishlash"),
        ("Isrofga misol qaysi?", ["Suvni behuda oqizish","Jo‘mrakni yopish","Yetarli suv olish"], "Keragidan ortiq sarflangan.", 60, "Ehtiyoj va isrof"),
        ("«Suvni ...» gapini tejamkorlik ma’nosida tugating.", ["tejadim","tejamkor bo‘ldim","tejamkorlik"], "Fe’l tushum kelishigidagi so‘zni boshqaradi.", 60, "Og‘zaki nutq xatoliklari ustida ishlash"),
    ])

practice(
    "Nafs o‘lchovi va nutqni tuzatish",
    ("Tuzatishni asoslash", "Avval aytilgan shaklni, so‘ng me’yoriy variantni keltiring. Tuzatish sababini tushuntirib, butun gapni qayta ayting.", 60, "Xatoning yechimini toping"),
    ("Insof mezoni", "Avloniy matnidagi o‘lchovni o‘z so‘zlaringiz bilan sharhlang. O‘zingizga istamagan muomalani boshqa kishiga qilish haqida xulosa chiqaring. Oldingi chiqishingizdagi xatoni ham tuzating.", 61, "Nafs o‘lchovi haqiqiy"),
    ("Eski shakldan yangi bayonga", "«Buyuk bir fazilatdur»ni bugungi tilda ayting.", ["Kesim oxirini kuzating.","Bugungi bog‘lamani tanlang."], "Buyuk bir fazilatdir.", 61, "Abdulla Avloniy, «Turkiy guliston yoxud axloq»"),
    [
        ("Muomala uchun matnda qanday mezon bor?", ["o‘ziga ravo ko‘rish","ovoz balandligi","so‘z uzunligi"], "Inson boshqaga qiladigan ishini o‘ziga qiyoslaydi.", 61, "Nafs o‘lchovi haqiqiy"),
        ("Parcha muallifining familiyasini yozing.", "Avloniy", "Asar Abdulla Avloniyga tegishli.", 61, "Abdulla Avloniy, «Turkiy guliston yoxud axloq»"),
        ("«Ila»ning bugungi keng ishlatiladigan muqobili qaysi?", ["bilan","lekin","gacha"], "Ila birgalik yoki vositani bildiradi.", 61, "Nafs o‘lchovi haqiqiy"),
        ("«Fazilatdur»ning bugungi shaklini yozing.", "fazilatdir", "Bog‘lama -dir shaklida keladi.", 61, "Abdulla Avloniy, «Turkiy guliston yoxud axloq»"),
        ("Tuzatishdan keyin nima qilish foydali?", ["gapni qayta aytish","xatoni yashirish","sababni tashlash"], "To‘g‘ri shakl mashq qilinadi.", 60, "Xatoning yechimini toping"),
    ])

sys.exit(finish())
