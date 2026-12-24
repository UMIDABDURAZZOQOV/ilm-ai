"""10-sinf, 1-qism. Fan va texnologiyalar matnlarini o‘qish."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 15, "Fan va texnologiyalar matnlarini o‘qish",
      "grade10/g10-ch15-fan-texnologiya.json", first=44)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Nobel mukofoti matnidan savol tuzish",
    ("Savolning sifati", "Tushunish savoli ma’lumotlarni bog‘lashni talab qiladi. Ikki fikrni qiyoslash uchun ular tegishli bo‘lgan kishilarni ham ko‘rsating.", 112, "ma‘lumotlarni tushunishni"),
    ("Beshta test", "Mukofot haqidagi matndan asosiy fikrga, qiyosga va xulosaga doir jami beshta savol tuzing. Javobni isbotlovchi gapni belgilang.", 109, "Nobel mukofoti haqida"),
    ("Kimning qarashi?", "«Eng munosib» bahosi kimga tegishli ekanini aniqlang.", ["Tanlovni kim amalga oshirganini toping.","Boshqa adiblar fikridan ajrating."], "Parchada bu baho Shvetsiya akademiyasiga tegishli.", 109, "eng munosib nomzod"),
    [
        ("Mavzu nima?", ["Nobel mukofoti","ob-havo","sport"], "Matnda mukofot tanlovi yoritilgan.", 109, "Nobel mukofoti haqida"),
        ("Baholovchi ifoda qaysi?", ["eng munosib","yilda","akademiya"], "Munosiblik hukm bildiradi.", 109, "eng munosib nomzod"),
        ("Qiyos savoli qaysi?", ["Qarashlar qanday farqlanadi?","Sana qaysi?","Ism nechta harf?"], "Ikki qarash tekshiriladi.", 112, "ma‘lumotlarni tushunishni"),
        ("Nechta test tuzish so‘ralgan? Raqam yozing.", "5", "Beshta savol talab qilingan.", 112, "ma‘lumotlarni tushunishni"),
        ("Bahoni xolis keltirish usuli qaysi?", ["manbasini ko‘rsatish","hammani qo‘shish","kuchaytirish"], "Hukm egasi saqlanadi.", 109, "eng munosib nomzod")
    ])

practice(
    "Laureatlar nutqi va minbar loyihasi",
    ("Noverbal vosita", "Yuz ifodasi, nigoh va qo‘l harakati nutqdagi munosabatni to‘ldiradi. Tashakkur aytganda yuzni tinglovchiga qarating. Muhim ism va nomlarni oldindan talaffuz qilib ko‘ring.", 115, "minnatdorchilik bildirish chog‘ida"),
    ("Besh daqiqalik nutq", "Mandela nutqidagi jamiyat mavzusini Xemingueyning ijod haqidagi fikri bilan qiyoslang. O‘zingizni mukofot olgan ijodkor deb tasavvur qiling. Minbar uchun matn yozing va ko‘zgu oldida mashq qiling.", 116, "Matnni qayta-qayta o‘qing"),
    ("Murojaatni jonlantirish", "«Barchangizga rahmat»ni qanday yetkazasiz?", ["Matndan bosh ko‘taring.","Nigohni auditoriyaga yo‘naltiring."], "Tinglovchilarga qarab, samimiy ohangda aytaman.", 113, "Nelson Mandelaning Nobel"),
    [
        ("Jamiyatdagi tenglik haqidagi nutq kimniki?", ["Mandela","Xeminguey","Pryudom"], "Mandela jamiyat maqsadini yoritgan.", 113, "Nelson Mandelaning Nobel"),
        ("Yozuvchi hayoti qaysi nutqda yoritiladi?", ["Xeminguey","Mandela","ikkalasida bir xil"], "Adib ijod haqida so‘zlaydi.", 114, "Ernest Xemingueyning Nobel"),
        ("Noverbal vosita qaysi?", ["nigoh","atama","fe’l"], "Nigoh so‘zsiz axborot beradi.", 115, "minnatdorchilik bildirish chog‘ida"),
        ("Tavsiya qilingan daqiqalar sonini yozing.", "5", "Loyihada besh daqiqa berilgan.", 116, "Matnni qayta-qayta o‘qing"),
        ("Minnatdorlikda yuz qayerga qaratiladi?", ["tinglovchiga","polga","eshikka"], "Murojaat manzili muhim.", 115, "minnatdorchilik bildirish chog‘ida")
    ])

practice(
    "Silikon vodiysi haqidagi chiqishga taqriz",
    ("Foydali taqriz", "Taqrizda kuzatilgan jihat, uning tinglovchiga ta’siri va aniq tavsiyani ajrating. Notiqning shaxsini baholashdan saqlaning.", 117, "Minbarda nutq so‘zlash"),
    ("Sababni izlang", "Matnda universitet va texnologiyalar hududi qanday bog‘langanini tushuntiring. Bir daqiqa so‘zlang. Sherigingizning bitta yaxshi usuli va takomillashtiriladigan jihatini yozing.", 118, "Silikon vodiysini tashkil"),
    ("Dalilni ravshan aytish", "«Sabab tushunarsiz»ni tavsiyaga aylantiring.", ["Yetishmagan axborotni toping.","Uni qayerda aytishni ko‘rsating."], "Avval universitetdagi mablag‘ tanqisligini aytsangiz, tashabbus sababi ravshanlashadi.", 118, "universitet budjetida mablag‘"),
    [
        ("Matnda g‘oyani kim ilgari surgan?", ["Stenford vakillari","sayyohlar","sportchilar"], "Universitet vakillari aytilgan.", 118, "Silikon vodiysini tashkil"),
        ("Qanday muammo bo‘lgan?", ["mablag‘ tanqisligi","ortiqcha bino","til to‘sig‘i"], "Budjet haqida so‘z boradi.", 118, "universitet budjetida mablag‘"),
        ("Aniq tavsiya qaysi?", ["Ismni sekinroq ayting","Yomon bo‘ldi","Yo‘q"], "Bajariladigan harakat aniq.", 117, "Minbarda nutq so‘zlash"),
        ("Sababni boshlab bergan ch bilan boshlanuvchi bog‘lovchini yozing.", "chunki", "Keyingi gap sababni tushuntiradi.", 118, "universitet budjetida mablag‘"),
        ("Taqriz nimaga tayanadi?", ["kuzatuvga","mish-mishga","tasodifga"], "Ijrodan dalil keltiriladi.", 117, "Minbarda nutq so‘zlash")
    ])

practice(
    "Kelajak kasblari va fe’lning shaxs-soni",
    ("Zamon va shaxs", "«Ertaga loyiha tuzamiz»da -miz birinchi shaxs ko‘plikni bildiradi. «Ertaga ishlayapmiz»da hozirgi zamon shakli kelajakdagi reja uchun ishlatilishi mumkin.", 123, "faqat matndan anglashiladi"),
    ("Kasb taqdimoti", "Virtual dunyo dizayneri nima qilishi haqida taxmin yozing. Avval men, so‘ng biz nomidan so‘zlang. Har bir gapda ish vaqti bilan bajaruvchini belgilang.", 122, "quyidagi kelajak kasblari"),
    ("Ikki belgi", "«Indinga qishloqqa ketyapmiz»da ish qachon va kim tomonidan bajariladi?", ["Indinga kelajakni bildiradi.","-miz orqali bajaruvchini toping."], "Biz indinga ketamiz.", 123, "Indinga qishloqqa ketyapmiz"),
    [
        ("Indinga qaysi vaqtga ishora qiladi?", ["kelasi","o‘tgan","hozirgi"], "Ish keyin sodir bo‘ladi.", 123, "Indinga qishloqqa ketyapmiz"),
        ("Ketyapmizga mos olmoshni yozing.", "biz", "-miz birinchi shaxs ko‘plik.", 123, "Indinga qishloqqa ketyapmiz"),
        ("«Men chizaman»ni biz shakliga o‘tkazing. Faqat fe’lni yozing.", "chizamiz", "-man o‘rniga -miz keladi.", 122, "quyidagi kelajak kasblari"),
        ("Haqiqiy zamonni nima aniqlashtiradi?", ["matn","harf soni","satr"], "Payt so‘zlari ham hisobga olinadi.", 123, "faqat matndan anglashiladi"),
        ("Taxminni qaysi so‘z ko‘rsatadi?", ["ehtimol","kecha","biz"], "Qat’iylik kamayadi.", 122, "quyidagi kelajak kasblari")
    ])

practice(
    "Tabiatdan o‘rganilgan ixtiro",
    ("Nisbatni almashtirish", "«Ari tolani yumshatadi»da bajaruvchi ega. «Tola yumshatiladi»da oldingi to‘ldiruvchi ega bo‘ladi va -ni tushadi.", 127, "Majhul nisbat shaklidagi"),
    ("O‘xshash jarayon", "Arining uya qurishi bilan qog‘oz tayyorlash o‘rtasidagi o‘xshashlikni ayting. Jarayonni faol va majhul shaklda yozing. Mazmun bo‘yicha to‘rtta test tuzing.", 125, "Daraxtdan qog‘oz tayyorlash"),
    ("Harakat markazi", "«Ari yog‘och tolani qirib oladi»ni majhul shaklga o‘tkazing.", ["Tolani so‘zidan -ni ni olib tashlang.","Kesimni majhul qiling."], "Yog‘och tola qirib olinadi.", 125, "Ari yog‘och tolani"),
    [
        ("Matnda qaysi hasharot tilga olingan?", "ari", "Uya materiali haqida so‘z boradi.", 125, "Daraxtdan qog‘oz tayyorlash"),
        ("Ari nimadan foydalanadi?", ["yog‘och tolasidan","shishadan","temirdan"], "Tola qirib olinadi.", 125, "Ari yog‘och tolani"),
        ("«Tolani yumshatiladi»ni tuzating.", ["Tola yumshatiladi","Toladan yumshatiladi","Tolani yumshatilinadi"], "Majhul shaklda tola ega.", 127, "Majhul nisbat shaklidagi"),
        ("«Tola yumshatiladi»da egani yozing.", "tola", "Bosh kelishikda turibdi.", 127, "Majhul nisbat shaklidagi"),
        ("«Ari tolani yumshatadi»da bajaruvchini yozing.", "ari", "Harakatni ari bajargan.", 125, "Ari yog‘och tolani")
    ])

practice(
    "Vazirlik haqida axborot va tashkilot nomi",
    ("Sarlavhadan gapga", "Darslikdagi tashkilot nomini gap ichida yozganda birinchi so‘z bosh harf bilan boshlanadi. Sarlavhadagi barcha bosh harflarni oddiy gapga ko‘chirmang.", 128, "INNOVATSION RIVOJLANISH VAZIRLIGI"),
    ("Axborotni soddalashtiring", "Matndan g‘oya, ishlanma va texnologiya so‘zlarini toping. Muassasa maqsadini ikki qisqa gapda izohlang. Murakkab nomdagi alohida so‘zlarni belgilang.", 128, "innovatsion g‘oyalar"),
    ("Birlik chegarasi", "Vazirlik nomi va «birpas»ni qanday yozasiz?", ["Nom uch so‘zdan iborat.","Vaqt bildirgan birlik yaxlit yoziladi."], "Innovatsion rivojlanish vazirligi. Birpas kuting.", 130, "birpas so‘zini biz"),
    [
        ("Nomning birinchi so‘zi qaysi?", "Innovatsion", "Matndagi tashkilot nomi shunday boshlangan.", 128, "INNOVATSION RIVOJLANISH VAZIRLIGI"),
        ("Vazirlik nomida nechta so‘z bor? Raqam yozing.", "3", "Innovatsion, rivojlanish, vazirligi.", 128, "INNOVATSION RIVOJLANISH VAZIRLIGI"),
        ("To‘g‘ri shakl qaysi?", ["birpas","bir-pas","bir pas"], "Darslikda yaxlit yozilgan.", 130, "birpas so‘zini biz"),
        ("Qaysi so‘z matn mavzusiga mos?", ["texnologiya","qofiya","undalma"], "Ishlanmalar bilan birga keltirilgan.", 128, "innovatsion g‘oyalar"),
        ("Oddiy gapda qaysi yozuv mos?", ["Innovatsion rivojlanish vazirligi","Innovatsion Rivojlanish Vazirligi","innovatsion rivojlanish Vazirligi"], "Birinchi so‘z bosh harf bilan boshlanadi.", 128, "INNOVATSION RIVOJLANISH VAZIRLIGI")
    ])

sys.exit(finish())
