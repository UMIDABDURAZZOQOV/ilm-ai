"""10-sinf, 1-qism. Til tarixi va til ekologiyasi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 14, "Til tarixi va til ekologiyasi",
      "grade10/g10-ch14-til-ekologiyasi.json", first=40)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "So‘zning qadri va kelib chiqishi",
    ("So‘z va mas’uliyat", "So‘zshunos so‘zni o‘rganadi, so‘zchi so‘zlaydi. Umumiy asosga turli qo‘shimchalar qo‘shilishi boshqa-boshqa ma’no beradi. Tarixiy kelib chiqish haqidagi taxmin esa alohida dalil talab qiladi.", 92, "So‘zshunos va so‘zchi so‘zlarini"),
    ("Kuzatuv daftari", "Erkin Vohidovning so‘z tarixi haqidagi kuzatuvini o‘qing. Uchta yasama so‘z topib asosini ajrating. So‘zlovchi nega ifodasiga mas’ul ekanini yozing.", 93, "yasama so‘zlar ro‘yxatini"),
    ("Qadr va qiymat", "«So‘zning qadrini biling»da qadr pul miqdorimi?", ["Oltin bilan qiyosni toping.","Ma’naviy ahamiyatni ajrating."], "Bu yerda qadr so‘zning inson uchun ahamiyatini bildiradi.", 92, "So‘z qiymatiga emas"),
    [
        ("Ikki nomning umumiy asosi nima?", "so‘z", "So‘zchi va so‘zshunos bir asosdan.", 92, "So‘zshunos va so‘zchi so‘zlarini"),
        ("So‘zni tadqiq qiluvchiga mos nom qaysi?", ["so‘zshunos","tinglovchi","xattot"], "-shunos bilim sohasini bildiradi.", 92, "So‘zshunos va so‘zchi so‘zlarini"),
        ("Nima pul bilan o‘lchanmaydi?", ["so‘zning qadri","qog‘oz narxi","kitob bahosi"], "Muallif ma’naviy qadr haqida gapiradi.", 92, "So‘z qiymatiga emas"),
        ("«Gulchi»da asosni yozing.", "gul", "-chi shaxs otini yasagan.", 93, "yasama so‘zlar ro‘yxatini"),
        ("So‘zlar ohangdosh bo‘lsa, kelib chiqishi birligi isbotlanadimi?", ["yo‘q","ha","har doim"], "Tarixiy dalil ham zarur.", 93, "yasama so‘zlar ro‘yxatini")
    ])

practice(
    "Yumshoq ifoda va tagma’no",
    ("Vaziyat va ma’no", "Og‘ir xabarni tinglovchiga yumshoqroq yetkazish uchun ma’nodosh ifoda tanlanadi. Tagma’noni bilish uchun kim gapirayotgani va vaziyatni hisobga oling.", 96, "tagma‘nolarni izohlang"),
    ("Ikki uslub", "Vafot haqida xabar beruvchi ikki ifodani qiyoslang. Qaysi biri ta’ziya vaziyatiga mosligini asoslang. So‘ng she’rdagi birlikni aniqlang.", 97, "ifodalarni aniqlab, ularga izoh"),
    ("Ehtiyotkor so‘z", "«O‘lmoq» o‘rniga muloyim ifoda tanlang.", ["Mazmunni saqlang.","Hurmatni bildiruvchi birlik toping."], "Vafot etmoq.", 100, "She‘rni o‘qing. Shoirning"),
    [
        ("So‘z ortida anglashiladigan ma’no qaysi?", ["tagma’no","urg‘u","bo‘g‘in"], "U vaziyatdan bilinadi.", 96, "tagma‘nolarni izohlang"),
        ("Yumshoq ifoda qaysi?", ["olamdan o‘tmoq","ketib qolmoq","yugurmoq"], "Olamdan o‘tmoq vafot ma’nosini yumshatadi.", 100, "She‘rni o‘qing. Shoirning"),
        ("So‘z tanlashda nima muhim?", ["suhbat vaziyati","satr soni","harf rangi"], "Vaziyat ohangni belgilaydi.", 97, "ifodalarni aniqlab, ularga izoh"),
        ("«Bedarak ketdi» har doim vafotni bildiradimi?", ["yo‘q","ha","albatta"], "Xabar yo‘qligi o‘lim tasdig‘i emas.", 96, "tagma‘nolarni izohlang"),
        ("Xabar yumshatilganda nima saqlanadi?", ["asosiy mazmun","barcha so‘zlar","harf soni"], "Ifoda o‘zgaradi.", 97, "ifodalarni aniqlab, ularga izoh")
    ])

practice(
    "Tillar taraqqiyoti va yangi so‘z loyihasi",
    ("Muqobil mezoni", "Neologizm yangi so‘zdir. Uning muqobili tushunchaning asosiy belgilarini qamrashi, gapda tabiiy ishlatilishi va boshqa tushuncha bilan chalkashmasligi kerak.", 106, "o‘zbekcha muqobil topishingiz"),
    ("Til rivoji", "Tillar soni haqidagi matnda qayd etilgan vaqtni belgilang. Tilning rivojlanishida yangi tushunchalarni nomlash qanday ahamiyatga ega ekanini muhokama qiling.", 101, "savodxonlik darajasi borasida"),
    ("Loyiha namunasi", "Skrinshot uchun muqobil taklif qiling.", ["Ekranda ko‘ringan holat saqlanishini ayting.","Taklifni gapda sinang."], "Ekran tasviri. Men ekran tasvirini saqladim.", 106, "lokatsiya fleshka onlayn"),
    [
        ("Yangi so‘z qanday ataladi?", "neologizm", "Bu tilga yangi kirgan birlik.", 106, "o‘zbekcha muqobil topishingiz"),
        ("Lokatsiya uchun joy ma’nosidagi muqobil qaysi?", ["joylashuv","tezlik","yo‘nalish"], "Obyektning o‘rni bildiriladi.", 106, "lokatsiya fleshka onlayn"),
        ("Muqobilni qanday sinaysiz?", ["gapda qo‘llab","harf sanab","nusxa olib"], "Tabiiy qo‘llanish tekshiriladi.", 106, "o‘zbekcha muqobil topishingiz"),
        ("Tillar sonini qiyoslashdan avval nimani tekshirish kerak?", ["hisob davrini","sahifa rangini","shriftni"], "Turli davr ko‘rsatkichlari farqlanadi.", 101, "savodxonlik darajasi borasida"),
        ("Yuzerga mos nom qaysi?", ["foydalanuvchi","kuzatuv joyi","ekran"], "Dasturdan foydalangan shaxs aytiladi.", 106, "lokatsiya fleshka onlayn")
    ])

practice(
    "Til ekologiyasi va xabar tahriri",
    ("Yozma me’yor", "Tez yozilgan xabarda tushgan tovushlarni tiklang, norasmiy belgilarni adabiy yozuvga almashtiring. Savol bilan iltimosni alohida gaplarga ajrating.", 108, "Quyidagi SMS xabarni"),
    ("Xabarni yangilang", "Darslikdagi xabarni muloyim salom, aniq savol va iltimos bilan qayta yozing. Matndagi sonli da’voni fikrdan ajrating va manbasini so‘rang.", 108, "Yozish madaniyati xususida"),
    ("Qisqartmani ochish", "«bugn oqwga borasami»ni tuzating.", ["Bugun va o‘qishga so‘zlarini tiklang.","So‘roq shaklini to‘liq yozing."], "Bugun o‘qishga borasanmi?", 108, "Quyidagi SMS xabarni"),
    [
        ("«Bugn»ni tuzating.", "bugun", "Ikkinchi u tiklandi.", 108, "Quyidagi SMS xabarni"),
        ("«Javop»ni tuzating.", "javob", "Oxirida b yoziladi.", 108, "Quyidagi SMS xabarni"),
        ("«Borasizmi» oxirida qaysi belgi kerak?", ["so‘roq","vergul","tire"], "Savol berilmoqda.", 108, "Yozish madaniyati xususida"),
        ("Muloyim iltimos qaysi?", ["Iltimos, javob yozing","Tez bo‘l","Hech gapirma"], "Iltimos va hurmat shakli bor.", 108, "Yozish madaniyati xususida"),
        ("Sonli da’voni tekshirish uchun nima zarur?", ["manba va sana","ohang","qofiya"], "Ma’lumotning asosi va davri muhim.", 107, "Undagi faktlarni aniqlang")
    ])

sys.exit(finish())
