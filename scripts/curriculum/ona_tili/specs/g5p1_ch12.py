"""5-sinf, 1-qism. Ona tilim, husnixat va bilim qadri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 12, "Ona tilim, husnixat va bilim qadri",
      "grade5/g5p1-ch12-ona-tilim-husnixat.json", first=54)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ona tilida eshitilgan salom",
    ("So‘z va imo-ishora", "Kayfiyatni yuz ifodasi bilan ko‘rsatish mumkin. Nima sababdan shunday his qilganingizni so‘z bilan aniqroq tushuntirasiz. Sherigingizga ob-havo va kayfiyatni avval ishora, so‘ng gap bilan bildiring.", 82, "bugungi ob-havo, hozirgi kayfiyatingiz"),
    ("She’rlarni bog‘laydigan fikr", "Bir she’rda to‘ti boshqalar gapiga taqlid qiladi, boshqasida shoir avlodlarga so‘z yetkazadi. Uch she’riy parcha uchun alohida sarlavha toping. Ularning ona tiliga mehrni qanday ifodalaganini qiyoslang.", 83, "nima uchun to‘ti tilga olingan"),
    ("Salomdan nega ko‘zga yosh keldi?", "Vatanidan uzoqdagi adib samolyotda ona tilidagi salomni eshitib ta’sirlandi. Buning sababini izohlang.", ["Adibning qayerdaligi va qaysi tilda xabar eshitganiga e’tibor beraman.","Ona tilidagi salom unga yurtini eslatgan bo‘lishi mumkin."], "Uzoqda eshitilgan tanish so‘z adibda Vatanga yaqinlik hissini uyg‘otgan.", 82, "ona tilimda jarangladi"),
    [
        ("Qaysi vaziyatda kayfiyat so‘zsiz ifodalangan?", ["Bola tabassum qildi.","Bola quvonganini aytdi.","Bola xat yozdi."], "Tabassum yuz ifodasidir.", 82, "bugungi ob-havo, hozirgi kayfiyatingiz"),
        ("Adibga salomning aynan qaysi jihati ta’sir qilgan?", ["Ona tilida yangragani","Juda baland aytilgani","Yozib berilgani"], "Adib ona tilidagi xabarni alohida ta’kidlaydi.", 82, "ona tilimda jarangladi"),
        ("She’rda to‘ti nimani eslatadi?", ["Birovning so‘ziga taqlidni","O‘zicha kuy yaratishni","Yurt bo‘ylab sayohatni"], "To‘ti eshitganini takrorlashi bilan tasvirlangan.", 83, "nima uchun to‘ti tilga olingan"),
        ("«Dastyor»ga ma’nodoshni toping.", ["yordamchi","muallif","sarlavha"], "Dastyor ishga yordam beruvchi kishidir.", 83, "yordamchi, ko‘mak beruvchi"),
        ("Adibning kechinmasiga eng mos sarlavha qaysi?", ["Olisdagi tanish salom","Samolyotning tuzilishi","Yangi aeroport"], "Sarlavha ham joyni, ham ta’sirli voqeani bildiradi.", 82, "ona tilimda jarangladi"),
    ])

practice(
    "Husnixat. Rag‘bat qanday ta’sir qiladi?",
    ("Qahramonning fikri o‘zgarishi", "Muhammaddiyor avval xatosiz yozishni yetarli deb o‘ylaydi. Onasi chiroyli yozuvni kitoblarda ham ishlatish mumkinligini aytgach, bola yangi usulni sinaydi. Avvalgi va keyingi fikrini ikki ustunda yozing.", 84, "qaytadan ko‘chirishi kerak"),
    ("Agar boshqacha bo‘lganida", "Onasi mashqni ko‘rmasdan qoldirganida nima bo‘lishi mumkin edi? Hikoyaga uch gapli boshqa yakun yozing. O‘zingiz o‘ylab topgan oqibatni «ehtimol» so‘zi bilan ajrating.", 86, "Fikringizni yozing"),
    ("Qoralama nimaga kerak?", "Bola avval alohida varaqqa, keyin daftarga yozdi. Birinchi nusxaning foydasini tushuntiring.", ["Qoralama ustida maslahat olish mumkin.","Bola tavsiyani sinab ko‘rib, harflarini tekisladi."], "Qoralama xatoni topish va yozuvni yaxshilashga yordam berdi.", 85, "Qahramonimiz qoralama varaqqa"),
    [
        ("Bola avval nega mashqni qaytadan yozishni istamadi?", ["To‘g‘ri yozishning o‘zi yetarli deb o‘yladi.","Daftari yo‘q edi.","Hali yozishni bilmasdi."], "U husnixatning foydasini tushunmagan edi.", 84, "qaytadan ko‘chirishi kerak"),
        ("Onaning qaysi gapi bolani qiziqtirdi?", ["Yozuvidan kitoblarda foydalanish mumkinligi","Daftari tugagani","Maktab uzoqligi"], "Ona bolaning iqtidorini amalda qo‘llash imkonini ko‘rsatdi.", 85, "go‘zal yozuv yaratish ishtiyoqi"),
        ("Tuzatish uchun yozilgan dastlabki nusxa nima deyiladi?", "qoralama", "Qoralamaga o‘zgartish kiritish mumkin.", 85, "Qahramonimiz qoralama varaqqa"),
        ("«Ishtiyoq» so‘ziga eng yaqin birikma qaysi?", ["kuchli xohish","og‘ir yuk","sokin ovoz"], "Bola yangi yozuv yaratishni juda xohladi.", 85, "go‘zal yozuv yaratish ishtiyoqi"),
        ("Muqobil yakundagi taxminni qaysi so‘z bildiradi?", ["ehtimol","kecha","daftar"], "Ehtimol yuz berishi mumkin bo‘lgan holatga ishora qiladi.", 86, "Fikringizni yozing"),
    ])

practice(
    "Hikoya dalili va yonma-yon unlilar",
    ("Unlilarni tushirmang", "Talaffuzda ayrim tovushlar qisqa eshitiladi. Muallim so‘zida u va a, doimo so‘zida o va i yonma-yon yoziladi. Ular orasiga ortiqcha y yozmang.", 88, "unlilar yonma-yon keladi"),
    ("Xabarni manba bilan solishtiring", "Hikoyada bola qoralamani suratga olib onasiga yubordi. «U qoralamani devorga ilib qo‘ydi» xabarida qaysi ish almashib ketgan? Noto‘g‘ri qismni tuzating.", 87, "Noto‘g‘ri ma‘lumotlarni to‘g‘rilang"),
    ("Ikki xil tekshiruv", "«Mualim doyimo mashqni tekshiradi» gapini tahrir qiling.", ["Muallim so‘zida ikkita l yoziladi.","Doimo so‘ziga y qo‘shilmaydi."], "Muallim doimo mashqni tekshiradi.", 88, "muomala, muallim"),
    [
        ("«Bola qoralamani devorga ildi» xabaridagi ishni hikoyaga moslang.", ["Onasiga yubordi.","Suvga tashladi.","Yirtib tashladi."], "Bola qoralama suratini onasiga jo‘natgan.", 87, "Noto‘g‘ri ma‘lumotlarni to‘g‘rilang"),
        ("Bola yangi yozuv yaratishga qiziqib qolgani nimani ko‘rsatadi?", ["Uning munosabati o‘zgarganini","Dars tugaganini","Qog‘oz qolmaganini"], "Avval u mashqni qayta yozishni istamagan edi.", 87, "yangi yozuv ixtiro qilish ishtiyoqi"),
        ("«Momila» shaklini imloga muvofiq yozing.", "muomala", "Adabiy yozuvda u va o yonma-yon keladi.", 88, "muomala, muallim"),
        ("Qaysi so‘zda o va i yonma-yon yoziladi?", ["doimo","doyimo","domla"], "Doimo so‘zida ortiqcha y yo‘q.", 88, "unlilar yonma-yon keladi"),
        ("«Media» so‘zidagi yonma-yon unlilarni ketma-ket, bo‘shliqsiz yozing.", "ia", "Oxirgi ikki harf i va a.", 88, "unlilar yonma-yon keladi"),
    ])

practice(
    "Hoshimjonning xatosi. Sarlavha va epigraf",
    ("Epigrafni qanday tanlaymiz?", "Epigraf asar boshida kelib, asosiy fikrga yo‘l ochadigan qisqa iqtibos yoki hikmatdir. Sarlavhani o‘qib, mavzuga aloqador maqol tanlang. Nega mosligini bir gapda ayting.", 89, "Sarlavhalarga mos epigraflar"),
    ("Qahramonga baho", "Hoshimjon o‘qimay turib agronom bo‘lishni istaydi. Keyin bilimsiz mutaxassis bo‘la olmasligini anglaydi. Uning qaysi qarori xato edi? Javobda avvalgi orzusi bilan keyingi xulosasini qiyoslang.", 92, "Hoshimjonga xos sifatlarni"),
    ("Bilim haqida maqol", "Hoshimjonning tajribasiga «Bilagi zo‘r birni yiqar, bilimi zo‘r mingni» maqoli mosmi?", ["Qahramon maqsadga bilimsiz erishmoqchi bo‘ldi.","Maqol bilimning kuchini ta’kidlaydi."], "Maqol mos. Ikki matnda ham bilimning ahamiyati ko‘rsatilgan.", 92, "Men o‘qimasdan agronom"),
    [
        ("«Muomala odobi» sarlavhasiga qaysi epigraf mos?", ["Yaxshi so‘z — jon ozig‘i.","Yetti o‘lchab, bir kes.","Bugungi ishni ertaga qo‘yma."], "Yaxshi so‘z odamlar orasidagi muomalaga tegishli.", 89, "Sarlavhalarga mos epigraflar"),
        ("Hoshimjon qaysi kasbni egallashni istadi?", "agronom", "U agronom bo‘lishni orzu qilgan.", 92, "Men o‘qimasdan agronom"),
        ("«Xatosini bo‘yniga oldi» iborasi nimani bildiradi?", ["Xatosini tan oldi.","Xatosini yashirdi.","Boshqani aybladi."], "Ibora aybini tan olish ma’nosida ishlatilgan.", 92, "o‘z xatosini bo‘yniga olishdan"),
        ("Qaysi fikr qahramonning qaroriga aniq baho beradi?", ["U o‘qishning ahamiyatini avval yetarli tushunmagan.","U hech qachon orzu qilmagan.","U boshidan tajribali agronom bo‘lgan."], "Kasbni o‘qimasdan egallamoqchi bo‘lishi bunga dalil.", 92, "Hoshimjonga xos sifatlarni"),
        ("Qaysi so‘z imloga mos yozilgan?", ["tabiat","tabiyat","tabyat"], "I va a orasiga y yozilmaydi.", 92, "Men o‘qimasdan agronom"),
    ])

practice(
    "Qahramonning xulosasi va antonimlar",
    ("Zid ma’no", "Antonimlar bir jihatga ko‘ra zid ma’noni bildiradi. Baland va past balandlikni, foyda va zarar natijani ikki qarama-qarshi tomondan ifodalaydi.", 94, "Antonimlar qarama-qarshi"),
    ("Parchaga nom bering", "Sehrli qalpoqcha Hoshimjonga bilim yetishmaganini tushuntiradi. Shu suhbatga yangi sarlavha va epigraf tanlang. Keyin to‘rtta gapda mehnat va dangasalik oqibatlarini zid so‘zlar bilan qiyoslang.", 93, "sarlavha va epigraf"),
    ("Zid so‘zlar bir gapda", "Foyda va zarar so‘zlari bilan bitta gap tuzing.", ["Avval foyda keltiradigan ishni topaman.","Unga qarshi qo‘yiladigan ishni tanlayman."], "Qunt bilan o‘qish foyda keltiradi, vaqtni bekor o‘tkazish esa zarar keltiradi.", 94, "4 ta gap tuzib, daftaringizga yozing"),
    [
        ("Hoshimjon sarguzashtidan qanday xulosa kelib chiqadi?", ["Kasbni puxta o‘rganish zarur.","Qalpoq bilim o‘rnini bosadi.","Harakat qilish shart emas."], "Qahramon bilimsiz maqsadiga yetmadi.", 93, "yaxshi mutaxassis bo‘la olmaslikni"),
        ("Bilim yetishmaganini anglagan bola haqidagi parchaga mos nomni tanlang.", ["Xatodan chiqarilgan saboq","Yangi kiyimlar","Kuzgi hosil"], "Nom qahramon anglagan haqiqatni ifodalaydi.", 93, "sarlavha va epigraf"),
        ("Baland so‘zining zidini yozing.", "past", "Baland va past bitta belgiga ko‘ra zid.", 94, "Antonimlar qarama-qarshi"),
        ("Qaysi juftlik antonim?", ["foyda, zarar","foyda, naf","katta, ulkan"], "Foyda va zarar natijani qarama-qarshi ifodalaydi.", 94, "Antonimlar qarama-qarshi"),
        ("«Kecha va kunduz» juftligida kunduzga zid so‘zni yozing.", "kecha", "Bu yerda kecha tun ma’nosida kelgan.", 94, "Antonimlar qarama-qarshi"),
    ])

practice(
    "Ta’zir va so‘zning ma’nosi. Gap va amal",
    ("Gap va ishni solishtiring", "Bahromboy buvisining iltimosiga «xo‘p» deydi, ammo o‘yinni davom ettiradi. Buvisi uning iltimosiga xuddi shunday javob bergach, bola birovni kuttirish qandayligini tushunadi.", 95, "Bahromboy boshini ham"),
    ("Maqol va ibora", "Besh maqol yozib, zid ma’noli so‘zlarning tagiga chizing. So‘ng maymuncha «Qo‘ling gul bo‘lsin» tilagini nega noto‘g‘ri tushunganini ayting. So‘zma-so‘z va ko‘chma ma’noni ajrating.", 95, "5 ta maqol topib"),
    ("Pushaymonlik dalili", "Bahromboyning fikri o‘zgarganini qaysi harakati ko‘rsatadi?", ["Avval bola buvisiga yordam bermay, o‘ynab o‘tirgan.","Keyin o‘zi ignaga ip o‘tkazib berishni taklif qilgan."], "O‘zi yordam taklif qilishi pushaymonlikni ko‘rsatadi.", 96, "ignangizga ip o‘tkazib beraymi"),
    [
        ("Bahromboyning gapi bilan ishi nega mos kelmadi?", ["Xo‘p dedi, ammo ishni bajarmadi.","So‘radi va kutdi.","Ishni darrov bajardi."], "U o‘yinni davom ettirgan.", 95, "Bahromboy boshini ham"),
        ("«Ip o‘tkazib beraymi?» gapida qanday maqsad bor?", ["Yordam taklif qilish","Tanbeh berish","Xabar yetkazish"], "Bola buvisiga yordam bermoqchi.", 96, "ignangizga ip o‘tkazib beraymi"),
        ("«Qo‘ling gul bo‘lsin» tilagi nimani anglatadi?", ["Ishni mohirona bajar.","Gul uzib kel.","Qo‘lingni berkit."], "Bu hunarli bo‘lish haqidagi tilak.", 96, "Qo‘ling gul bo‘lsin degani"),
        ("Qahramonning o‘z xatosiga achinishi qaysi so‘z bilan ifodalanadi?", ["afsuslanish","maqtanish","quvonish"], "Afsuslanish qilgan ishidan pushaymonlikni bildiradi.", 97, "Bahromboyning o‘z qilmishidan"),
        ("«Yaxshi topib gapirar, yomon qopib» maqolidagi antonimlar qaysi?", ["yaxshi, yomon","topib, gapirar","yaxshi, topib"], "Yaxshi va yomon qarama-qarshi bahoni bildiradi.", 95, "5 ta maqol topib"),
    ])

sys.exit(finish())
