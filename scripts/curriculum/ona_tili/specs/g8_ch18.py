"""8-sinf, 1-qism. Beruniy, Navoiy va yozma nazorat."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 18, "Beruniy, Navoiy va yozma nazorat",
      "grade8/g8-ch18-beruniy-navoiy.json", first=67)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Beruniy qanday dam olgan?",
    ("Ko‘chma ifoda", "Beruniy vaqtni behuda o‘tkazishni halokatga tenglaydi. Bu kuchaytirish uning vaqtni naqadar qadrlaganini anglatadi.", 133, "Bir daqiqa vaqtni behuda"),
    ("Ikki kun", "Navro‘z va o‘rim paytidagi mashg‘ulotlarni qiyoslang. Beruniy nega boshqa turdagi mehnatni dam olish deb ataganini o‘z tajribangiz bilan bog‘lang.", 133, "o‘zi uchun dam olish deb bilar"),
    ("Asosiy fikr", "Matnga vaqt haqida sarlavha tanlang.", ["Qahramonning dam olishiga e’tibor bering.","Fikrni uning so‘zi bilan tekshiring."], "«Bir daqiqaning qadri» matn g‘oyasiga mos.", 132, "BERUNIYNING DAM OLISH KUNLARI"),
    [
        ("Matnda Beruniy yiliga necha kun dam olgan? Raqam yozing.", "2", "Ikki alohida kun sanalgan.", 132, "BERUNIYNING DAM OLISH KUNLARI"),
        ("Birinchi kun qaysi bayram?", "Navro‘z", "Navro‘zi olam kirgan kun aytilgan.", 132, "BERUNIYNING DAM OLISH KUNLARI"),
        ("Ikkinchi dam olish nimaga bog‘liq?", ["o‘rimga","sayohatga","darsga"], "Bug‘doyga o‘roq tushgan vaqt tilga olingan.", 133, "o‘zi uchun dam olish deb bilar"),
        ("Bir daqiqani yo‘qotish nimaga tenglanadi?", ["halokatga","bayramga","foydaga"], "Ifoda vaqt qadrini kuchaytiradi.", 133, "Bir daqiqa vaqtni behuda"),
        ("Qaysi xulosa mos?", ["Mashg‘ulotni almashtirish ham dam beradi","Beruniy mehnatni istamagan","U faqat uxlagan"], "U dala ishidan hordiq olgan.", 133, "o‘zi uchun dam olish deb bilar"),
    ])

practice(
    "Xattotning bir nuqtasi",
    ("Teng belgilar", "Bilimdon va mohir sifatlari bitta otga bog‘langan. Ikkalasi bir xil so‘roqqa javob berib, teng bog‘langani uchun uyushiq aniqlovchilardir.", 133, "bilimdon va mohir xattotlariga"),
    ("Matnni tekshiring", "Navoiy hikoyatida xattot qaysi so‘zni buzganini yozing. Eski yozuvda nuqta tushishi oqibatini tushuntiring. So‘ng xattotga ikkita teng sifat tanlang.", 134, "Maqtanchoq xattot tushmagur"),
    ("Uyushiq aniqlovchilar", "«Ziyrak va sinchkov kotib»da qaysi so‘zlar uyushgan?", ["Qanday kotib deb so‘rang.","Va bilan bog‘langan belgilarni ajrating."], "Ziyrak va sinchkov.", 134, "Matndan uyushiq va ajratilgan bo‘laklarni"),
    [
        ("Bilimdon va mohir qaysi so‘roqqa javob?", ["qanday","qachon","qancha"], "Ular xattotning belgisini bildiradi.", 133, "bilimdon va mohir xattotlariga"),
        ("Ularni bog‘lagan so‘zni yozing.", "va", "Teng bog‘lovchi ishlatilgan.", 133, "bilimdon va mohir xattotlariga"),
        ("Asl so‘z qaysi edi?", "ko‘z", "Xattot ko‘z so‘zini ko‘chirgan.", 134, "Maqtanchoq xattot tushmagur"),
        ("Nuqta tushgach qaysi so‘z hosil bo‘ldi?", "ko‘r", "Eski yozuvda harf o‘zgargan.", 134, "Maqtanchoq xattot tushmagur"),
        ("«Ziyrak va sinchkov kotib»da hokim otni yozing.", "kotib", "Ikkala sifat kotibga bog‘langan.", 134, "Matndan uyushiq va ajratilgan bo‘laklarni"),
    ])

practice(
    "Bitta gapda sanash va izoh",
    ("Ikki aloqa", "«Ikki kishi — rikobdor bilan jilovdor — otdan tushdi» gapida ikkita nom bir-biriga teng. Ikkalasi birga oldingi ikki kishi birikmasini izohlaydi.", 135, "rikobdor bilan jilovdor"),
    ("Ovoz chiqarib o‘qing", "Izoh oldidan va keyin pauza qiling. Ikkala nomni boshqa ikkita kasb bilan almashtirib, gap asosini saqlang.", 135, "ajratilgan bo‘lakli gaplarni mos ohang"),
    ("Izohni almashtirish", "«Ikki usta — ... — ish boshladi»ni to‘ldiring.", ["Ikkita aniq kasbni tanlang.","Teng bog‘lovchini qo‘ying."], "Ikki usta — duradgor va g‘isht teruvchi — ish boshladi.", 134, "boshqa so‘z yoki birikma bilan almashtirib"),
    [
        ("Rikobdor bilan jilovdor nechta shaxs? Raqam yozing.", "2", "Ikki lavozim egasi sanalgan.", 135, "rikobdor bilan jilovdor"),
        ("Bilan o‘rnida nima ishlatish mumkin?", "va", "Bu yerda teng bog‘lanish bor.", 135, "rikobdor bilan jilovdor"),
        ("Izoh boshida nimaga rioya qilinadi?", ["pauzaga","tezlashishga","harf sanashga"], "To‘xtam izohni ajratadi.", 135, "ajratilgan bo‘lakli gaplarni mos ohang"),
        ("Izoh olib tashlansa nima qoladi?", ["Ikki usta ish boshladi","Duradgor va","Ikki va"], "Asosiy gap saqlanadi.", 134, "boshqa so‘z yoki birikma bilan almashtirib"),
        ("Ikki tire orasidagi qism nima qiladi?", ["aniqlashtiradi","inkor qiladi","savol beradi"], "Shaxslar kimligi ochiladi.", 135, "rikobdor bilan jilovdor"),
    ])

practice(
    "Sa’vaning kechikkan ehtiyoti",
    ("Sabab va oqibat", "Bayonda voqea tartibi bilan uning aytilish tartibi farq qilishi mumkin. Sa’va avval kechasi sayraydi, keyin suhbatda bundan oldingi voqeani eslaydi.", 135, "to‘rga ilinib qolgandim"),
    ("Nazorat bayoni", "Voqealarni vaqt tartibida yozing. Sa’va javobi va Ko‘rshapalak tanbehini ajrating. Ikki sarlavha tuzib, qaysi biri xulosani kuchliroq ifodalashini tushuntiring.", 136, "Matnga yana bir nechta sarlavha"),
    ("Sababni tiklash", "Sa’va nega faqat tunda sayraydi?", ["Avvalgi odatini toping.","To‘rga tushgan vaqtni aniqlang."], "U kunduzi sayrab yurganida tutilgani uchun tunda sayray boshlagan.", 135, "qafasdagi Sa‘va kechasi"),
    [
        ("Masal boshida Sa’va qayerda?", ["qafasda","bog‘da","uyada"], "Qafas derazaga osilgan.", 135, "qafasdagi Sa‘va kechasi"),
        ("U qachon tutilgan?", ["kunduzi","tunda","tongdan oldin"], "Sa’va kunduzi sayraganini eslaydi.", 135, "to‘rga ilinib qolgandim"),
        ("Savolni kim bergan?", "Ko‘rshapalak", "U Sa’vaning xonishini eshitgan.", 135, "qafasdagi Sa‘va kechasi"),
        ("Tanbehning ma’nosi qaysi?", ["Oldindan ehtiyot bo‘lish kerak","Doim kuylash kerak","Qafas keng"], "Kechikkan ehtiyot foydasizligi aytiladi.", 136, "Matnga yana bir nechta sarlavha"),
        ("Xulosani ochuvchi sarlavha qaysi?", ["Kechikkan ehtiyot","Deraza rangi","Uzun tun"], "Xato va saboq birga ifodalangan.", 136, "Matnga yana bir nechta sarlavha"),
    ])

practice(
    "Me’mor Sinon tadbiriga yozma baho",
    ("Hukm va dalil", "«U zukko» — baho. Uni asoslash uchun me’morning maqsadi va harakatini ko‘rsating. Qarshi fikrni ham matnga tayangan holda muhokama qiling.", 137, "U zukkomi yoki firibgar"),
    ("Ikki qarash", "Bolalar nimani o‘ylagani, me’mor nima qilgani va nimadan xavotirlanganini yozing. So‘ng uning usulini baholang. Vaziyatni boshqacha hal qilish yo‘lini taklif qiling.", 136, "ME‘MOR SINON TADBIRI"),
    ("Dalilni ajratish", "«Me’mor bolalarni tingladi» fikriga asos toping.", ["Bolalarning e’tirozini eslang.","Me’mor qachon to‘xtaganini tekshiring."], "U bolalar minora to‘g‘ri bo‘ldi deguncha davom etdi.", 136, "bolalar to‘g‘ri bo‘ldi"),
    [
        ("Bolalar nimani qiyshiq deb o‘yladi?", ["minorani","yo‘lni","eshikni"], "E’tiroz minora haqida.", 136, "ME‘MOR SINON TADBIRI"),
        ("Ish qachon to‘xtadi?", ["bolalar tasdiqlaganda","kech tushganda","yomg‘irda"], "Bolalar fikri o‘zgardi.", 136, "bolalar to‘g‘ri bo‘ldi"),
        ("Me’mor nimadan xavotirlangan?", ["mish-mishdan","sovuqdan","uyqudan"], "Qiyshiq degan gap tarqalishidan xavotir olgan.", 136, "ME‘MOR SINON TADBIRI"),
        ("Qaysi gap baho?", ["Menimcha, u zukko","Bolalar gapirdi","Me’mor so‘radi"], "Zukkolik muallifning bahosidir.", 137, "U zukkomi yoki firibgar"),
        ("Muqobil yechim qaysi?", ["tikligini o‘lchab ko‘rsatish","suhbatni inkor qilish","gapni takrorlash"], "O‘lchov tekshiriladigan dalil beradi.", 137, "U zukkomi yoki firibgar"),
    ])

sys.exit(finish())
