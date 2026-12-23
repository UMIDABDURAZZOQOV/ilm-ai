"""2-sinf, 2-qism. Oilam va tabiat haqida o‘qiyman."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p2", 3, "Oilam va tabiat haqida o‘qiyman",
      "grade2/g2p2-ch03-oila-tabiat.json", first=6)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Qaldirg‘ochning ham oilasi bor",
    ("Tutuqni o‘qi", "E’zoz so‘zida tutuq belgisi e dan keyin yoziladi. Oldingi unli cho‘ziqroq aytiladi. Tutuq belgisi alohida bo‘g‘in hosil qilmaydi.", 9, "Tutuq belgisidan oldingi"),
    ("Bobo va bola", "Bola nega qushni haydamoqchi? Bobosi nima deb javob beradi? Qush oilasi haqida ikkita gap yozing.", 7, "Qaldirg‘och - baxtning ramzi"),
    ("So‘zning ma’nosi", "«Uni e’zozlash kerak»ni sodda ayting.", ["Uni so‘zi o‘rniga qush nomini qo‘ying.","E’zozlashni asrash bilan izohlang."], "Qaldirg‘ochni asrash, unga mehr ko‘rsatish kerak.", 7, "Uni e‘zozlash kerak"),
    [
        ("Qaysi qush tilga olingan?", "qaldirg‘och", "Bobo qaldirg‘ochni aytadi.", 7, "Qaldirg‘och - baxtning ramzi"),
        ("Qush nima ramzi?", ["baxt","kuz","yomg‘ir"], "Bobo uni baxtga bog‘laydi.", 7, "Qaldirg‘och - baxtning ramzi"),
        ("E’zozda tutuq qaysi harfdan keyin?", "e", "E dan keyin keladi.", 9, "Tutuq belgisidan oldingi"),
        ("To‘g‘ri shaklni toping.", ["e’zoz","ez’oz","ezo’z"], "Tutuq e dan keyin.", 7, "Uni e‘zozlash kerak"),
        ("E’zozda nechta unli bor?", "2", "E va o.", 9, "Tutuq belgisidan oldingi")
    ])

practice(
    "Huquq so‘zini bo‘g‘inga ajratamiz",
    ("Unlini toping", "Bo‘g‘inda bitta unli bo‘ladi. Sinfda bitta, maktabda ikkita unli bor. Shuning uchun sinf bir, maktab ikki bo‘g‘in.", 25, "mak-tab, sinf, dars-lik"),
    ("Savol tuzing", "Huquq va javobgarlik so‘zlaridan birini tanlang. Kattaga savol yozing. Javobni tinglab, yangi so‘zni bo‘g‘inlab o‘qing.", 21, "Dadajon, javobgarlik"),
    ("Huquq", "Huquq so‘zida nechta bo‘g‘in bor?", ["Ikkita u ni toping.","Hu-quq deb ayting."], "Ikki bo‘g‘in.", 22, "Huquq so‘zi necha"),
    [
        ("Huquqdagi unli harfni yozing.", "u", "U ikki marta keladi.", 22, "Huquq so‘zi necha"),
        ("Sinf nechta bo‘g‘in?", "1", "Faqat i bor.", 25, "mak-tab, sinf, dars-lik"),
        ("Maktabni bo‘ling.", ["mak-tab","ma-ktab","makt-ab"], "Mak va tab deyiladi.", 25, "mak-tab, sinf, dars-lik"),
        ("Huquqni bo‘ling.", ["hu-quq","huq-uq","h-uquq"], "Hu va quq.", 22, "Huquq so‘zi necha"),
        ("«Javobgarlik nima» oxiriga qaysi belgi kerak?", ["so‘roq","nuqta","vergul"], "Izoh so‘ralgan.", 21, "Dadajon, javobgarlik")
    ])

practice(
    "Qushlar nega uchib ketadi?",
    ("Ko‘chirish", "Satrga sig‘magan so‘zni bo‘g‘in chegarasida bo‘ling. Bir tovushni bildirgan sh ni ajratmang. Qush-lar deb ko‘chiring.", 35, "Bo‘g‘in ko‘chirishdagi"),
    ("Kuzgi xabar", "Bolaning savoliga ota nomidan javob bering. Nega faqat ayrim qushlar deyilganini o‘ylang. Javobdagi bir so‘zni ko‘chirishga bo‘ling.", 33, "Ayrim qushlar qishning"),
    ("So‘zni bo‘ling", "Uchib so‘zini qayerdan ko‘chirish mumkin?", ["U-chib deb bo‘g‘inlang.","Yakka u ni satrda qoldirib bo‘lmaydi."], "Uchib so‘zini keyingi satrga butun yozing.", 33, "uzoqlarga uchib"),
    [
        ("Matnda qushlar nimaga chiday olmaydi?", ["sovuqqa","quyoshga","yomg‘irpo‘shga"], "Qish sovug‘i tilga olingan.", 33, "Ayrim qushlar qishning"),
        ("«Ayrim» qaysi ma’noda?", ["ba’zi","hamma","hech biri"], "Bir qismi aytilgan.", 33, "Ayrim qushlar qishning"),
        ("To‘g‘ri ko‘chirishni toping.", ["qush-lar","qus-hlar","q-ushlar"], "Sh bo‘linmaydi.", 35, "Bo‘g‘in ko‘chirishdagi"),
        ("Uchib nechta bo‘g‘in?", "2", "U-chib.", 33, "uzoqlarga uchib"),
        ("Satrda yakka unli qoladimi?", ["yo‘q","ha","doim"], "Yakka harf qoldirilmaydi.", 35, "Bo‘g‘in ko‘chirishdagi")
    ])

practice(
    "Jonli burchak. Parranda va yetti",
    ("Ikkita bir xil harf", "Yetti so‘zida ikkita t bor. Ularni yozuvda tushirmang. Satrga ko‘chirganda biri oldingi, biri keyingi bo‘g‘inda qoladi.", 45, "yonma-yon kelgan"),
    ("Fermada", "Sherzodning otasi tovuqni nima uchun qadrlashini ayting. Tovuq va parranda so‘zlari qatnashgan ikki gap yozing.", 46, "Bu parranda menga"),
    ("Yettini bo‘ling", "Yettini ikki bo‘g‘inga ajrating.", ["Yonma-yon t larni toping.","Ular orasidan bo‘ling."], "Yet-ti.", 46, "tovuqni yetti xazinaning"),
    [
        ("Matnda qaysi parranda bor?", "tovuq", "Sherzod tovuqlar haqida so‘raydi.", 46, "tovuqni yetti xazinaning"),
        ("Parranda so‘zida nima takrorlangan?", "r", "Ikkita r yonma-yon.", 46, "Bu parranda menga"),
        ("To‘g‘ri yozuvni tanlang.", ["yetti","yeti","yettti"], "T ikki marta yoziladi.", 45, "yonma-yon kelgan"),
        ("Yet-ti nechta bo‘g‘in?", "2", "E va i bor.", 46, "tovuqni yetti xazinaning"),
        ("Qaysi so‘zda bir xil undosh yonma-yon?", ["parranda","tovuq","ferma"], "R va r yonma-yon.", 45, "yonma-yon kelgan")
    ])

practice(
    "Nurota lolasini asraylik",
    ("Savol bilan o‘qing", "Narsa nomiga nima, belgisiga qanday, ishiga nima qildi deb savol bering. «Noyob lola»da lola nom, noyob belgi.", 60, "Qizil kitob nima"),
    ("Tabiatga mehr", "Akmalga gulni uzmaslik sababini tushuntiring. Qizil kitob va lola so‘zlarini ishlatib ikkita gap tuzing.", 60, "tabiatni asrash"),
    ("Uch so‘z", "«Akmal chiroyli gul topdi»dan narsa, belgi va harakatni toping.", ["Nima? Gul. Qanday? Chiroyli.","Nima qildi? Topdi."], "Gul, chiroyli, topdi.", 60, "bu Nurota lolasi"),
    [
        ("Akmal nima topdi?", "gul", "U lola topdi.", 60, "bu Nurota lolasi"),
        ("Nurota lolasi qanday?", ["noyob","sun’iy","qog‘oz"], "Matnda uning kamligi aytiladi.", 60, "bu Nurota lolasi"),
        ("«Qizil kitob»da rang so‘zini yozing.", "qizil", "Qanday kitob deb so‘raymiz.", 60, "Qizil kitob nima"),
        ("Qaysi ish tabiatni asraydi?", ["gulni joyida qoldirish","uzib olish","bosish"], "Noyob gul saqlanadi.", 60, "tabiatni asrash"),
        ("«Akmal gul topdi»da ishni bildirgan so‘zni yozing.", "topdi", "Nima qildi?", 60, "Qizil kitob nima")
    ])

practice(
    "Suvni tejaylik. Isrof nimani anglatadi?",
    ("Ma’noni izohlang", "Isrof qilish kerakligidan ko‘p sarflashni anglatadi. Tejash esa narsadan ehtiyojga yarasha foydalanishdir. Gapdagi vaziyat so‘z ma’nosini ochadi.", 75, "kerakli miqdordan ko‘proq"),
    ("Akmalga javob", "Suvni qanday tejashingizni ayting. Isrof va tejash so‘zlari bilan ikki gap yozing. Ular qaysi jihatdan farq qiladi?", 75, "Akmal, suvni isrof qilma"),
    ("So‘zni tanlang", "«Suvni bekorga oqizmadim»ni bir fe’l bilan ixchamlang.", ["Behuda sarflanmaganini anglang.","Tejamoq fe’lini o‘tgan zamonda ayting."], "Suvni tejadim.", 77, "so‘zlarning ma‘nosini"),
    [
        ("Buvi nimani isrof qilmaslikni aytdi?", "suvni", "Akmalga suv haqida gapirdi.", 75, "Akmal, suvni isrof qilma"),
        ("Keragidan ortiq sarflash nima?", "isrof", "Keraksiz sarf nazarda tutilgan.", 75, "kerakli miqdordan ko‘proq"),
        ("Tejashga misol qaysi?", ["Jo‘mrakni yopdim","Suvni oqizib ketdim","Idishni toshirdim"], "Suv behuda ketmaydi.", 75, "kerakli miqdordan ko‘proq"),
        ("«Suvni tejadim»da harakat so‘zini yozing.", "tejadim", "Nima qildim deb so‘raymiz.", 77, "so‘zlarning ma‘nosini"),
        ("Buvi qanday gap aytdi?", ["buyruq gap","so‘roq gap","darak gap"], "Qilma so‘zi undashni bildiradi.", 75, "Akmal, suvni isrof qilma")
    ])

sys.exit(finish())
