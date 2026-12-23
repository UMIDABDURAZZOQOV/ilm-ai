"""10-sinf, 1-qism. Takrorlash va savodxonlik sinovlari."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 19, "Takrorlash va savodxonlik sinovlari",
      "grade10/g10-ch19-savodxonlik.json", first=67)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "O‘qish sinovi. Matn maqsadi va jadval",
    ("Maqsad va mavzu", "Mavzu nimaga oidligini, maqsad esa muallif o‘quvchini nimaga undashi yoki unga nimani tushuntirishini bildiradi. Sarlavha bilan birga butun matnni tekshiring.", 193, "matnining asosiy maqsadi"),
    ("Ikki variant", "«Qon topshirish» matnidagi undovni «Oyda o‘sgan paxta»ning boshlang‘ich savoli bilan qiyoslang. Har biriga bittadan maqsad yozing. Jadvaldagi yil va o‘lchov birligini ham toping.", 195, "OYDA O‘SGAN PAXTA"),
    ("Jadval o‘qish", "«2018, 2019-yillardagi inflyatsiya darajasi (% da)» sarlavhasidan nimani bilamiz?", ["Davrni ajrating.","Qavs ichidagi belgini izohlang."], "Ikki yil ko‘rsatkichi foizda ifodalangan.", 197, "Respublika bo‘yicha 2018"),
    [
        ("Maqsad savoli qaysi?", ["Nega yozilgan?","Necha satr?","Qaysi harf?"], "Muallif niyati so‘raladi.", 193, "matnining asosiy maqsadi"),
        ("Paxta haqida matn qanday boshlanadi?", ["savol bilan","buyruq bilan","salom bilan"], "Fazoda o‘stirish mumkinligi so‘raladi.", 195, "OYDA O‘SGAN PAXTA"),
        ("Matnda tilga olingan ekinni yozing. U sarlavhada bor.", "paxta", "Sarlavha mavzuni ko‘rsatadi.", 195, "OYDA O‘SGAN PAXTA"),
        ("Jadval o‘lchov birligini so‘z bilan yozing.", "foiz", "Foiz belgisi keltirilgan.", 197, "Respublika bo‘yicha 2018"),
        ("Jadvalda qaysi ikki yil qiyoslanadi?", ["2018 va 2019","2017 va 2018","2020 va 2021"], "Sarlavha davrni bildiradi.", 197, "Respublika bo‘yicha 2018")
    ])

practice(
    "Grammatik sinov. Uslub, olmosh va ko‘chirish",
    ("Hurmat va ko‘plik", "Ular bir kishiga ehtirom bilan ishora qilishi mumkin. Oldingi gapda nechta shaxs tilga olinganini aniqlang. Fe’lning ko‘plik shakli bir o‘zi yetarli dalil emas.", 201, "Yakka shaxsga ishora"),
    ("Ikki variantni tekshiring", "Bir parchada uslubiy xatoni tuzating. Ikkinchisida ular kimga ishora qilganini yozing. Ko‘chirish belgisi va doimiy chiziqchani misol bilan farqlang.", 198, "uslubiy (leksik-grammatik)"),
    ("Ko‘chirish", "«Ma’lumot»ni satr oxirida birinchi bo‘g‘indan so‘ng bo‘ling.", ["Tutuq belgisini oldingi harf yonida qoldiring.","Keyingi bo‘g‘inni ajrating."], "Ma’-lumot.", 199, "ko‘chirish qoidalari"),
    [
        ("«Tog‘am keldilar. Ular xursand»da ular qanday ma’noda?", ["hurmat","ko‘p shaxs","joy"], "Bitta tog‘a aytilgan.", 201, "Yakka shaxsga ishora"),
        ("«Bolalar o‘qidi. Ular quvondi»da ular kimlar?", "bolalar", "Oldingi ko‘plikdagi otga ishora bor.", 201, "Yakka shaxsga ishora"),
        ("Qaysi ko‘chirish to‘g‘ri?", ["ma’-lumot","ma-’lumot","m-a’lumot"], "Tutuq oldingi bo‘g‘inda qoladi.", 199, "ko‘chirish qoidalari"),
        ("Qaysi so‘z satr ichida ham chiziqchali?", ["tez-tez","kitob","oila"], "Takror so‘z chiziqcha bilan yoziladi.", 202, "Chiziqcha bilan yozish"),
        ("«Uchta kitoblar»dagi ortiqcha qo‘shimchani yozing.", "-lar", "Sanoq miqdorni ko‘rsatgan.", 198, "uslubiy (leksik-grammatik)")
    ])

practice(
    "Yozish sinovi. Internet va kitob",
    ("Qiyosiy esse", "Bir savolni ikkala manbaga ham bering. Tez topish, ishonchlilik va chuqur o‘rganish kabi mezonlarni aralashtirmang. Har da’voni misol bilan tekshiring.", 203, "har ikki tushunchani to‘liq"),
    ("Yozma ish", "Internet va kitob haqida 200–250 so‘z yozing. Har birining afzalligi va cheklovini bitta o‘quv vazifasi orqali oching. Yakunda qaysi vaziyatda nimani tanlashingizni ayting.", 203, "Esse 200–250 ta so‘zdan"),
    ("Qiyos mezoni", "Bir so‘z ma’nosini topishda nimalarni solishtirasiz?", ["Bir xil so‘zni tanlang.","Bosma va elektron lug‘atdagi izohni tekshiring."], "Mezonlar — qidirish vaqti va izoh aniqligi.", 203, "INTERNET VA KITOB"),
    [
        ("Qiyos juftligi qaysi?", ["internet va kitob","teatr va kino","kitob va gul"], "Mavzu shu ikki tushunchadan iborat.", 203, "INTERNET VA KITOB"),
        ("Xolis qiyos nimaga tayanadi?", ["umumiy mezonga","ikki boshqa vazifaga","tasodifga"], "Bir xil vaziyat solishtiriladi.", 203, "har ikki tushunchani to‘liq"),
        ("Quyi hajmni raqamda yozing.", "200", "Kamida 200 so‘z.", 203, "Esse 200–250 ta so‘zdan"),
        ("Yuqori chegarani yozing.", "250", "Ko‘pi bilan 250 so‘z.", 203, "Esse 200–250 ta so‘zdan"),
        ("Dalil qaysi?", ["Izohni ikki lug‘atda solishtirdim","Hammasi yaxshi","Albatta shunday"], "Amaliy tekshiruv bor.", 203, "har ikki tushunchani to‘liq")
    ])

practice(
    "Nutq sinovi. Uch diagrammani tushuntirish",
    ("Og‘zaki bayon", "Avval kuzatilayotgan joy va davrni ayting. Keyin ikki qiymatni qiyoslang. Diagramma sababni bermasa, taxminni fakt deb aytmang.", 204, "Tayyorlanish uchun 30 soniya"),
    ("Uch bilet", "Kitobxonlar avgustda 5671, sentabrda 2608. Muzeyga iyunda 3560, iyulda 3805 tashrif qayd etilgan. Stadionda sentabr 5608, oktabr 5456. Har bir juftlikka 30 soniya tayyorlanib, o‘zgarishni bayon qiling.", 205, "Quyidagi diagrammada"),
    ("Kutubxona", "Yanvarda 3006, fevralda 3546 tashrif. O‘zgarishni ayting.", ["Fevraldan yanvarni ayiring.","O‘sishni birlik bilan ayting."], "Fevralda 540 ta ko‘proq tashrif qayd etilgan.", 204, "3006 3546 2981 3018"),
    [
        ("Tayyorgarlik necha soniya?", "30", "Bilet uchun yarim daqiqa.", 204, "Tayyorlanish uchun 30 soniya"),
        ("Kutubxonada fevral va yanvar farqini yozing.", "540", "3546 dan 3006 ayiriladi.", 204, "3006 3546 2981 3018"),
        ("Muzeyda qaysi oy yuqori, iyunmi yoki iyul?", "iyul", "3805 soni 3560 dan katta.", 204, "3006 3546 2981 3018"),
        ("Stadionda sentabrdan oktabrga nima bo‘lgan?", ["kamaygan","ortgan","o‘zgarmagan"], "5456 soni 5608 dan kichik.", 205, "Quyidagi diagrammada"),
        ("Faqat tashrif sonidan nimani bilib bo‘lmaydi?", ["o‘zgarish sababini","qaysi oy kattaligini","farqni"], "Sababga qo‘shimcha manba kerak.", 204, "Tayyorlanish uchun 30 soniya")
    ])

sys.exit(finish())
