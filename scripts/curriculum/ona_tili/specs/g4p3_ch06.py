"""4-sinf, 3-qism. Sanoq va tartib sonlarni ajratish."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p3", 6, "Sanoq va tartib sonlarni ajratish",
      "grade4/g4p3-ch06-sanoq-tartib-sonlar.json", first=24)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Son nimani bildiradi?",
    ("Nomi, belgisi, sanog‘i", "«Beshta yangi daftar» birikmasida daftar narsaning nomi, yangi uning belgisi, beshta esa sanog‘i. Sanoq bildirgan son necha?, nechta?, qancha? so‘roqlariga javob beradi.", 66, "Shaxs va narsaning sanog‘ini bildirgan so‘zlar son deyiladi"),
    ("Sinfimiz ro‘yxati", "Sinfdagi doska, parta va stullarni sanang. Har biri haqida son qatnashgan gap yozing. Sinfdoshingizga shu gap bo‘yicha savol bering.", 67, "Sinf xonasida nechta doska bor"),
    ("Daftarlarni sanaymiz", "«Javonda beshta yangi daftar bor» gapidagi sonni toping.", ["Narsa nomini topaman. Daftar.","Nechta daftar? Beshta. Qanday daftar? Yangi."], "Beshta son, yangi sifat, daftar ot.", 66, "Shaxs va narsaning sanog‘ini bildirgan so‘zlar son deyiladi"),
    [
        ("«Yetti kun» birikmasida sonni yozing.", "yetti", "Necha kun? Yetti kun.", 66, "Shaxs va narsaning sanog‘ini bildirgan so‘zlar son deyiladi"),
        ("«Sinfda ikkita doska bor» gapida doska nimani bildiradi?", ["Narsaning nomini","Sanog‘ini","Rangini"], "Doska ot, ikkita son.", 67, "Sinf xonasida nechta doska bor"),
        ("«Shirin, xushbo‘y qovunlar pishdi» gapiga qaysi so‘zni qo‘shsak, aniq miqdor ma’lum bo‘ladi?", ["beshta","yirik","sariq"], "Beshta sanog‘ini bildiradi. Gapni «Beshta shirin, xushbo‘y qovun pishdi» deb tuzamiz.", 65, "Shirin, xushbo‘y qovunlar pishdi"),
        ("«Bitta bo‘ston» birikmasidagi sonni yozing.", "bitta", "Nechta bo‘ston? Bitta.", 68, "Bitta bo‘ston boladi"),
        ("«O‘n besh parta» birikmasiga qaysi savol mos?", ["Nechta parta?","Qanday parta?","Kimning partasi?"], "O‘n besh so‘zlari birgalikda partalar sonini bildiradi.", 67, "Sinf xonasida nechta doska bor"),
    ])

practice(
    "Nechta va nechanchi so‘roqlarini tanlaymiz",
    ("Ikki ustun", "Miqdorni bilish uchun nechta?, tartibni bilish uchun nechanchi? deb so‘rang. Uchta kitob miqdorni, uchinchi kitob esa tartibni bildiradi.", 69, "nechta? va nechanchi? so‘roqlariga javob"),
    ("Voqealar ketma-ketligi", "Urug‘ ekish, sug‘orish va nihol chiqishi haqida uch gap yozing. Qancha urug‘ ekilganini va nechanchi kuni nihol ko‘ringanini ayting. Sonlarni savoliga qarab ikki ustunga ajrating.", 70, "Tuzgan hikoyangizda son qatnashsin"),
    ("Kun va sana", "«Qirq kun» va «yigirma ikkinchi iyun»dagi sonlarga savol bering.", ["Necha kun? Qirq kun. Bu vaqt miqdori.","Iyun oyining nechanchi kuni? Yigirma ikkinchi."], "Qirq sanoqni, yigirma ikkinchi tartibni bildiradi.", 69, "Qirq kun Yigirma ikkinchi iyun"),
    [
        ("«To‘rtta qalam»ga mos savol qaysi?", ["Nechta qalam?","Nechanchi qalam?","Qanday qalam?"], "To‘rtta qalamlarning miqdorini bildiradi.", 69, "nechta? va nechanchi? so‘roqlariga javob"),
        ("«Beshinchi dars»dagi songa mos so‘roqni tanlang.", ["Nechanchi?","Nechta?","Qancha?"], "Darsning tartibi ko‘rsatilgan.", 69, "nechta? va nechanchi? so‘roqlariga javob"),
        ("«Ikki qo‘l qilgan ishni bir qo‘l qilolmas» maqolida qaysi ot ikkala son bilan bog‘langan?", "qo‘l", "Ikki qo‘l va bir qo‘l birikmalarida ot bir xil.", 70, "Maqollardagi sonlarni aniqlab"),
        ("«Uchta urug‘ ekdim. To‘rtinchi kuni nihol chiqdi» matnidan tartibni bildirgan so‘zni yozing.", "to‘rtinchi", "Nechanchi kuni? To‘rtinchi kuni.", 70, "Tuzgan hikoyangizda son qatnashsin"),
        ("«Qirq kun»dagi miqdorni so‘z bilan yozing.", "qirq", "Qirq kunning sanog‘ini ko‘rsatadi.", 69, "Qirq kun Yigirma ikkinchi iyun"),
    ])

practice(
    "She’rda son va unga bog‘langan so‘z",
    ("O‘lchovni toping", "«Yetti quloch» birikmasida yetti miqdor, quloch esa uzunlikni o‘lchash birligi. She’rda so‘zlar o‘rni almashsa ham necha quloch? deb so‘raymiz.", 71, "Yetti quloch - bo‘yi, en - ikki quloch"),
    ("Aniq va taxminiy miqdor", "«O‘n masal» aniq sonni bildiradi. «O‘nga yaqin masal» esa miqdorni taxminan aytadi. Matndan ko‘chirganda yaqin so‘zini tushirib qoldirmang.", 72, "o‘nga yaqin masal"),
    ("Bo‘yi bilan eni", "Yog‘ochning bo‘yi yetti quloch, eni ikki quloch. Ikkala o‘lchovni yozing.", ["Bo‘yi necha quloch? Yetti quloch.","Eni necha quloch? Ikki quloch."], "Bo‘yi — yetti quloch. Eni — ikki quloch.", 71, "Yetti quloch - bo‘yi, en - ikki quloch"),
    [
        ("«Yetti quloch»dagi o‘lchov birligini yozing.", "quloch", "Yetti qancha ekanini, quloch esa o‘lchov birligini ko‘rsatadi.", 71, "Yetti quloch - bo‘yi, en - ikki quloch"),
        ("«Eni ikki quloch» gapida sonni yozing.", "ikki", "Necha quloch? Ikki quloch.", 71, "Yetti quloch - bo‘yi, en - ikki quloch"),
        ("Qaysi birikmada miqdor taxminan berilgan?", ["o‘nga yaqin masal","o‘n masal","bitta masal"], "Yaqin so‘zi taxminni bildiradi.", 72, "o‘nga yaqin masal"),
        ("«Qosim ismli bir o‘g‘li bor edi» gapidan son bilan unga bog‘langan so‘zni toping.", ["bir o‘g‘li","Qosim ismli","bor edi"], "Bir so‘zi o‘g‘ilning sanog‘ini bildirgan.", 72, "Qosim ismli bir o‘g‘li"),
        ("«Besh metr mato oldim» gapida necha metr? savoliga son va birlik bilan javob bering.", "besh metr", "Sonni o‘lchov birligi bilan birga ko‘chiramiz.", 72, "Sonlarni o‘zi bog‘langan so‘z bilan birga ko‘chiring"),
    ])

practice(
    "Sanoq va tartib. Nechta sham, nechanchi sham?",
    ("Ikki ma’no", "Sanoq son narsalarning miqdorini, tartib son esa ketma-ketlikdagi o‘rnini bildiradi. O‘nta shamni sanaymiz, o‘ninchi shamni qatordan ko‘rsatamiz.", 73, "Sonlar narsalarning joylashish tartibini"),
    ("Xarid suhbati", "Xaridor va sotuvchi bo‘lib suhbatlashing. Mahsulot miqdorini, bitta mahsulot narxini va jami narxni ayting. So‘ng son qatnashgan to‘rtta maqol eslab, sonlar ostini chizing.", 74, "mahsulotlarning narxi va miqdorini"),
    ("Shamlarni farqlash", "«Beshta shamdan ikkinchi shamni yoqdim» gapida sonlarning turini toping.", ["Nechta sham? Beshta. Bu jami miqdor.","Nechanchi sham? Ikkinchi. Bu tanlangan o‘rin."], "Beshta sanoq son, ikkinchi tartib son.", 73, "She‘rdagi sonlarni aniqlang"),
    [
        ("«O‘ninchi sham»dagi son qaysi turga kiradi?", ["Tartib son","Sanoq son","Sifat"], "Nechanchi? so‘rog‘iga javob bo‘ladi.", 73, "Sonlar narsalarning joylashish tartibini"),
        ("«Uchta sham yondi» gapidan sanoq sonni yozing.", "uchta", "Uchta shamning miqdorini bildiradi.", 73, "She‘rdagi sonlarni aniqlang"),
        ("«Ikki daftar oldim. Biri ming so‘m» matnida narxni ifodalagan birikma qaysi?", ["ming so‘m","ikki daftar","daftar oldim"], "Necha so‘m? Ming so‘m.", 74, "mahsulotlarning narxi va miqdorini"),
        ("«Yetti o‘lchab, bir kes» maqolidagi sonlarni toping.", ["yetti, bir","yetti, kes","o‘lchab, bir"], "Yetti va bir son, qolganlari harakat bildiradi.", 74, "son qatnashgan maqollardan"),
        ("«To‘rtta kitobdan uchinchi kitobni oldim» gapidan tartib sonni yozing.", "uchinchi", "Olingan kitobning o‘rni aytilgan.", 73, "Sonlar narsalarning joylashish tartibini"),
    ])

practice(
    "Tartib sonlarni yasash va tahlil qilish",
    ("Qanday yasaymiz?", "Undoshdan keyin -inchi, unlidan keyin -nchi qo‘shing. To‘rt + inchi = to‘rtinchi. Yetti + nchi = yettinchi. «7-qator» yozuvida chiziqcha tartib qo‘shimchasi o‘rnida kelgan.", 76, "chiziqcha o‘rnida qaysi qo‘shimcha"),
    ("Tahlil rejasi", "So‘roq bering, so‘z turkumini va sonning ma’no turini ayting. Asos va qo‘shimchani ajrating. Qaysi otga qanday bog‘langanini ko‘rsating.", 75, "Sonni tahlil qilish tartibi"),
    ("Teatrda", "«Teatrda yettinchi qatorda o‘tirdim» gapidagi sonni tahlil qiling.", ["Nechanchi qatorda? Yettinchi. Bu tartib son.","Yetti + nchi. Son qatorda so‘zidan oldin kelib, unga alohida bog‘lovchi qo‘shimchasiz bog‘langan."], "Yettinchi qatorda. Sonning asosi yetti, tartib qo‘shimchasi -nchi.", 75, "Teatrda yettinchi qatorda"),
    [
        ("«9-qator»dagi sonni harflar bilan yozing.", "to‘qqizinchi", "To‘qqiz undosh bilan tugaydi, -inchi qo‘shiladi.", 76, "Raqamlarni so‘z bilan yozib ko‘chiring"),
        ("«Ikkinchi»dagi tartib yasovchini chiziqchasiz yozing.", "nchi", "Ikki unli bilan tugaydi. Ikki + nchi.", 76, "chiziqcha o‘rnida qaysi qo‘shimcha"),
        ("«Men to‘rtinchi sinfda o‘qiyman» gapida son qaysi so‘zga bog‘langan? Gapdagi shaklini yozing.", "sinfda", "Nechanchi sinfda? To‘rtinchi sinfda.", 75, "Sonni tahlil qilish tartibi"),
        ("«204-xona»ni so‘z bilan yozing.", ["ikki yuz to‘rtinchi xona","ikki yuz to‘rt xona","ikki yuzinchi to‘rt xona"], "Tartib qo‘shimchasi oxirgi songa qo‘shiladi.", 76, "Raqamlarni so‘z bilan yozib ko‘chiring"),
        ("«Yettinchi»ning asosi qaysi?", ["yetti","yett","yettin"], "Yetti so‘ziga -nchi qo‘shilgan.", 75, "Teatrda yettinchi qatorda"),
    ])

practice(
    "Sana, vaqt va sonli rebus",
    ("Bayram sanasi", "«1-yanvar — Yangi yil» yozuvida chiziqcha tartibni ifodalaydi. Oy nomi kichik harf bilan, bayram nomining birinchi so‘zi bosh harf bilan boshlanadi.", 79, "Umumxalq bayramlari nomini ko‘chirib yozing"),
    ("Sonli rebus", "Raqamni so‘z bilan o‘qib, yonidagi harflarga qo‘shing. «3 + qun» birikmasidan uchqun hosil bo‘ladi. «5 + ik»ni yeching va hosil bo‘lgan ot qatnashgan gap yozing.", 77, "“Sonli rebus” o‘yini"),
    ("Yil va oy", "«Bir yil o‘n ikki oy. Dekabr yilning o‘n ikkinchi oyi» gaplaridagi sonlarni taqqoslang.", ["Necha oy? O‘n ikki oy.","Nechanchi oy? O‘n ikkinchi oy."], "O‘n ikki sanoq, o‘n ikkinchi tartib.", 78, "Berilgan vaqt birliklarini davom ettiring"),
    [
        ("«Bitta eshik, birinchi eshik» juftligidan tartib sonni yozing.", "birinchi", "Nechanchi eshik? Birinchi eshik.", 77, "Nechta eshik? - Bitta eshik"),
        ("«5 + ik» rebusida raqamni harflarga almashtiring. Qaysi ot hosil bo‘ldi?", "beshik", "Besh bilan ik ni qo‘shib yozamiz.", 77, "“Sonli rebus” o‘yini"),
        ("Bir haftada necha kun bor? Sonni harflarda yozing.", "yetti", "Bir hafta yetti kundan iborat.", 78, "Berilgan vaqt birliklarini davom ettiring"),
        ("Qaysi yozuv to‘g‘ri?", ["1-yanvar — Yangi yil","1 yanvar — yangi yil","1-Yanvar — Yangi Yil"], "Chiziqcha tartibni bildiradi. Yangi so‘zi bosh harf bilan boshlanadi.", 79, "Umumxalq bayramlari nomini ko‘chirib yozing"),
        ("Yilning sakkizinchi oyi qaysi?", ["avgust","iyul","sentabr"], "Iyul yettinchi, avgust sakkizinchi, sentabr to‘qqizinchi oy.", 78, "Berilgan vaqt birliklarini davom ettiring"),
    ])

practice(
    "Til bilan quloqlar. Tinglash odobi",
    ("Masalning xulosasi", "Masalda til bir dona, quloqlar ikkita. Shu farq orqali tinglashning qadri eslatiladi. Nasihat yozayotganda fikringizni ayting va uni voqeadagi bir belgi bilan asoslang.", 80, "Kamroq gapirib, ko‘proq tinglash"),
    ("Ikki doiradan hikoya", "Ikki doira chizib, ulardan birini soatga, ikkinchisini koptokka aylantiring. Ikkala buyum bilan bitta gap tuzing. Keyin o‘ylab topgan ikki qahramoningizning tug‘ilgan sanalarini yil, oy va kun bilan yozing.", 81, "bitta gap tuzing"),
    ("Tengdoshimga nasihat", "Suhbatda nima uchun navbat kutish kerak? Ikkita gap tuzing.", ["Avval qanday yo‘l tutishni aytaman.","Keyin uning foydasini tushuntiraman."], "Do‘sting gapini tugatguncha tingla. Shunda uning fikrini yaxshiroq tushunasan.", 80, "Fikringizni 2-3 ta gap bilan ifodalab yozing"),
    [
        ("Masalda qaysi a’zo ikkita?", ["quloq","til","burun"], "Bir til va ikki quloq o‘zaro suhbatlashadi.", 80, "Kamroq gapirib, ko‘proq tinglash"),
        ("Qaysi gap masalning asosiy fikriga mos?", ["Suhbatdoshingni diqqat bilan tingla.","Doimo gapini bo‘l.","Faqat o‘zing gapir."], "Quloqlarning javobi ko‘proq tinglashga undaydi.", 80, "Fikringizni 2-3 ta gap bilan ifodalab yozing"),
        ("«-kor, -siz, -ga» qatorida qaysi qo‘shimcha so‘zlarni bog‘laydi?", ["-ga","-kor","-siz"], "-ga kelishik qo‘shimchasi. -kor ot, -siz sifat yasaydi.", 80, "So‘zlarni o‘zaro bog‘lovchi qo‘shimchalar"),
        ("«Soat yonida ikkita koptok bor» gapidan sonni yozing.", "ikkita", "Nechta koptok? Ikkita.", 81, "bitta gap tuzing"),
        ("Qahramon beshinchi mayda tug‘ilgan. Sanani qanday yozamiz?", ["5-may","5 may","5-May"], "Kun tartib bilan aytiladi. Oy nomi kichik harf bilan yoziladi.", 81, "tug‘ilgan yil, oy, kuni"),
    ])

sys.exit(finish())
