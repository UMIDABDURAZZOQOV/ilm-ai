"""11-sinf, 2-qism. Ramz, murojaat va tarixiy lug‘at."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p2", 5, "Ramz, murojaat va tarixiy lug‘at",
      "grade11/g11p2-ch05-ramz-murojaat.json", first=9)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "To‘ti hikoyatida so‘zsiz xabar",
    ("Ramzni o‘qish", "Qahramon bir harakatni boshqacha maqsadda bajarishi mumkin. Ko‘rinish va natijani qiyoslang. To‘tilarning harakati qafasdagi qushga so‘zsiz maslahat bo‘ladi.", 15, "ramzlarining ma‘nosini"),
    ("Ketma-ketlik", "Savdogar yetkazgan xabar, qushning harakati va natijani uch gapga jamlang. Qafas va parvozga ramziy izoh yozing.", 14, "to‘ti darhol jonlanib"),
    ("Ibora", "«G‘isht qolipdan ko‘chgan» nimani bildiradi?", ["Savdogar xabarni yetkazib bo‘lgan.","Aytganini ortga qaytara olmaydi."], "Ish bo‘lib o‘tgan, endi kech.", 14, "g‘isht qolipdan ko‘chgan"),
    [
        ("Savdogar nega pushaymon?", ["xabar yomon oqibat keltirdi deb o‘yladi","manzilni unutdi","yo‘ldan adashdi"], "Qushlar holatini noto‘g‘ri tushundi.", 14, "g‘isht qolipdan ko‘chgan"),
        ("Qafasdan chiqqach qush nima qildi?", ["uchdi","uxladi","yashirindi"], "To‘ti jonlanib uchgan.", 14, "to‘ti darhol jonlanib"),
        ("Qafasga zid timsol qaysi?", ["erkin parvoz","yopiq eshik","tor xona"], "Parvoz ozodlikka ishora.", 15, "ramzlarining ma‘nosini"),
        ("Iboraga mos ixcham ifoda qaysi?", ["endi kech","hali erta","tezroq kel"], "Vaziyatni qaytarib bo‘lmaydi.", 14, "g‘isht qolipdan ko‘chgan"),
        ("Maslahat qanday yetkazildi?", ["harakat bilan","maktub bilan","qo‘shiq bilan"], "Qush ko‘rgan usulga taqlid qiladi.", 15, "ramzlarining ma‘nosini")
    ])

practice(
    "Tabrik, hamdardlik va xayrlashuv",
    ("Vaziyatga mos qolip", "Tabrikda quvonch sababi va ezgu tilak, hamdardlikda qayg‘uga sheriklik, xayrlashuvda suhbatni yakunlash maqsadi yetakchi.", 25, "Tabrik va hamdardlik"),
    ("Uch murojaat", "Ijodkorning yubileyiga tabrik, yaqiniga tasalli kerak bo‘lgan kishiga hamdardlik va eshittirish oxiriga xayrlashuv yozing. Ohang farqini izohlang.", 23, "qalamining o‘tkirligi"),
    ("Hamdardlik tili", "Og‘ir kunni boshdan kechirayotgan kishiga nima yozasiz?", ["Hurmat bilan murojaat qiling.","Tantanali ifodadan saqlaning."], "Hurmatli ustoz, qayg‘ungizga sherikmiz.", 24, "Boshingizga tushgan"),
    [
        ("«Qalamining o‘tkirligi» kimga baho?", ["ijodkorga","duradgorga","haydovchiga"], "Yozuvchilik mahorati aytilgan.", 23, "qalamining o‘tkirligi"),
        ("«Qayg‘ungizga sherikmiz» qaysi nutq?", "hamdardlik", "Tasalli beriladi.", 24, "Boshingizga tushgan"),
        ("Yubileyga mos jumla qaysi?", ["Ijodingizga ravnaq tilaymiz","Qayg‘ungizga sherikmiz","Xayrli tun"], "Quvonchga tilak bildiriladi.", 25, "Tabrik va hamdardlik"),
        ("«Xayrli tun, azizlar!»da undalmani yozing.", "azizlar", "Tinglovchiga murojaat qilingan.", 25, "Tabrik va hamdardlik"),
        ("Ohangni tanlash mezoni nima?", ["vaziyat","harf soni","qog‘oz rangi"], "Nutq maqsadi vaziyatga bog‘liq.", 24, "Boshingizga tushgan")
    ])

practice(
    "Mustahkamlash. Olmosh va nutq odobi",
    ("Matn ichidagi ishora", "«Meniki»ning ma’nosi avval aytilgan ot yordamida ochiladi. Qahramonning kesatiq yoki noroziligini anglash uchun oldingi va keyingi gaplarni birga o‘qing.", 42, "Ajratilgan olmoshlar uslubiyatini"),
    ("Muloyim tahrir", "Qudalar suhbatida kim haqida so‘z ketayotganini toping. Kesatiqni betaraf jumlaga aylantiring. Murojaatni yoshi katta kishiga moslang.", 44, "murojaat bilan bog‘liq"),
    ("Maqol mazmuni", "«Ot tepkisini ot ko‘tarar»ni izohlang.", ["Ikki teng kuchni qiyoslang.","Odamlar munosabatiga ko‘chiring."], "Og‘ir sinovga unga yarasha kuchi bor kishi bardosh beradi.", 43, "Berilgan iboralar va maqollar"),
    [
        ("«Hammaning kelini ... meniki kitobga termiladi»da meniki kim?", ["kelin","kitob","qo‘shni"], "Avvalgi ot tiklanadi.", 42, "Ajratilgan olmoshlar uslubiyatini"),
        ("«Meniki» nimani anglatadi?", ["qarashlilikni","paytni","o‘rinni"], "So‘zlovchiga aloqadorlik bor.", 42, "Ajratilgan olmoshlar uslubiyatini"),
        ("Katta kishiga hurmat shakli qaysi?", ["siz","sen","men"], "Siz ehtiromni bildiradi.", 44, "murojaat bilan bog‘liq"),
        ("Kesatiqni olib tashlagan ifoda qaysi?", ["U kitob o‘qiyapti","Olima-da!","Juda bilag‘on ekan-da!"], "Fakt betaraf aytilgan.", 42, "Ajratilgan olmoshlar uslubiyatini"),
        ("Maqolda qaysi hayvon takrorlangan?", "ot", "Qiyos ot obrazi orqali berilgan.", 43, "Berilgan iboralar va maqollar")
    ])

practice(
    "Mehrobdan chayon parchasining tarixiy tili",
    ("Ikki turdagi tahrir", "Eski grammatik shaklni hozirgi ko‘rinishga almashtirish bilan tarixiy atamani izohlashni farqlang. Xonlig‘i hozir xonligi shaklida, ulamo esa bilimdon olimlar ma’nosida qo‘llangan.", 46, "ko‘hna so‘zlarning bugungi"),
    ("Reja tuzing", "A. Qodiriy parchasidan voqea, istak va unga qarshilik bildirgan qismlarni toping. Sarlavha va uch bandli reja yozing. Ko‘chma ifodani betaraf so‘zga almashtiring.", 46, "Matnga sarlavha toping"),
    ("Lug‘at tanlovi", "«Ona maqomida»dagi maqom musiqa janrimi?", ["Yonidagi ona so‘zini kuzating.","O‘rin ma’nosini sinang."], "Bu yerda maqom mavqe, o‘rin ma’nosida.", 47, "kaniz, ulamo, maqom"),
    [
        ("«Xonlig‘i»ni hozirgi shaklda yozing.", "xonligi", "Egalik shakli yangilanadi.", 46, "ko‘hna so‘zlarning bugungi"),
        ("Ulamo kimlar?", ["olimlar","xizmatchilar","elchilar"], "Bilimdon kishilar nazarda tutilgan.", 47, "kaniz, ulamo, maqom"),
        ("Maqom bu parchada nima?", ["mavqe","kuy","tezlik"], "Shaxsning o‘rni bildirilgan.", 47, "kaniz, ulamo, maqom"),
        ("«Ko‘ndalang kelmoq»ga yaqin ma’no qaysi?", ["to‘siq bo‘lmoq","qo‘llab-quvvatlamoq","quvonmoq"], "Istakka qarshilik bor.", 46, "Matnga sarlavha toping"),
        ("Reja bandlarini nima belgilaydi?", ["voqea izchilligi","harf soni","muqova"], "Har band mazmuniy bo‘lakdir.", 46, "Matnga sarlavha toping")
    ])

sys.exit(finish())
