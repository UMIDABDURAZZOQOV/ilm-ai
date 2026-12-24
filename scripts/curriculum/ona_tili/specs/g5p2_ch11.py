"""5-sinf, 2-qism. Zakovat va ma’lumotlarni tahlil qilish."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 11, "Zakovat va ma’lumotlarni tahlil qilish",
      "grade5/g5p2-ch11-zakovat-tahlil.json", first=52)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "“Zakovat” uchun savol kartochkasi",
    ("Miqdor va tartib", "“Olti bilimdon”da olti miqdorni, “birinchi raund”da birinchi tartibni bildiradi. Sonni raqam bilan yozganda -ta ajratiladi, masalan, 24 ta.", 79, "yumaloq stol atrofidagi"),
    ("Jamoalar bahsi", "Teleo‘yinda bilimdonlar savol mualliflari bilan bahslashadi. Matndagi boshqa liga bahsida jamoalar bir-biri bilan bellashib, javobni yozma beradi.", 80, "Javoblar og‘zaki emas"),
    ("Savol kartochkasi", "Uch aka-ukaning har birida bittadan singil bor. Singil uchalasiga umumiy. Jami nechta farzand bor?", ["Old tomonga shart va savolni yozing.","Orqaga muallif ismi bilan yechimni yozing."], "To‘rtta. Uch aka va ularga umumiy bitta singil.", 82, "Kartochkaning bir tomoniga"),
    [
        ("“Olti bilimdon”dagi son nimani bildiradi?", ["Miqdorni","Tartibni","Rangni"], "Nechta bilimdon degan savol beriladi.", 79, "yumaloq stol atrofidagi"),
        ("Tartib sonni toping.", ["birinchi","olti","yettita"], "Birinchi nechanchi degan so‘roqqa javob.", 82, "Kartochkaning bir tomoniga"),
        ("To‘g‘ri yozuvni tanlang.", ["24 ta","24ta","24-ta"], "Raqamdan keyin -ta ajratiladi.", 82, "Kartochkaning bir tomoniga"),
        ("Matndagi liga bahsida javob qanday topshiriladi?", ["Yozma tarzda","Faqat og‘zaki","Imo bilan"], "Jamoalar o‘z javoblarini yozib beradi.", 80, "Javoblar og‘zaki emas"),
        ("Kartochka orqasiga nima yoziladi?", ["Muallif ismi va javob","Faqat savol","Jamoalarning manzili"], "Savol old tomonga joylanadi.", 82, "Kartochkaning bir tomoniga"),
    ])

practice(
    "Gadjet va internetdan foydalanish foizlari",
    ("Foizni o‘qish", "Foiz yuzdan bir ulushdir. Darslikdagi uy vazifasi qatorida o‘g‘il bolalar uchun 40%, qizlar uchun 51% berilgan. Har bir foiz o‘z guruhiga tegishli.", 84, "Infografikada qo‘llangan"),
    ("Savolning farqi", "“Internetda nimalar qilasiz?” savoliga bir nechta javob mumkin. “Eng ko‘p vaqtni nimaga sarflaysiz?” esa asosiy mashg‘ulotni so‘raydi.", 84, "eng ko‘p qismini"),
    ("Ulushni tushuntiring", "So‘rovda 100 boladan 40 tasi internetdan dars uchun foydalansa, ulush qanday yoziladi?", ["Jami 100 bo‘lgani uchun ulush 40 foiz.","Belgini songa qo‘shing."], "40%", 83, "infografika bilan tanishib"),
    [
        ("Gadjetga misol toping.", ["Planshet","Daftar","Chizg‘ich"], "Planshet ixcham texnik qurilma.", 83, "infografika bilan tanishib"),
        ("“51 foiz”ni belgi bilan yozing.", "51%", "Belgi son yonida keladi.", 84, "Infografikada qo‘llangan"),
        ("“40 foizdan” qanday yoziladi?", ["40% dan","40 %dan","40%dan"], "Qo‘shimcha belgidan ajratiladi.", 84, "Infografikada qo‘llangan"),
        ("Dars tayyorlashda qaysi ulush yuqori, 40% yoki 51%?", "51%", "51 soni 40 dan katta.", 83, "infografika bilan tanishib"),
        ("Bir nechta javobga imkon beruvchi savol qaysi?", ["Qaysi ishlar uchun internetga kirasiz?","Eng ko‘p vaqt nimaga ketadi?","Bitta asosiy maqsadingiz nima?"], "Birinchi savol barcha maqsadlarni sanashga imkon beradi.", 84, "eng ko‘p qismini"),
    ])

practice(
    "O‘yin haqidagi fikrni dalil bilan tekshirish",
    ("Raqam nimani ko‘rsatadi?", "Qiziqarli videolarni ko‘ruvchilar ikki guruhda 70% va 67%. Bu raqamlar tomoshabinlar ulushini bildiradi. Ular necha soat tomosha qilgani noma’lum.", 85, "Infografika asosida"),
    ("Ikki tomonni ko‘ring", "Matnda ayrim maktablarda o‘yin orqali dasturlash o‘rgatilishi va o‘yinga ortiqcha berilishning salbiy jihatlari keltirilgan. Har biriga bir dalil yozing.", 86, "dasturlashni o‘rgatishda"),
    ("Ikki gapdan xulosa", "“Bolalar video ko‘radi. Ular kun bo‘yi video ko‘radi.” Qaysi gap dalillangan?", ["Jadvalda video ko‘ruvchilar qayd etilgan.","Davomiylik berilmagan."], "Birinchi gap dalillangan. “Bolalar” ega, “ko‘radi” kesim.", 85, "Infografika asosida"),
    [
        ("70% va 67% haqida nima deyish mumkin?", ["Ulushlar bir-biriga yaqin.","Ulushlar aynan teng.","Biri ikkinchisidan ikki baravar katta."], "Farq uch foiz bandi.", 85, "Infografika asosida"),
        ("Jadvaldan nimani bilib bo‘lmaydi?", ["Ko‘rishga ketgan soatni","Ulushni","Qaysi ulush kattaligini"], "Vaqt o‘lchanmagan.", 85, "Infografika asosida"),
        ("Matnda maktablar o‘yindan nimani o‘rgatishda foydalangan?", ["Dasturlashni","Doira chalishni","Kulolchilikni"], "O‘quv maqsadiga misol keltirilgan.", 86, "dasturlashni o‘rgatishda"),
        ("“Odamovilik” izohini toping.", ["O‘zini odamlardan olib qochish","Atayin qilish","Aylanib yurish"], "Bu so‘z kishilarga qo‘shilmaslikni bildiradi.", 86, "odamlardan o‘zini olib"),
        ("Matnlarga mos xulosa qaysi?", ["Maqsad va me’yor ahamiyatli.","Hamma o‘yin bir xil.","Har bir o‘yin dasturlashni o‘rgatadi."], "Foydalanish usullari turli natija berishi mumkin.", 86, "dasturlashni o‘rgatishda"),
    ])

practice(
    "O‘yin nomi, sheva va sonlarni takrorlash",
    ("Nomni yozish", "To‘ptosh kabi oddiy xalq o‘yini nomi gap ichida kichik harf bilan yoziladi. Gap shaklidagi “Oq terakmi, ko‘k terak?” nomi qo‘shtirnoqqa olinadi.", 89, "O‘yin nomlarining"),
    ("Adabiy muqobil", "Satil o‘rnida chelak, pishak o‘rnida mushuk, zangi o‘rnida narvon ishlating. Shu uch so‘z qatnashgan kichik hikoya yozing.", 89, "adabiy tildagi muqobilini"),
    ("Nechanchi bor?", "“Avval ikki bor kelganman. Bugun ... kelishim.”", ["Oldingi ikki tashrifga bugungisini qo‘shing.","Navbatni tartib son bilan ayting."], "Bugun uchinchi kelishim.", 90, "Oldin ham ikki bor"),
    [
        ("Gap ichida qaysi yozuv mos?", ["to‘ptosh","to‘p tosh","to‘p-tosh"], "O‘yin nomi qo‘shib yoziladi.", 89, "O‘yin nomlarining"),
        ("“Satil”ning adabiy muqobilini yozing.", "chelak", "Ikkisi bir buyum nomi.", 89, "adabiy tildagi muqobilini"),
        ("“Pishak”ning adabiy muqobilini yozing.", "mushuk", "Adabiy tilda mushuk deyiladi.", 89, "adabiy tildagi muqobilini"),
        ("Soni aniq bo‘lmasa, qaysi shakl mos?", ["besh-oltita","uchinchi","yettita"], "Juftlangan son taxminni bildiradi.", 90, "Oldin ham ikki bor"),
        ("“Har birimizga ... tegdi”da taqsimni toping.", ["sakkiztadan","oltinchi","quloch"], "-tadan har kimga ajratilgan miqdorni bildiradi.", 90, "Oldin ham ikki bor"),
    ])

sys.exit(finish())
