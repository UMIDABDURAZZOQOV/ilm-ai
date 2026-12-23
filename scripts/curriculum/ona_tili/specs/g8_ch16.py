"""8-sinf, 1-qism. Ikkinchi darajali bo‘laklar va insho."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 16, "Ikkinchi darajali bo‘laklar va insho",
      "grade8/g8-ch16-ikkinchi-daraja-insho.json", first=59)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Farobiy javobidagi to‘ldiruvchilar",
    ("Vazifaga qarang", "To‘ldiruvchi ish bog‘langan shaxs yoki narsani bildiradi. Hol harakatning payti, o‘rni yoki tarzini ko‘rsatishi mumkin. So‘roqni fe’ldan bering.", 106, "matndan to‘ldiruvchilarni aniqlang"),
    ("Farobiy javobi", "«Men o‘sha zamonda u bilan uchrashdim» gapida paytni va uchrashilgan kishini aniqlang. Farobiyning Arastuga munosabatini bir gapda izohlang.", 106, "u bilan uchrashganimda"),
    ("Ikki so‘roq", "«Bir kuni Farobiydan so‘radilar»ni tahlil qiling.", ["Qachon? Bir kuni.","Kimdan? Farobiydan."], "Bir kuni — payt holi, Farobiydan — vositali to‘ldiruvchi.", 106, "Bir kuni Farobiydan so‘radilar"),
    [
        ("Kimdan so‘radilar? Matndagi so‘zni yozing.", "Farobiydan", "Shaxs chiqish kelishigida kelgan.", 106, "Bir kuni Farobiydan so‘radilar"),
        ("Bir kuni qanday bo‘lak?", ["hol","ega","kesim"], "Ish paytini bildiradi.", 106, "Bir kuni Farobiydan so‘radilar"),
        ("«U bilan uchrashdim»da u bilan qaysi so‘roqqa javob?", ["kim bilan","qachon","qancha"], "Uchrashilgan kishi so‘raladi.", 106, "u bilan uchrashganimda"),
        ("«O‘sha zamonda» nimani bildiradi?", ["paytni","shaxsni","predmetni"], "Qachon so‘rog‘i beriladi.", 106, "u bilan uchrashganimda"),
        ("«Ustozni tingladim»da to‘ldiruvchini yozing.", "ustozni", "Kimni tingladim? Ustozni.", 106, "matndan to‘ldiruvchilarni aniqlang"),
    ])

practice(
    "Do‘stga himmat haqida xomaki insho",
    ("Xomaki nusxa", "Epigraf asosiy fikrga mos bo‘lsin. Rejada vaziyat, yordam va natijani belgilang. Har bandni dalilli xatboshiga aylantiring.", 107, "Mavzungizga mos epigraf tanlang"),
    ("Yozma sinov", "Do‘stga himmat mavzusida uch bandli insho yozing. Do‘stingizga yordam bergan yoki undan ko‘mak olgan bir vaziyatni jonli bayon qiling.", 107, "Do‘stga himmat – oliy fazilat"),
    ("Mos hikmat", "Kulfatda yordamga kelgan do‘st haqida qanday epigraf tanlaysiz?", ["Hikoyadagi sinov vaziyatini toping.","Do‘stlikni ta’kidlovchi maqol oling."], "«Do‘st kulfatda sinaladi» voqea mazmuniga mos.", 108, "Do‘st kulfatda sinaladi"),
    [
        ("Himmatga dalil qaysi?", ["Do‘stimga darsni tushuntirdim","Do‘stimni unutdim","Daftar sotib oldim"], "Yordam amalda ko‘rinadi.", 107, "Do‘stga himmat – oliy fazilat"),
        ("Mavzuga mos hikmat qayerda epigraf bo‘ladi?", ["insho boshida","so‘z orasida","reja raqamida"], "Epigraf matnga yo‘nalish beradi.", 107, "Mavzungizga mos epigraf tanlang"),
        ("«Do‘st kulfatda ...» maqolini tugating.", "sinaladi", "Qiyinchilik chin do‘stni ko‘rsatadi.", 108, "Do‘st kulfatda sinaladi"),
        ("Voqeadan oldin nimani berish kerak?", ["vaziyatni","oxirgi bahoni","imlo ro‘yxatini"], "Yordam sababi tushuniladi.", 107, "Mavzungizga mos epigraf tanlang"),
        ("Xulosada nimani baholaysiz?", ["yordamning ahamiyatini","varaq o‘lchamini","harflar sonini"], "Mazmun mavzuga qaytadi.", 107, "Do‘stga himmat – oliy fazilat"),
    ])

practice(
    "Sher va sichqon dalili bilan inshoni tekshirish",
    ("Tahrir bosqichlari", "Avval xulosani voqea bilan tekshiring. Keyin g‘aliz jumlalarni qayta tuzing. Xato yozilgan so‘zlarni imlo lug‘ati bilan solishtiring.", 107, "Imloviy xatolar ro‘yxatini tuzing"),
    ("Bayonni sinash", "Sher bilan sichqon voqeasini ikki gapda yozing. Yordam ikki tomondan bo‘lganini ko‘rsating. Inshongizdagi bir dalilni ham shunday tekshiring.", 107, "arqonni kemirib, sherni"),
    ("Aniq xulosa", "«Kuchlilar hech kimga muhtoj emas» fikrini masal tasdiqlaydimi?", ["Sherning tuzoqqa tushishini eslang.","Uni kim qutqarganini toping."], "Yo‘q. Kuchli ham zaifning yordamiga muhtoj bo‘lishi mumkin.", 108, "eng zaif kishilar yordamiga"),
    [
        ("Sherni kim qutqardi?", "sichqon", "U arqonni kemirdi.", 107, "arqonni kemirib, sherni"),
        ("Sichqon nima bilan yordam berdi?", ["arqonni kemirdi","sherni yashirdi","qafas yasadi"], "Arqon uzilishi ozodlik berdi.", 107, "arqonni kemirib, sherni"),
        ("Xulosaga zid fikr qaysi?", ["Kichik hech kimga yordam berolmaydi","Kuchli ham ojiz qoladi","Yordam qaytadi"], "Voqea kichikning kuchini ko‘rsatadi.", 108, "eng zaif kishilar yordamiga"),
        ("«Do‘sd»ni tuzating.", "do‘st", "So‘z oxirida t yoziladi.", 107, "Imloviy xatolar ro‘yxatini tuzing"),
        ("«Yordam berishni amalga oshirdi»ni ixchamlang.", ["Yordam berdi","Yordam kutdi","Yordam so‘radi"], "Bajaruvchi va harakat saqlandi.", 107, "Imloviy xatolar ro‘yxatini tuzing"),
    ])

sys.exit(finish())
