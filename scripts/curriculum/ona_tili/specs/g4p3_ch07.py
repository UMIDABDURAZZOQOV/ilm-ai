"""4-sinf, 3-qism. Sonli birikmalar, harfiy ifodalar va loyiha."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p3", 7, "Sonli birikmalar, harfiy ifodalar va loyiha",
      "grade4/g4p3-ch07-sonli-birikmalar-loyiha.json", first=31)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Sonli birikmalar bilan hikoya yozamiz",
    ("Son va ot", "Sanoq sondan keyingi ot odatda birlikda keladi. Ikkita quyon, yettita kapalak deb yozamiz. Ikki, yetti va sakkiz sonlaridagi yonma-yon undoshlarni tushirmang.", 83, "bir xil undoshlar ketma-ket keladi"),
    ("Mening oilam", "O‘ylab topilgan oila haqida kichik hikoya yozing. Unda necha kishi borligini va farzandlardan biri nechanchi sinfda o‘qishini ayting. Sonlarni otlari bilan ko‘chiring.", 84, "mavzusida kichik hikoya tuzing"),
    ("Kapalaklarni sanaymiz", "«Uchta quyon, bitta kapalak, ikkita chumchuq»ni miqdori ortib boradigan qilib joylang.", ["Bir, ikki, uch tartibini eslayman.","Har bir son yonida o‘z otini saqlayman."], "Bitta kapalak, ikkita chumchuq, uchta quyon.", 82, "o‘sib borish tartibida joylashtirib"),
    [
        ("Qaysi son qo‘sh undosh bilan yozilgan?", ["sakkiz","sakiz","sakkizz"], "Sakkiz so‘zida ikkita k yoziladi.", 83, "bir xil undoshlar ketma-ket keladi"),
        ("«Uchta quyon, bitta kapalak, ikkita chumchuq» ichida miqdori eng kichik birikmani toping.", ["bitta kapalak","ikkita chumchuq","uchta quyon"], "Bir ikki va uchdan kichik.", 82, "o‘sib borish tartibida joylashtirib"),
        ("«Oilamizda olti kishi bor» gapidan sonni yozing.", "olti", "Necha kishi? Olti kishi.", 84, "Oilamizda 6 kishi"),
        ("«Opam to‘qqizinchi sinfda o‘qiydi» gapidagi tartib sonni yozing.", "to‘qqizinchi", "Nechanchi sinfda? To‘qqizinchi sinfda.", 84, "mavzusida kichik hikoya tuzing"),
        ("Qaysi birikma to‘g‘ri yozilgan?", ["yettita daftar","yetita daftar","yetitta daftar"], "Yetti asosidagi ikkala t ham saqlanadi, keyin -ta qo‘shiladi.", 83, "bir xil undoshlar ketma-ket keladi"),
    ])

practice(
    "Chiziqcha, maqol va tez aytish",
    ("Chiziqcha qachon kerak?", "Arab raqami bilan yozilgan tartib sondan keyin -inchi yoki -nchi o‘rniga chiziqcha qo‘yamiz. «9-dekabr» to‘qqizinchi dekabr deb o‘qiladi. «9 kun»da sanoq ma’nosi bor.", 86, "to‘qqizinchi dekabr - 9-dekabr"),
    ("Tez ayting", "«Bir ko‘k turp, ko‘k turp yonida to‘rt tup turp» jumlasini avval sekin, keyin tez ayting. Sonlarni ajratib, qaysi so‘zlarga bog‘langanini ayting.", 87, "Bir ko‘k turp, ko‘k turp yonida"),
    ("Qish haqida", "«Qish 3 oy davom etadi. Dekabr qishning 1-oyi» gaplaridagi raqamlarni so‘z bilan yozing.", ["Necha oy? Uch oy.","Nechanchi oyi? Birinchi oyi."], "Qish uch oy davom etadi. Dekabr qishning birinchi oyi.", 87, "Sonlarni harflar bilan yozib belgilang"),
    [
        ("Qaysi birikmada tartib son bor?", ["2-sinf","2 kishi","2 ta gul"], "2-sinf ikkinchi sinf deb o‘qiladi.", 85, "Qaysi javobda tartib son berilgan"),
        ("«Qirqinchi xonadon»ni raqam bilan yozing.", ["40-xonadon","40 xonadon","40inchi xonadon"], "Chiziqcha -inchi qo‘shimchasi o‘rniga keladi.", 86, "to‘qqizinchi dekabr - 9-dekabr"),
        ("«… o‘lchab, bir kes» maqolidagi tushib qolgan sonni so‘z bilan yozing.", "yetti", "Yetti o‘lchab, bir kes maqoli puxta o‘ylashga undaydi.", 85, "o‘lchab, bir kes"),
        ("«Bir ko‘k turp, ko‘k turp yonida to‘rt tup turp» birikmalarida sonlarni tanlang.", ["bir, to‘rt","ko‘k, tup","bir, yonida"], "Bir va to‘rt miqdorni bildiradi.", 87, "Bir ko‘k turp, ko‘k turp yonida"),
        ("«Qish 3 oy davom etadi» gapidagi raqamni so‘z bilan yozing.", "uch", "Bu yerda muddat aytilgan, tartib qo‘shimchasi kerak emas.", 87, "Sonlarni harflar bilan yozib belgilang"),
    ])

practice(
    "Do‘konda. Sotuvchi va xaridor suhbati",
    ("Miqdor va narx", "«To‘rtta daftar» mahsulot miqdorini, «ikki ming so‘m» narxni bildiradi. Har bir sonni tegishli ot bilan ayting. Savolni ham shunga mos tanlang.", 88, "Bir kishi sotuvchi, ikkinchisi xaridor"),
    ("Sahna ko‘rinishi", "Do‘stingiz bilan ikki rolni bo‘lishing. Xaridor buyum sonini, sotuvchi donasining narxini aytsin. Keyin rollarni almashtiring. Suhbatdan so‘ng son qatnashgan maqollar aytib musobaqalashing.", 89, "Kim ko‘p maqol biladi"),
    ("Savolga mos javob", "«Ikkita rangli qog‘oz va to‘rtta daftar olaman» degan xaridorga sotuvchi qanday savol bergan bo‘lishi mumkin?", ["Javobda buyum va uning miqdori bor.","Qog‘oz hamda daftar sonini so‘rash kerak."], "Nechta rangli qog‘oz va nechta daftar olasiz?", 88, "Ikkita rangli qog‘oz va to‘rtta daftar"),
    [
        ("«To‘rtta daftar»dagi sonni yozing.", "to‘rtta", "To‘rt va -ta qo‘shilib, ikki t yonma-yon keladi.", 88, "Ikkita rangli qog‘oz va to‘rtta daftar"),
        ("«Bitta daftar ikki ming so‘m» gapida narxni qanday so‘raymiz?", ["Necha so‘m?","Nechanchi daftar?","Qanday daftar?"], "So‘m pul birligi bo‘lib, narxni aniqlashga yordam beradi.", 88, "Bir kishi sotuvchi, ikkinchisi xaridor"),
        ("«Uchta qalam oldim» gapida uchta qaysi otga bog‘langan?", "qalam", "Nechta qalam? Uchta qalam.", 88, "Bir kishi sotuvchi, ikkinchisi xaridor"),
        ("«Ikkinchi xaridor kirdi» gapida songa qaysi so‘roq mos?", ["Nechanchi?","Qayerda?","Qachon?"], "Ikkinchi navbatdagi o‘rinni bildiradi.", 89, "Tartib sonlar nechanchi?"),
        ("«Bir yigitga qirq hunar oz» maqolida qirq qaysi otga bog‘langan?", "hunar", "Necha hunar? Qirq hunar.", 89, "Kim ko‘p maqol biladi"),
    ])

practice(
    "Raqamlarni so‘z bilan ifodalaymiz",
    ("Sonni harflar bilan yozish", "Murakkab sonning qismlari alohida yoziladi. 24 soat — yigirma to‘rt soat. O‘lchov birligi bilan birga o‘qib, ma’no saqlanganini tekshiring.", 90, "Vaqt birliklarini qatnashtirib"),
    ("Matn bilan ishlash", "Bir kuningizga oid uch vaqt miqdorini raqamlarda yozing. Keyin ularni so‘zga aylantiring, birliklar bilan birga ko‘chiring. Vaqtni qadrlash haqida bir gap tuzing.", 91, "Sonlarni o‘zi bog‘langan so‘z bilan birga"),
    ("Birliklarni almashtirish", "«1 asr 100 yilga teng» gapini raqamsiz yozing.", ["1 soni bir, 100 soni yuz deb o‘qiladi.","Asr va yilni o‘z soni bilan birga yozaman."], "Bir asr yuz yilga teng.", 90, "Bir asr yuz yil"),
    [
        ("«12 oy»ni so‘z bilan yozing.", "o‘n ikki oy", "O‘n va ikki ajratib yoziladi.", 90, "Vaqt birliklarini qatnashtirib"),
        ("Bir asr necha yil? Faqat sonni harflarda yozing.", "yuz", "Bir asr yuz yilga teng.", 90, "Bir asr yuz yil"),
        ("«60 santimetr»ning to‘g‘ri yozilishini tanlang.", ["oltmish santimetr","oltmishinchi santimetr","oltita santimetr"], "Uzunlik miqdori sanoq son bilan beriladi.", 92, "oltmish santimetr"),
        ("«Ikki yil-u olti oy» ifodasida oyga bog‘langan sonni yozing.", "olti", "Ikki yilga, olti oyga tegishli.", 92, "ikki yil-u olti oy"),
        ("«Yigirma to‘rt soat» qaysi raqamli ifodaga mos?", ["24 soat","24-soat","42 soat"], "Yigirma to‘rt davomiylikni bildirgan, tartibni emas.", 91, "Sonlarni o‘zi bog‘langan so‘z bilan birga"),
    ])

practice(
    "Ot va sonni taqqoslaymiz, tabriknoma yozamiz",
    ("Venn diagrammasi", "Kesishadigan ikkita doira chizing. Bir tomoniga sanog‘ini yoki tartibini bildirgan sonlarni, ikkinchisiga shaxs va narsa nomlarini yozing. Kesishgan joyga ikkalasining umumiy belgisini yozing. Har ikkisi ham mustaqil so‘z turkumidir.", 93, "Ularning umumiy xususiyatlarini toping"),
    ("Tabriknoma va tasavvur", "14-yanvar uchun tabriknoma yozing. Avval murojaat, keyin sana va bayram nomi, oxirida tilak bo‘lsin. Yana bir topshiriq uchun yangi sayyoraga nom bering va undagi uchta narsani sonlar yordamida tasvirlang.", 93, "munosabati bilan tabriknoma yozing"),
    ("Yangi sayyora", "O‘zingiz kashf etgan sayyorani nomlab, bitta sanoq va bitta tartib son bilan tasvirlang.", ["Sayyoraga Nuriston deb nom beraman.","Nechta yo‘ldosh? Ikkita. Nechanchi yo‘ldosh? Birinchi."], "Nuristonning ikkita yo‘ldoshi bor. Birinchi yo‘ldosh oltin rangda.", 94, "Siz yangi sayyora kashf etdingiz"),
    [
        ("«Uchta yulduz» birikmasida diagrammaning son tomoniga qaysi so‘z tushadi?", "uchta", "Uchta miqdor, yulduz narsa nomi.", 93, "Ularning umumiy xususiyatlarini toping"),
        ("Ot va son uchun umumiy belgini tanlang.", ["Ikkalasi ham so‘z turkumi.","Ikkalasi ham faqat miqdor bildiradi.","Ikkalasi ham kim? so‘rog‘iga javob beradi."], "Ot nomni, son sanoq yoki tartibni bildiradigan so‘z turkumidir.", 93, "Ularning umumiy xususiyatlarini toping"),
        ("Tabriknomada qaysi gap tilakni ifodalaydi?", ["Sizga quvonch tilayman!","Aziz do‘stim!","Bugun 14-yanvar."], "Tilayman fe’li yaxshi istakni bildiradi.", 93, "munosabati bilan tabriknoma yozing"),
        ("«Baland, qizil, ikkita, viqorli» qatorida ortiqcha so‘zni yozing.", "ikkita", "Ikkita son, qolganlari sifat.", 94, "qatordagi bitta ortiqchasini toping"),
        ("«O‘quvchi, o‘nta, beshinchi, yuzta» qatoridan otni yozing.", "o‘quvchi", "O‘quvchi shaxs nomi, qolganlari son.", 94, "qatordagi bitta ortiqchasini toping"),
    ])

sys.exit(finish())
