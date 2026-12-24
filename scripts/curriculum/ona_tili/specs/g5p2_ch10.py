"""5-sinf, 2-qism. O‘yin haqida hikoya va munosabat."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 10, "O‘yin haqida hikoya va munosabat",
      "grade5/g5p2-ch10-oyin-va-munosabat.json", first=49)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "An’anaviy o‘yinlarni taqqoslash",
    ("O‘xshashlik va farq", "Bekinmachoq va yashintopaloqda yashiringanlar qidiriladi. Matnda yashintopaloq kechqurun o‘ynalishi bilan ajratiladi.", 66, "Yashiringan bolalarni"),
    ("O‘yin kundaligi", "Kattalardan bolalikdagi o‘yinini so‘rang. Siz bilgan o‘yin bilan bitta umumiy tomonini, bitta farqini hamda taassurotingizni yozing.", 68, "Taassurotingizni daftarga"),
    ("Ibora o‘rniga izoh", "“U o‘yinga muk tushdi”ni boshqacha ayting.", ["Ibora ishga qattiq berilishni bildiradi.","Shu ma’noni oddiy so‘zlar bilan ayting."], "U boshini ko‘tarmay o‘ynadi.", 67, "muk tushib boshini"),
    [
        ("Ikki o‘yindagi umumiy vazifa nima?", ["Yashiringanlarni topish","To‘pni uzatish","Toshlarni sanash"], "Har ikkisida izlash bor.", 66, "Yashiringan bolalarni"),
        ("Yashintopaloqning matndagi farqi nimada?", ["Kechqurun o‘ynaladi.","Faqat kattalar o‘ynaydi.","Unda hech kim yashirinmaydi."], "Farq vaqt bilan bog‘liq.", 66, "Yashiringan bolalarni"),
        ("“Andarmon bo‘lib”ning mos izohi qaysi?", ["Berilib","Shoshmay","Uyalib"], "Kishi bir ish bilan band bo‘ladi.", 67, "muk tushib boshini"),
        ("Matnda virtual o‘yinlar qanday izohlangan?", ["Kompyuter o‘yinlari","Dala o‘yinlari","Xalq qo‘shiqlari"], "Videoo‘yinlar ham shu guruhga kiradi.", 67, "muk tushib boshini"),
        ("Qaysi jumla taassurot bildiradi?", ["Izlash menga juda yoqdi.","Uch bola yashirindi.","O‘yin tugadi."], "Muallif o‘z hissini aytgan.", 68, "Taassurotingizni daftarga"),
    ])

practice(
    "Afandi latifasi va “shugina”",
    ("Adabiy shakl", "Shevadagi so‘zni adabiy shakliga o‘tkazayotganda voqea mazmunini saqlang. “Ertalap” o‘rniga “ertalab” yoziladi.", 71, "Quyidagi latifa Toshkent"),
    ("O‘yin nomi", "“Kim oladi-ya shuginani-ya?”da shugina do‘ppini anglatadi. Matndagi “talap” va “g‘olip”ni adabiy imloda qayta yozing.", 72, "Do‘ppini yerdan"),
    ("Latifani tahrirlash", "“Choponim chuship ketti”ni tahrirlang.", ["“Chuship” so‘zini “tushib”ga almashtiring.","“Ketti”da ket asosiga -di qo‘shing."], "Choponim tushib ketdi.", 71, "choponim chuship ketti"),
    [
        ("“Ertalap”ning to‘g‘ri shaklini yozing.", "ertalab", "Oxirida b yoziladi.", 71, "Quyidagi latifa Toshkent"),
        ("“Chuship”ning adabiy shakli qaysi?", ["tushib","tuship","chushib"], "Boshida t, oxirida b keladi.", 71, "choponim chuship ketti"),
        ("“Ketti”ni adabiy imloda yozing.", "ketdi", "O‘tgan zamon qo‘shimchasi -di.", 71, "choponim chuship ketti"),
        ("O‘yinda “shugina” nimani bildiradi?", ["Do‘ppini","Toshni","Koptokni"], "Bosh kiyim nazarda tutilgan.", 72, "Do‘ppini yerdan"),
        ("“G‘olip”ni tuzating.", "g‘olib", "So‘zning oxiri b bilan yoziladi.", 72, "Do‘ppini yerdan"),
    ])

practice(
    "O‘yin odobi matnini tahrirlash",
    ("Eshitish va yozish", "So‘z oxiridagi d ba’zan t kabi eshitiladi. “Velosiped” va “zid”da d yoziladi. “Jamoat” esa t bilan tugaydi.", 75, "Velosipe... mingan bola"),
    ("Odob qoidalari", "Yo‘lovchilarga xalaqit bermaslik haqida ikkita qoida yozing. Har gapda ishni kim bajarishini va nima qilishini ayting.", 75, "O‘yin o‘ynash odobi"),
    ("Bosh bo‘laklar", "“Bolalar yo‘lakni bo‘shatdi”ning asosiy xabarini ajrating.", ["Nima qildi? Bo‘shatdi.","Kimlar bo‘shatdi? Bolalar."], "Ega bolalar, kesim bo‘shatdi.", 76, "Kesim va ega gapning"),
    [
        ("“Velosipe...”ni tugatib yozing.", "velosiped", "So‘z oxirida d yoziladi.", 75, "Velosipe... mingan bola"),
        ("“Jamoa... joyi”dagi birinchi so‘zni yozing.", "jamoat", "Jamoat t bilan tugaydi.", 75, "Velosipe... mingan bola"),
        ("O‘yin odobiga qaysi gap mos?", ["Yo‘lovchilarga yo‘l beramiz.","Yo‘lakni band qilamiz.","Navbatni buzamiz."], "O‘yin boshqalarga xalaqit bermasligi kerak.", 75, "O‘yin o‘ynash odobi"),
        ("“Bolalar navbat kutdi”ning egasini yozing.", "bolalar", "Kimlar kutdi degan so‘roqqa javob.", 76, "Kesim va ega gapning"),
        ("“Dilnoza do‘stini chaqirdi”ning kesimini yozing.", "chaqirdi", "Nima qildi degan savolga javob.", 76, "Kesim va ega gapning"),
    ])

sys.exit(finish())
