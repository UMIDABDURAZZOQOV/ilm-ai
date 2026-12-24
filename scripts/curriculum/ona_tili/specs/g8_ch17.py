"""8-sinf, 1-qism. Matn lug‘ati va ajratilgan bo‘laklar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 17, "Matn lug‘ati va ajratilgan bo‘laklar",
      "grade8/g8-ch17-lugat-ajratish.json", first=62)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ibn Sino sinoviga shaxsiy munosabat",
    ("Dalilli munosabat", "Avval fikringizni ayting, keyin uni qahramon harakati bilan asoslang. Ikki holatni qiyoslashda ammo yoki esa yordam beradi.", 113, "Matnga shaxsiy munosabatingizni"),
    ("Shaxsiy fikr bahsi", "Nabotot va hakim so‘zlarini izohlang. Ibn Sino ikki bolaga nima sababdan turlicha munosabat bildirganini yozing. Uning qaroriga baho bering.", 112, "Shu o‘n kun orasida nabotot"),
    ("Qiyos", "Ikki o‘quvchining kuzatuvini bir gapda qiyoslang.", ["Birinchisi nimani o‘rganmaganini toping.","Ikkinchisining javobini eslang."], "Birinchi bola o‘simliklarni faqat to‘pladi, ikkinchisi esa ularning xususiyatlarini o‘rgandi.", 112, "ikkinchi bola yetib kelib"),
    [
        ("Nabotot nima?", ["o‘simliklar dunyosi","hayvonlar dunyosi","tog‘ jinslari"], "So‘z o‘simliklarni bildiradi.", 112, "Shu o‘n kun orasida nabotot"),
        ("Hikoyada hakim kim?", ["Ibn Sino","Navoiy","Ulug‘bek"], "U shogirdlarni sinaydi.", 112, "ikkinchi bola yetib kelib"),
        ("Qiyosdagi qarshilanishga mos so‘z qaysi?", ["ammo","chunki","uchun"], "Ammo zid holatlarni ulaydi.", 113, "Matnga shaxsiy munosabatingizni"),
        ("Ikkinchi bolaning bilimiga nima dalil?", ["savollarga javobi","kiyimi","yoshi"], "Javoblar kuzatganini ko‘rsatadi.", 112, "ikkinchi bola yetib kelib"),
        ("Qaysi jumla baho?", ["Menimcha, sinov o‘rinli edi","Ikki bola keldi","Bir kun o‘tdi"], "Menimcha shaxsiy fikrga ishora qiladi.", 113, "Matnga shaxsiy munosabatingizni"),
    ])

practice(
    "Dorug‘a huzuridagi suhbat lug‘ati",
    ("Eskirgan birliklar", "Tarixiy so‘z o‘tmishdagi lavozim yoki buyum nomini saqlaydi. Ba’zi eski nomlarning o‘rnida esa ayni tushunchani bildiruvchi yangi so‘z ishlatiladi.", 117, "o‘rnini boshqa so‘zlarga"),
    ("Lug‘at tuzing", "Dorug‘a, taftish, azonda so‘zlarini matndagi vaziyatga mos izohlang. Qaysi biri tarixiy lavozimni bildirishini ayting.", 117, "shahar posbonlari sardori"),
    ("Talab mazmuni", "«Taftish o‘tkazishingizni so‘rayman»ni sodda ayting.", ["Taftish sababini aniqlang.","Mos muqobilni qo‘ying."], "Tekshiruv o‘tkazishingizni so‘rayman.", 117, "Sababini aytdim, janob dorug‘a"),
    [
        ("Dorug‘a kim?", ["shahar posbonlari sardori","otboqar","maktub eltuvchi"], "Shahar tartibi bilan bog‘liq lavozim.", 117, "shahar posbonlari sardori"),
        ("Taftishga t bilan boshlanadigan muqobil yozing.", "tekshiruv", "Holatni aniqlash nazarda tutilgan.", 117, "Sababini aytdim, janob dorug‘a"),
        ("«Bugun azonda» qanday ma’noda?", ["erta tongda","peshinda","kechqurun"], "Vaqt ko‘rsatilgan.", 117, "shahar posbonlari sardori"),
        ("Tarixiy lavozimni tanlang.", ["dorug‘a","tong","yo‘l"], "Lavozim eski ijtimoiy tuzumga xos.", 117, "o‘rnini boshqa so‘zlarga"),
        ("So‘rayman so‘zi qanday niyatni bildiradi?", ["iltimosni","inkorni","hayratni"], "Suhbatdoshdan tekshirish so‘ralgan.", 117, "Sababini aytdim, janob dorug‘a"),
    ])

practice(
    "She’rdagi izohni ohang bilan ajratish",
    ("Izoh oldidagi to‘xtam", "Oldingi umumiy so‘zni aniq nomlar bilan sharhlaganda izohni ajratib o‘qing. Kuchli to‘xtam yozuvda tire bilan ko‘rsatilishi mumkin.", 122, "Ajratilgan bo‘laklarda ohang"),
    ("Ikki guruh", "«Yurak va aql tortishdi» hamda «Ikki kuch bor — yurak va aql» gaplarini qiyoslang. Sanash va izohlash joylarini belgilang.", 123, "uyushiq va ajratilgan bo‘lakli gaplarni"),
    ("Ikki kuch", "«Ikki kuch bor»dan keyingi izohni qanday o‘qiysiz?", ["Umumiy ma’noni toping.","Izoh oldidan pauza qiling."], "Ikki kuch bor — yurak va aql.", 122, "Ikki kuch bor – Yurak va aql"),
    [
        ("Nima izohlangan?", ["ikki kuch","va","bor"], "Yurak va aql kuchlarni nomlaydi.", 122, "Ikki kuch bor – Yurak va aql"),
        ("Kuchli pauzani misolda qaysi belgi bildiradi?", "tire", "Izoh oldidan tire qo‘yilgan.", 122, "Ajratilgan bo‘laklarda ohang"),
        ("Yurak bilan aqlni nima bog‘lagan?", "va", "Bu teng bog‘lovchi.", 122, "Ikki kuch bor – Yurak va aql"),
        ("«Yurak va aql tortishdi»da ular qanday egalar?", ["uyushiq","ajratilgan","egasiz"], "Ikkalasi bitta kesimga teng bog‘langan.", 123, "uyushiq va ajratilgan bo‘lakli gaplarni"),
        ("Ajratilgan qismni o‘qishda nima muhim?", ["ohang va pauza","harflarni sanash","barcha so‘zni cho‘zish"], "Pauza izoh chegarasini bildiradi.", 122, "Ajratilgan bo‘laklarda ohang"),
    ])

practice(
    "Uyushish va izohni ajratish sinovi",
    ("Tenglik yoki izoh", "Uyushiq bo‘laklar bir vazifada teng keladi. Ajratilgan izoh avvalgi bo‘lakni qayta nomlaydi yoki aniqlashtiradi.", 124, "Ajratilgan va uyushiq bo‘lakli gaplarning farqi"),
    ("Nazorat", "Bir gapda ikki do‘stingizni sanang. Ikkinchi gapda bitta do‘stingizni avval munosabati, keyin ismi bilan atang. Belgilarni qo‘yib, sababini yozing.", 124, "NAZORAT ISHI VA TAHLILI"),
    ("Shaxslar soni", "«Opam va Dilnoza keldi» bilan «Opam, ya’ni Dilnoza, keldi»ni qiyoslang.", ["Birinchisida va bog‘lovchisini toping.","Ikkinchisida ya’ni izohini tekshiring."], "Birinchisida ikki kishi, ikkinchisida bir kishi bor.", 123, "ikki guruhga ajrating"),
    [
        ("«Olma va nok pishdi»da nimalar uyushgan?", ["egalar","kesimlar","hollar"], "Ikkalasi pishdi kesimiga bog‘langan.", 124, "Ajratilgan va uyushiq bo‘lakli gaplarning farqi"),
        ("Izohga ishora qiluvchi birlik qaysi?", ["ya’ni","va","yoki"], "Ya’ni aniqlashtiradi.", 124, "Ajratilgan va uyushiq bo‘lakli gaplarning farqi"),
        ("«Ukam, ya’ni Anvar, qaytdi»da nechta shaxs bor? Raqam yozing.", "1", "Anvar ukamni izohlaydi.", 123, "ikki guruhga ajrating"),
        ("«Anvar va Akmal qaytdi»da nechta shaxs bor? Raqam yozing.", "2", "Ikki ism sanalgan.", 124, "Ajratilgan va uyushiq bo‘lakli gaplarning farqi"),
        ("O‘rtadagi izoh chegarasi qanday ko‘rsatilgan?", ["ikki vergul","bitta nuqta","so‘roq"], "Izoh ikki tomondan ajratilgan.", 123, "ikki guruhga ajrating"),
    ])

practice(
    "Tushib qolgan vergulni topish",
    ("Chegarani tekshirish", "Izohni vaqtincha olib tashlab, asosiy gapni o‘qing. O‘rtaga qaytarilgan izohning ikki chegarasini ham belgilang. So‘ng ma’no bilan tekshiring.", 124, "Tinish belgilarini qo‘yib, gaplarni"),
    ("O‘z ishingizni tahrirlang", "Nazoratdagi ikkita gapda kesimni toping. Izohni qavsga olib o‘qing. Sanalayotgan mustaqil nomlarni izoh bilan adashtirmaganingizni tekshiring.", 124, "NAZORAT ISHI VA TAHLILI"),
    ("Ikkinchi vergul", "«Do‘stim, ya’ni Ali keldi»da nimani tuzatasiz?", ["Izohsiz gap do‘stim keldi.","Izoh Ali so‘zida tugaydi."], "Do‘stim, ya’ni Ali, keldi.", 123, "Tushirib qoldirilgan tinish belgilarini"),
    [
        ("Misolda izohdan oldingi so‘zni yozing.", "do‘stim", "Do‘stim izohlanadi.", 124, "Tinish belgilarini qo‘yib, gaplarni"),
        ("Ikkinchi vergul qaysi so‘zdan so‘ng?", "Ali", "Izoh shu yerda tugaydi.", 123, "Tushirib qoldirilgan tinish belgilarini"),
        ("Izohsiz gap qaysi?", ["Do‘stim keldi","Ya’ni keldi","Do‘stim ya’ni"], "Asosiy ega va kesim qoladi.", 124, "Tinish belgilarini qo‘yib, gaplarni"),
        ("«Ali va Vali» orasida yolg‘iz va oldidan vergul kerakmi?", ["yo‘q","ha","ikki vergul"], "Yakka va teng bog‘laydi.", 124, "Tinish belgilarini qo‘yib, gaplarni"),
        ("«Singlim ya’ni Lola keldi»da nechta vergul yetishmaydi? Raqam yozing.", "2", "Ya’ni Lola ikki tomondan ajratiladi.", 123, "Tushirib qoldirilgan tinish belgilarini"),
    ])

sys.exit(finish())
