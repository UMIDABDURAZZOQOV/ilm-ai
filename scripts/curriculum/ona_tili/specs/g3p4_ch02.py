"""3-sinf, 4-qism: chorak takrori, sonli matn va do‘stlik loyihasi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g3-p4", 2, "Chorak takrori, son va do‘stlik",
      "grade3/g3p4-ch02-takrorlash-son-va-dostlik.json", first=3)


def practice(title, definition, activity, example, questions):
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=[ch(prompt, options, [feedback], page, quote)
               for prompt, options, feedback, page, quote in questions])


TURKUM = "So‘rog‘idir Kim? Nima? Kitob, daftar, gul, olma"
MAQOL = "Maqollarni o‘qing. Ma‘nosini izohlab, sonlarning tagiga chizing"
HISLAT = "Do‘stlaringizning qaysi xislatlari sizga yoqadi"

practice(
    "Chorakni takrorlash: so‘z turkumlari va yasovchilar",
    ("So‘roq bilan topish", "Ot shaxs va narsa nomini, sifat belgini, son miqdor yoki tartibni, fe’l harakatni bildiradi.", 9, TURKUM),
    ("Asosdan yangi so‘z", "Asosga tegishli yasovchini qo‘shing: gul + -la — gulla; gul + -chi — gulchi; gul + -li — gulli. Hosil bo‘lgan so‘zga so‘roq bering.", 8, "qo‘shimchalarini qo‘shib, yangi so‘zlar hosil qiling"),
    ("So‘z turkumini almashtirish", "«Gul» so‘zidan ot, sifat va fe’lga misol yasang.",
     ["Gulchi shaxs nomi.", "Gulli belgi, gulla harakatni bildiradi."], "gulchi — ot; gulli — sifat; gulla — fe’l.", 8, "qaysi so‘z turkumiga"),
    [
        ("«Gulchi»ga qaysi so‘roq mos?", ["kim?", "qanday?", "nechta?"], "Gulchi ot turkumiga kiradi.", 9, TURKUM),
        ("«Gulli mato»da qaysi so‘z sifat?", ["gulli", "mato", "ikkalasi"], "Gulli matoning belgisini bildiradi.", 8, "yangi so‘zlar hosil qiling"),
        ("«Daraxt gulladi» gapida nima qildi? so‘rog‘iga javob qaysi?", ["gulladi", "daraxt", "ikkalasi"], "Gulladi harakatni bildiradi.", 9, "So‘z turkumtari haqidagi topishmoqlarni o‘qing"),
        ("Kasb nomi berilgan qatorni toping.", ["rassom", "qizil", "ikkita"], "Rassom shaxsning kasbini bildirgan ot.", 8, "o‘qituvchi, shifokor, rassom, arxitektor"),
        ("«Ikkita daftar» birikmasida son qaysi?", ["ikkita", "daftar", "ikkalasi ham son emas"], "Ikkita daftar sonini bildiradi.", 9, "Kitob, daftar, gul, olma"),
    ],
)

practice(
    "She’r, maqol va gapdagi sanoq sonlar",
    ("Son va otni birga o‘qing", "Sanoq son nechta? yoki qancha? so‘rog‘iga javob beradi. Son odatda sanalayotgan otning oldida keladi.", 13, "Uchta echki, to‘rtta qo‘y"),
    ("Maqolni izohlang", "Maqoldagi sonlarni toping. So‘ng maqol nimaga o‘rgatishini ayting. Ba’zan son fikrni ta’kidlash uchun ishlatiladi.", 14, MAQOL),
    ("Maqoldagi sonlar", "«Birni kessang, o‘nni ek» maqolidagi sonlarni toping va fikrini ayting.",
     ["Bir va o‘n — sanoq sonlari.", "Maqol kesilgan daraxtning o‘rniga ko‘proq daraxt ekishga undaydi."],
     "birni, o‘nni", 14, "Birni kessang, o‘nni ek"),
    [
        ("«Uchta echki, to‘rtta qo‘y» to‘rtligida echkilar nechta?", ["uchta", "to‘rtta", "yettita"], "Uchta so‘zi echki sonini bildiradi.", 13, "Uchta echki, to‘rtta qo‘y"),
        ("Qaysi birikma to‘rtlikda qo‘ylarning sanog‘ini bildiradi?", ["to‘rtta qo‘y", "uchta echki", "nechta shox"], "To‘rtta soni qo‘y oti bilan bog‘langan.", 13, "Uchta echki, to‘rtta qo‘y"),
        ("«Sanamay sakkiz dema» maqolidagi son qaysi?", ["sakkiz", "sanamay", "dema"], "Sakkiz sanoq soni.", 14, "Sanamay sakkiz dema"),
        ("«Mubina 6 ta masala yechdi» gapidagi sonni so‘z bilan yozing.", ["oltita", "oltinchi", "oltilik"], "6 ta — oltita, u masalalar sanog‘ini bildiradi.", 15, "Mubina matematikadan 6 ta masala yechdi"),
        ("«Uch kishi bilgan sirni yuz kishi bilar» maqoli nimaga undaydi?", ["sirni kimga aytishni o‘ylashga", "hamma ishni yuz marta takrorlashga", "raqamlarni yoddan yozishga"], "Maqol aytilgan sir ko‘p odamga tarqalishi mumkinligini anglatadi.", 14, "Uch kishi bilgan sirni yuz kishi bilar"),
    ],
)

practice(
    "Ijodkorlik soati: do‘stlik va hayvonlarni asrash",
    ("Fikr va sabab", "Do‘stingizning bitta xislatini ayting. Bu xislat sizga nimasi bilan yoqishini bir misol bilan tushuntiring.", 19, HISLAT),
    ("Qisqa hikoya", "Bitta hayvonni tanlang. Unga qanday g‘amxo‘rlik qilish mumkinligini ikki gapda yozing va matnga sarlavha qo‘ying.", 20, "Ushbu hayvonlarni himoya qilish to‘g‘risida qisqa matn tuzing"),
    ("Do‘st haqida yozish", "Do‘stingizda siz qadrlaydigan xislatni misol bilan tasvirlang.",
     ["Xislatni tanlang: e’tiborli.", "Bu xislat namoyon bo‘lgan vaziyatni eslang."],
     "Do‘stim e’tiborli. Men mavzuni tushunmaganimda u menga misol bilan tushuntiradi.", 19, "Fikringizni yozma bayon eting"),
    [
        ("Qaysi javob do‘stingizni nega qadrlashingizni tushuntiradi?", ["U va’dasida turadi, shuning uchun unga ishonaman.", "Uning daftari ko‘k.", "Bugun havo salqin."], "Birinchi gap xislatni va uning ahamiyatini aytadi.", 19, HISLAT),
        ("Qaysi savol yozgan fikringizni asoslashga yordam beradi?", ["Nega aynan shu inson bilan do‘stsiz?", "Daftarda nechta varaq bor?", "Ruchka qaysi rangda?"], "Nega? savoli sababni izohlashga undaydi.", 19, "Nima uchun aynan shu inson bilan do‘st tutingansiz"),
        ("Qushlarni asrash haqidagi matnga qaysi sarlavha mos?", ["Qushlarga g‘amxo‘rlik", "Do‘kon peshtaxtasi", "Yangi daftarlar"], "Sarlavha matnning mazmunini bildiradi.", 20, "Tuzgan hikoyangizga sarlavha toping"),
        ("Qaysi gap hayvonni asrash haqidagi matnga mos?", ["Qushlarning inini buzmaylik.", "Men yangi qalam oldim.", "Derazamiz katta."], "Inni buzmaslik qush yashaydigan joyni asrashga yordam beradi.", 20, "Ushbu hayvonlarni himoya qilish to‘g‘risida qisqa matn tuzing"),
        ("«XXI. IX. XXI» yozuvi darslikdagi mashqda qaysi sanani bildiradi?", ["2021-yil 21-sentabr", "2011-yil 21-dekabr", "2001-yil 21-noyabr"], "XXI — 21, IX — 9; mashqda oxirgi XXI yilning qisqa ko‘rinishi.", 21, "XXI. IX. XXI a) 2021-yil 21-sentabr"),
    ],
)

sys.exit(finish())
