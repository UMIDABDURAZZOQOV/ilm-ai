"""6-sinf, 1-qism. O‘quv yili oxirida takrorlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 13, "O‘quv yili oxirida takrorlash",
      "grade6/g6-ch13-yil-oxiri.json", first=67)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Diagrammadan xabar matniga",
    ("Ma’lumot manbasi", "Darslik diagrammasida o‘zbeklar 84,30%, tojiklar 4,90%, qozoqlar 2,40%, qoraqalpoqlar 2,20%, ruslar 2,10%, boshqa millatlar 4,10% deb berilgan. Xabarda bu qiymatlarni darslik diagrammasiga nisbat bering.", 214, "jami aholiga nisbatan"),
    ("Uch qism", "Kirishda diagramma mavzusini ayting. Asosiy qismda ikki ulushni qiyoslang. Xulosada umumiy fikr bildiring. Xabarni sherigingiz bilan tahrirlang.", 214, "Nutqingiz kirish"),
    ("Bosh harf", "“O‘zbekistonda O‘zbeklar va Tojiklar yashaydi”ni tahrirlang.", ["Davlat nomi bosh harfda qoladi.","Gap ichidagi millat nomlari kichik harfda yoziladi."], "O‘zbekistonda o‘zbeklar va tojiklar yashaydi.", 215, "millatlar nomini yozing"),
    [
        ("Qiymatlar qaysi birlikda berilgan?", ["Foizda","Tonnada","Soatda"], "Diagramma jami aholiga nisbatan ulushni beradi.", 214, "jami aholiga nisbatan"),
        ("Darslikdagi 4,90% qaysi guruhga tegishli?", ["Tojiklar","Qozoqlar","Ruslar"], "Tojiklar ulushi 4,90% deb ko‘rsatilgan.", 214, "jami aholiga nisbatan"),
        ("Gap o‘rtasida qaysi yozuv to‘g‘ri?", ["qoraqalpoqlar","Qoraqalpoqlar","QoraQalpoqlar"], "Millat nomi kichik harfda.", 215, "millatlar nomini yozing"),
        ("Raqamlarni qaysi qismda qiyoslash ma’qul?", ["Asosiy qismda","Salomlashishda","Imzo qatorida"], "Dalillar asosiy qismda yoritiladi.", 214, "Nutqingiz kirish"),
        ("Qaysi boshlanma manbani ko‘rsatadi?", ["Darslik diagrammasiga ko‘ra","Menimcha","Balki"], "Ma’lumot qayerdan olingani aytilgan.", 214, "jami aholiga nisbatan"),
    ])

practice(
    "“Rangi quv o‘chdi” va xatboshi tahriri",
    ("Ibora tarkibi", "“Rangi quv o‘chdi” iborasi yuz oqarishini bildiradi. Bu yerda quv so‘zini ayyor bilan almashtirish mazmunni buzadi. Ibora qismlarini kontekstdan ajratmang.", 215, "mantiqqa to‘g‘ri bo‘lmaydi"),
    ("Muharrir vazifasi", "“Qarz-qavola” haqidagi parchada tugallangan fikrlar chegarasini toping. To‘rt xatboshiga ajrating. Savollar oxiriga so‘roq belgisi qo‘yib, har tanlovni tushuntiring.", 216, "4 ta xatboshini aniqlang"),
    ("Ma’no tanlash", "“Xabarni eshitib rangi quv o‘chdi”ni sodda ayting.", ["Yuzdagi o‘zgarishni toping.","Iborani fe’l bilan almashtiring."], "Xabarni eshitib yuzi oqarib ketdi.", 215, "RANGI QUV O‘CHDI"),
    [
        ("“Rangi quv o‘chdi” nimani bildiradi?", ["Rangi oqardi.","Ayyorlik qildi.","Ko‘ngli to‘ldi."], "Iborada yuz rangi o‘zgaradi.", 215, "RANGI QUV O‘CHDI"),
        ("Quv o‘rniga ayyor qo‘yish nega mos emas?", ["Ibora ma’nosi buziladi.","So‘z qisqaradi.","Gap savol bo‘ladi."], "Ma’no birikma ichida aniqlanadi.", 215, "mantiqqa to‘g‘ri bo‘lmaydi"),
        ("Mashqda nechta xatboshi ajratiladi? Raqam yozing.", "4", "Matn to‘rt qismga bo‘linadi.", 216, "4 ta xatboshini aniqlang"),
        ("“Bu so‘z qanday ma’noga ega” oxiriga nima qo‘yiladi?", ["So‘roq belgisi","Vergul","Chiziqcha"], "Javob so‘ralmoqda.", 216, "4 ta xatboshini aniqlang"),
        ("“Qarz-qavola” qanday yoziladi?", ["Chiziqcha bilan","Qo‘shib","Ajratib"], "Juft so‘z qismlari chiziqcha bilan bog‘lanadi.", 216, "4 ta xatboshini aniqlang"),
    ])

practice(
    "Xotira matni va ta’til mutolaasi",
    ("Dalil va taxmin", "Muallif ko‘chasi “Hurriyat” deb atalganini eslaydi, ammo nom berilish sababini taxmin qiladi. “Balki” bilan boshlangan taxminni qat’iy dalil deb ko‘rsatmang.", 218, "Sababi aniq ko‘rsatilmagan"),
    ("Ikki ijodiy ish", "Guruhda bir manzarani tasvirlab, ot, sifat, fe’l va yordamchi so‘zlarni belgilang. Ta’til kitobingiz turi, nomi, nashri, hajmi, muqovasi, muallifi, mavzusi va qahramonlarini taniting. Yoqtirgan joyingizdan qayd keltiring.", 219, "kitobning umumiy mavzusi"),
    ("Oiladagi o‘rin", "Muallifning to‘rtta akasi va to‘rtta opasi bor. U nechanchi farzand?", ["Undan katta sakkiz farzandni sanang.","Muallifning o‘zini qo‘shing."], "U to‘qqizinchi farzand.", 217, "to‘rtta aka, to‘rtta"),
    [
        ("Ko‘cha nomining sababi haqida qaysi javob to‘g‘ri?", ["Aniq aytilmagan.","Faqat torligi uchun.","Faqat uzunligi uchun."], "Muallif ajablanadi va taxmin qiladi.", 218, "Sababi aniq ko‘rsatilmagan"),
        ("“To‘rtta aka”dagi son qaysi?", "to‘rtta", "Nechta degan savolga javob.", 217, "to‘rtta aka, to‘rtta"),
        ("“Tor va sokin ko‘cha”da bog‘lovchi qaysi?", "va", "Ikki sifat bog‘langan.", 219, "tasviriy matn yarating"),
        ("“Kitob haqida gapirdim”dagi ko‘makchini yozing.", "haqida", "Haqida mavzuni bildiradi.", 219, "tasviriy matn yarating"),
        ("Kitob sharhini qaysi fikr boyitadi?", ["Lavha va uning nega yoqqani","Faqat muqova rangi","Faqat narx"], "Shaxsiy munosabat dalil bilan ochiladi.", 219, "kitobning umumiy mavzusi"),
    ])

sys.exit(finish())
