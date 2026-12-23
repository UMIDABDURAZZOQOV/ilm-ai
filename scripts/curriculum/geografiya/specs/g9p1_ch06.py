import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-9/"
def P(name, page, box, wipe=()): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, wipe=wipe)
start("geo-uz-g9-p1", 6, "Qishloq xo‘jaligi, transport va xizmatlar", "grade9/g9p1-ch06-qishloq-xizmat.json", first=33)
C = lambda n: ours(B + f"c-{n}.webp")
E8 = lambda n: ours(f"geografiya-8b/{n}.webp")
asm = P("asm-tuzilishi", 105, "55,69,526,291"); hud = P("hududlar-mahsuloti", 106, "232,69,540,252"); qx = P("qishloq-xojaligi", 107, "57,528,275,666")
xz = P("xizmat-omillari", 119, "285,137,529,372"); mo = P("markaziy-orinlar", 121, "67,375,195,607")
deh = C("dehqonchilik"); cho = C("chorva"); tyu = C("tyunen"); yuk = C("yuk"); aylan = C("yuk-aylanma")
sav = C("savdo"); ham = C("hamkorlar"); eks = C("eksport"); imp = C("import")
bug = E8("p075-bugdoy"); qor = E8("p076-qorakol"); toq = E8("p082-toqimachilik"); jar = E8("p083-toqimachilik-jarayoni"); oz = E8("p085-oziq-ovqat")
afr = E8("p091-afrosiyob"); qam = E8("p093-qamchiq"); tib = E8("p098-tibbiyot"); tal = E8("p097-talim")

lesson("Agrosanoat majmuasi",
    figures=[asm, hud],
    cards=[
        card("ASM nima?", "Dala + zavod + xizmat. Birga aholini boqadi.", 104, "Qishloq xo‘jaligi va u bilan bog‘liq", fig="p105-asm-tuzilishi", rule=True),
        card("1-bo‘g‘in — dala", "Dehqonchilik va chorvachilik.", 104, "Qishloq xo‘jaligida aholi uchun", rule=True),
        card("2-bo‘g‘in — qayta ishlash", "Paxtadan mato, sutdan pishloq. Narxi bir necha barobar oshadi.", 104, "chiqarilgan ip-kalava, mato", rule=True),
        card("3-bo‘g‘in — xizmat", "Traktor, o‘g‘it, omborxona, yuk mashinasi.", 104, "saqlash va tashishni amalga", rule=True),
        card("To‘rt mintaqa", "Sug‘orma yer, lalmi yer, cho‘l yaylovi, tog‘ yaylovi.", 105, "asosan suv manbalari bilan yaxshi", rule=True),
        card("Kim ko‘p yetishtiradi?", "Samarqand, Andijon, Toshkent viloyati oldinda.", 106, "cha Samarqand, Andijon va Toshkent", fig="p106-hududlar-mahsuloti", rule=True),
    ],
    examples=[
        ex("Qiymat o‘sishi", "1 kg paxta 8 000 so‘m, undan tikilgan ko‘ylak 80 000 so‘m deylik. Necha barobar?", ["80 000 : 8 000."], "10 barobar", 104, "tayyor kiyim mahsulotlarining"),
        ex("Pomidor zanjiri", "Dala → ? → do‘kon. O‘rtada nima?", ["Pomidor zavodga boradi.", "Pasta bo‘lib chiqadi."], "Konserva zavodi", 106, "uchun ham shunday qayta ishlash", fig="p105-asm-tuzilishi"),
    ],
    qs=[
        ch("ASM nechta bo‘g‘indan iborat?", ["3", "2", "5"], ["Dala, zavod, xizmat.", "3."], 106, "majmuasi qaysi uchta asosiy", fig="p105-asm-tuzilishi"),
        ch("Traktor zavodi qaysi bo‘g‘in?", ["Xizmat ko‘rsatuvchi", "Dehqonchilik", "Qayta ishlash"], ["Dalaga yordam beradi.", "Xizmat."], 104, "saqlash va tashishni amalga"),
        ch("Sholi qayerga ixtisoslashgan?", ["Xorazm", "Navoiy", "Jizzax"], ["Suvli yer.", "Xorazm."], 105, "Xorazm viloyatida sholichilik"),
        ch("Lalmi yerda nima ekiladi?", ["Bug‘doy va arpa", "Sholi", "Paxta"], ["Faqat yomg‘ir suvi.", "Bug‘doy, arpa."], 105, "asosan bug‘doy, arpa, dukkakli"),
        ch("Shahar atrofida nima ko‘p yetishtiriladi?", ["Sabzavot va tuxum", "Qorako‘l teri", "Paxta"], ["Tez sotilishi kerak.", "Sabzavot, parranda."], 106, "qoramolchilik va parrandachilik yetakchi"),
    ])

lesson("Dehqonchilik",
    figures=[qx, deh, bug],
    cards=[
        card("Ikki yo‘nalish", "Dehqonchilik — o‘simlik. Chorvachilik — hayvon.", 107, "Inson hayoti bilan bevosita", fig="p107-qishloq-xojaligi", rule=True),
        card("Paxta", "Qashqadaryo, Buxoro, Xorazm oldinda. Ip va mato bo‘ladi.", 107, "Qashqadaryo, Buxoro, Xorazm viloyat", rule=True),
        card("Bug‘doy", "Hamma viloyatda ekiladi. Eng ko‘pi — Qashqadaryo, Farg‘ona, Samarqand.", 108, "p hosil Qashqadaryo, Farg‘ona", fig="p075-bugdoy", rule=True),
        card("Sholi", "Suv ko‘p joyda: Xorazm, Qoraqalpog‘iston, Toshkent, Farg‘ona vodiysi.", 108, "Sholi asosan Xorazm", rule=True),
        card("Meva va sabzavot", "Farg‘ona vodiysi, Samarqand, Toshkent. Bir qismi eksportga.", 108, "Samarqand va Toshkent viloyatlari peshqadam", rule=True),
        card("Hosil ortyapti", "Don 7,3 dan 8,9 mln t ga chiqdi. Poliz eng tez o‘sdi — 35 foiz.", 108, "dehqonchilik mahsulotlari ishlab chiqarish hajmi", fig="c-dehqonchilik", rule=True),
    ],
    examples=[
        ex("Don necha foiz oshdi?", "7,3 → 8,9 mln t.", ["8,9 − 7,3 = 1,6.", "1,6 : 7,3 ≈ 0,22."], "≈ 22 foiz", 108, "dehqonchilik mahsulotlari ishlab chiqarish hajmi", fig="c-dehqonchilik"),
        ex("Kungaboqar qaysi ekin?", "Undan yog‘ olinadi.", ["Zavodga xomashyo bo‘ladi.", "Demak, texnik ekin."], "Texnik ekin", 107, "Texnik ekinlar bu"),
    ],
    qs=[
        ch("Qaysi biri texnik ekin?", ["Paxta", "Bug‘doy", "Kartoshka"], ["Zavodga xomashyo.", "Paxta."], 107, "Texnik ekinlar bu"),
        ch("Bug‘doy eng ko‘p yetishtiriladigan viloyat?", ["Qashqadaryo", "Navoiy", "Xorazm"], ["Lalmi yer ham katta.", "Qashqadaryo."], 108, "p hosil Qashqadaryo, Farg‘ona", fig="p075-bugdoy"),
        ch("Eng ko‘p hosil qaysi ekindan?", ["Sabzavot", "Uzum", "Paxta"], ["12 mln t.", "Sabzavot."], 108, "dehqonchilik mahsulotlari ishlab chiqarish hajmi", fig="c-dehqonchilik"),
        num("Kartoshka 2,8 dan 3,7 mln t ga oshdi. Necha mln t qo‘shildi?", "0.9", ["3,7 − 2,8.", "0,9."], 108, "dehqonchilik mahsulotlari ishlab chiqarish hajmi", unit="mln t", fig="c-dehqonchilik"),
        ch("Sholi nega Xorazmda?", ["Suv va issiqlik bor", "Tog‘ baland", "Yomg‘ir ko‘p"], ["Amudaryo yonida.", "Sholi suvni sevadi."], 108, "Sholi asosan Xorazm"),
        ch("Yer yuzida chuchuk suvning ko‘pi qayerga ketadi?", ["Qishloq xo‘jaligiga", "Zavodlarga", "Uylarga"], ["70 foiz.", "Dalaga."], 108, "yuqori hosil olish dunyo qishloq"),
    ])

lesson("Chorvachilik",
    figures=[cho, qor],
    cards=[
        card("Nimalar boqiladi?", "Qoramol, qo‘y, echki, ot, parranda. Yana baliq, asalari, ipak qurti.", 108, "qoramolchilik, yilqichilik, parrandachilikka", rule=True),
        card("Qorako‘l qo‘yi", "Cho‘l yaylovida. Terisi qimmat. Qashqadaryo birinchi.", 108, "tashqari barcha hududlarda boqiladi", fig="p076-qorakol", rule=True),
        card("Qoramol", "14,4 mln bosh. Go‘sht va sut uchun, hamma viloyatda.", 108, "Yirik shoxli qoramol ham barcha", rule=True),
        card("Parranda", "106,6 mln bosh. Toshkent va Samarqand viloyatlarida ko‘p.", 109, "tonda parrandalar soni 106,6 mln", fig="c-chorva", rule=True),
        card("Tuya", "Qurg‘oqchil joyda: Buxoro, Navoiy, Qoraqalpog‘iston.", 109, "tuyachilik rivojlangan asosiy", rule=True),
        card("Pilla", "Ipak qurti faqat tut bargini yeydi. Samarqand, Andijon, Buxoro oldinda.", 109, "Ipak qurti tut bargi bilan", rule=True),
    ],
    examples=[
        ex("Kishi boshiga parranda", "106,6 mln parranda, 37,5 mln kishi.", ["106,6 : 37,5 ≈ 2,8."], "≈ 3 ta", 109, "tonda parrandalar soni 106,6 mln", fig="c-chorva"),
        ex("Tut daraxtining ikki foydasi", "Kanal bo‘yida nega tut ekiladi?", ["Bargi — qurtga ovqat.", "Ildizi qirg‘oqni ushlaydi."], "Ozuqa va himoya", 109, "Tut daraxti ekinlarni kuchli"),
    ],
    qs=[
        ch("Qo‘y-echki eng ko‘p viloyat?", ["Qashqadaryo", "Andijon", "Namangan"], ["Yaylovi katta.", "Qashqadaryo."], 108, "bosh soni bo‘yicha Qashqadaryo"),
        ch("Ipak qurti nima yeydi?", ["Tut bargini", "Paxta gulini", "Bug‘doy donini"], ["Faqat bitta barg.", "Tut."], 109, "Ipak qurti tut bargi bilan"),
        num("Qoramol 12,5 dan 14,4 mln ga oshdi. Necha mln bosh qo‘shildi?", "1.9", ["14,4 − 12,5.", "1,9."], 108, "Yirik shoxli qoramol ham barcha", unit="mln", fig="c-chorva"),
        ch("Tuya qayerda boqiladi?", ["Navoiyda", "Andijonda", "Toshkent shahrida"], ["Cho‘l kerak.", "Navoiy."], 109, "tuyachilik rivojlangan asosiy"),
        ch("Parranda fermasi nega shahar yonida?", ["Tuxum tez sotiladi", "Tovuq shaharni sevadi", "Yer arzon"], ["Xaridor yaqin.", "Tuxum yangi yetadi."], 109, "Bu tarmoqda Toshkent va"),
        ch("Baliq ovlashda kim yetakchi?", ["Xorazm", "Jizzax", "Namangan"], ["Ko‘l va hovuz ko‘p.", "Xorazm."], 109, "bo‘yicha Xorazm viloyati yetakchi"),
    ])

lesson("Shahar atrofidagi halqalar",
    figures=[tyu],
    cards=[
        card("Savol", "Nega pomidor shahar yonida, bug‘doy uzoqda ekiladi?", 110, "Qishloq xo‘jaligi tarmoqlarini oqilona", rule=True),
        card("Shaharga yaqin", "Yer qimmat, tashish arzon. Sut, sabzavot, gul — tez buziladi.", 110, "Unda shaharga yaqinlashgan sari yer", fig="c-tyunen", rule=True),
        card("Shahardan uzoq", "Yer arzon, tashish qimmat. Bug‘doy, paxta — buzilmaydi.", 110, "ekin maydonni talab qiladigan", fig="c-tyunen", rule=True),
        card("Tyunen modeli", "Nemis olimi buni 1826-yilda halqalar bilan ko‘rsatgan.", 110, "shahar atrofida turli qishloq xo‘jaligi", rule=True),
        card("Toshkentda tekshiramiz", "Toshkent tumanida paxta 0, sabzavot 57 foiz. Uzoqdagi Oqqo‘rg‘onda paxta 49, sabzavot 4.", 111, "1 Toshkent 0 25 57 15 3", rule=True),
    ],
    examples=[
        ex("Qibraymi, Bo‘kami?", "Bir tumanda paxta 0, ikkinchisida 40 foiz. Qaysi biri Toshkentga yaqin?", ["Yaqin joyda paxta ekilmaydi.", "0 foiz — Qibray."], "Qibray", 111, "3 Qibray 0 32 28 25 16"),
        ex("Sutchi", "Sut 5 soatda aynisin. Fermani qayerga quramiz?", ["Tez yetkazish kerak.", "Yaqin halqa."], "Shahar yoniga", 110, "masalan, sabzavot, meva va rezavorlar", fig="c-tyunen"),
    ],
    qs=[
        ch("Shahar yonida nima yetishtirgan ma’qul?", ["Ko‘kat va sut", "Bug‘doy", "Paxta"], ["Tez buziladi.", "Ko‘kat, sut."], 110, "masalan, sabzavot, meva va rezavorlar", fig="c-tyunen"),
        ch("Shahardan uzoqlashsak, yer narxi nima bo‘ladi?", ["Arzonlashadi", "Qimmatlashadi", "O‘zgarmaydi"], ["Talab kam.", "Arzon."], 110, "shahardan uzoqlashgan sari yer narxi"),
        ch("Bo‘kada ekinlarning ko‘pi nima?", ["Bug‘doy va paxta", "Gul va ko‘kat", "Kartoshka"], ["43 va 40 foiz.", "Uzoq tuman."], 111, "10 Bo‘ka 40 43 5 8 4"),
        num("Chinozda paxta 39, bug‘doy 42 foiz. Birga necha foiz?", "81", ["39 + 42.", "81."], 111, "8 Chinoz 39 42 11 5 3", unit="%"),
        ch("Halqalar qayerda buziladi?", ["Tog‘ yoki cho‘l bo‘lsa", "Yer hamma joyda bir xil bo‘lsa", "Yo‘l tekis bo‘lsa"], ["Model tekis yer uchun.", "Tog‘ halqani buzadi."], 110, "suv va tuproq sharoiti bir tekis"),
    ])

lesson("Yengil va oziq-ovqat sanoati",
    figures=[toq, jar, oz],
    cards=[
        card("Yengil sanoat", "Paxta tozalash, ip, mato, kiyim, poyabzal, gilam.", 112, "Yengil sanoat tarkibiga paxta", fig="p082-toqimachilik", rule=True),
        card("Ko‘p qo‘l kerak", "Tikish va bezashni mashina to‘liq qila olmaydi. Shuning uchun aholi zich joyda.", 112, "tikuvchilik, trikotaj va poyabzal", rule=True),
        card("Paxtadan ko‘ylakkacha", "Tozalash → ip → mato → tikish.", 112, "bosqichlarda amalga oshiriladi", fig="p083-toqimachilik-jarayoni", rule=True),
        card("Mashhur shaharlar", "Marg‘ilon — atlas. Xiva — gilam. Rishton — kulolchilik.", 113, "Rishton kulolchilik buyumlari", rule=True),
        card("Oziq-ovqat", "Un, moy, sut, konserva. Dala va xaridor yaqinida, hamma viloyatda bor.", 114, "Oziq-ovqat sanoati korxonalari odatda", fig="p085-oziq-ovqat", rule=True),
        card("Kim yetakchi?", "Un — Toshkent, Sirdaryo. Yog‘ — Namangan, Samarqand, Jizzax.", 114, "ishlab chiqarishda esa Namangan", rule=True),
    ],
    examples=[
        ex("Paxta zavodi qayerda?", "Paxta tozalash zavodi: dala yonidami, poytaxtdami?", ["Paxta yengil, lekin hajmi katta.", "Chigiti ajralsa, tashish oson."], "Dala yonida", 112, "Paxta tozalash, pillakashlik"),
        ex("Non zavodi qayerda?", "Non tez qotadi. Zavod qayerda bo‘lsin?", ["Xaridorga yangi yetsin.", "Shahar ichida."], "Xaridor yonida", 114, "Oziq-ovqat sanoati korxonalari odatda", fig="p085-oziq-ovqat"),
    ],
    qs=[
        ch("Tikuv fabrikasi uchun eng muhim nima?", ["Ishchi kuchi", "Ko‘mir koni", "Katta daryo"], ["Qo‘l mehnati ko‘p.", "Ishchi."], 112, "tikuvchilik, trikotaj va poyabzal"),
        ch("Marg‘ilon nima bilan mashhur?", ["Atlas", "Avtomobil", "Marmar"], ["Ipak mato.", "Atlas."], 113, "Masalan, Marg‘ilon atlas"),
        ch("To‘g‘ri tartib qaysi?", ["Tozalash → ip → mato → kiyim", "Mato → ip → tozalash → kiyim", "Ip → kiyim → mato → tozalash"], ["Avval chigitdan ajratamiz.", "Oxiri — tikish."], 112, "bosqichlarda amalga oshiriladi", fig="p083-toqimachilik-jarayoni"),
        ch("Un nima mahsuloti?", ["Sanoat", "Dehqonchilik", "Chorvachilik"], ["Bug‘doy — dala, un — zavod.", "Sanoat."], 112, "mahsulotlari, un va ip-kalava"),
        ch("Oziq-ovqat zavodlari nega hamma viloyatda bor?", ["Dala ham, xaridor ham hamma joyda", "Faqat davlat quradi", "Suvi kerak emas"], ["Xomashyo — mahalliy.", "Odam hamma joyda ovqat yeydi."], 114, "Oziq-ovqat sanoati mamlakatimizning deyarli"),
    ])

lesson("Transport",
    figures=[yuk, aylan, afr, qam],
    cards=[
        card("Uch xil transport", "Quruqlik: avtomobil, temiryo‘l, quvur. Suv. Havo.", 115, "Suv transporti dengiz va ichki", rule=True),
        card("Yuk va yuk aylanmasi", "Yuk — necha tonna. Aylanma — tonna × km.", 115, "ko‘payt- masi, tonna-km", rule=True),
        card("Avtomobil", "Yukning 91 foizi unda. Lekin yaqin masofaga.", 116, "keladi (2024-yilda jami tashilgan", fig="c-yuk", rule=True),
        card("Temiryo‘l va quvur", "Kam yuk oladi, lekin juda uzoqqa. Shuning uchun aylanmasi katta.", 116, "larida esa uzoq masofaga tashilishi", fig="c-yuk-aylanma", rule=True),
        card("Qamchiq tunneli", "19,2 km. Farg‘ona vodiysini Toshkent bilan bog‘ladi. 2016-yil.", 117, "uning 19,2 km qismi", fig="p093-qamchiq", rule=True),
        card("Yo‘lovchi", "95,8 foizi avtomobilda. Metroda — 3,9 foiz.", 116, "transportining yo‘lovchi tashishdagi", fig="p091-afrosiyob", rule=True),
    ],
    examples=[
        ex("Yuk aylanmasi", "20 t yuk 300 km ga tashildi.", ["20 · 300 = 6 000."], "6 000 tonna-km", 115, "ko‘payt- masi, tonna-km"),
        ex("Qaysi transport?", "Ko‘mir 900 km ga boradi. Nimada tashiymiz?", ["Og‘ir va ko‘p.", "Shoshilinch emas."], "Temiryo‘lda", 117, "uzoq masofaga tashishda esa", fig="c-yuk-aylanma"),
    ],
    qs=[
        num("50 t yuk 200 km ga tashildi. Yuk aylanmasi necha tonna-km?", "10000", ["50 · 200.", "10 000."], 115, "ko‘payt- masi, tonna-km", unit="t-km"),
        ch("Yukning ko‘pini nima tashiydi?", ["Avtomobil", "Temiryo‘l", "Samolyot"], ["91 foiz.", "Avtomobil."], 116, "keladi (2024-yilda jami tashilgan", fig="c-yuk"),
        ch("Suv transporti nega kam?", ["Dengizimiz yo‘q", "Kemalar qimmat", "Daryolar muzlagan"], ["Quruqlik ichidamiz.", "Dengiz yo‘q."], 116, "Quruqlik ichkarisida joylashgani"),
        ch("Angren–Pop yo‘li nimani bog‘ladi?", ["Toshkent va Farg‘ona vodiysini", "Xorazm va Buxoroni", "Termiz va Qarshini"], ["Qamchiq dovoni.", "Vodiy bilan Toshkent."], 117, "gan hududlari bilan mustahkam transport", fig="p093-qamchiq"),
        ch("Gaz qanday tashiladi?", ["Quvurda", "Kemada", "Samolyotda"], ["Yer ostidagi quvur.", "Quvur transporti."], 116, "Ammo yuk aylanmasi", fig="c-yuk-aylanma"),
        ch("Eng tez, lekin eng qimmat transport?", ["Havo", "Temiryo‘l", "Quvur"], ["Samolyot.", "Havo."], 115, "vertolyotlar orqali tezkor"),
    ])

lesson("Xizmat ko‘rsatish sohalari",
    figures=[xz, tib, tal],
    cards=[
        card("Ikki guruh", "Biri — buyumni yetkazadi: savdo, tashish, aloqa. Ikkinchisi — odamga: maktab, shifoxona, sport.", 118, "Savdo Uy- joy kommunal", rule=True),
        card("Turmush sifati", "Xizmat yaxshi shaharga odamlar ko‘chib keladi.", 119, "yo‘lga qo‘yilgan shaharlar aholini", fig="p098-tibbiyot", rule=True),
        card("Nimaga qarab ochiladi?", "Aholi soni, yoshi, daromadi, yo‘l va talabga qarab.", 119, "aholining daromadlari hamda transport", fig="p119-xizmat-omillari", rule=True),
        card("Har kungi xizmat", "Do‘kon, maktab, sartarosh. Kichik qishloqda ham bor.", 119, "sartaroshxonalar, oshxonalar kichik", rule=True),
        card("Ahyonda kerak xizmat", "Yurist, uy sotuvchi firma, katta klinika. Faqat shaharda.", 119, "Epi - zodik ravishda talab", rule=True),
        card("Yo‘l bo‘yida", "Yoqilg‘i, oshxona, mehmonxona, do‘kon. Yo‘lovchi ko‘p.", 120, "korxonalari serqatnov transport", rule=True),
    ],
    examples=[
        ex("Dorixona va teatr", "Qishloqda dorixona bor, teatr yo‘q. Nega?", ["Dori tez-tez kerak.", "Teatrga ko‘p tomoshabin kerak."], "Talab yetarli emas", 119, "Muayyan aholi punkti"),
        ex("Yoqilg‘i shoxobchasi", "Ikki joy: katta yo‘l va tor ko‘cha. Qaysi biri?", ["Mashina qayerda ko‘p?", "Katta yo‘lda."], "Katta yo‘l bo‘yida", 120, "korxonalari serqatnov transport", fig="p119-xizmat-omillari"),
    ],
    qs=[
        ch("Qaysi biri har kuni kerak?", ["Oziq-ovqat do‘koni", "Uy sotuvchi firma", "Yurist maslahati"], ["Har kuni ovqat yeymiz.", "Do‘kon."], 119, "sartaroshxonalar, oshxonalar kichik"),
        ch("Ko‘z jarrohligi klinikasi qayerda bo‘ladi?", ["Yirik shaharda", "Har bir qishloqda", "Yo‘l bo‘yida"], ["Kam kishiga kerak.", "Yirik shahar."], 122, "ko‘z mikroxirurgiya klinikasi", fig="p098-tibbiyot"),
        ch("Ta’lim qaysi guruhga kiradi?", ["Odamga xizmat", "Buyum yetkazish", "Sanoat"], ["Bilim beradi.", "Odamga xizmat."], 118, "Jismoniy tarbiya va sport", fig="p097-talim"),
        ch("Yangi mahallada yosh oilalar ko‘p. Nima ochamiz?", ["Bog‘cha", "Muzey", "Aeroport"], ["Bolalar bor.", "Bog‘cha."], 119, "aholining daromadlari hamda transport", fig="p119-xizmat-omillari"),
        ch("Oshxonalar nega katta yo‘l bo‘yida?", ["Yo‘lovchi ko‘p", "Yer unumdor", "Havo salqin"], ["Mijozlar o‘tib ketadi.", "Yo‘lovchi ko‘p."], 120, "korxonalari serqatnov transport"),
    ])

lesson("Markaziy o‘rinlar",
    figures=[mo],
    cards=[
        card("Markaziy o‘rin", "Atrofdagi kichik joylarga xizmat qiladigan shahar.", 121, "atrofidagi kichikroq aholi punktlariga", rule=True),
        card("Uch pog‘ona", "Qishloq → kichik shahar → yirik shahar.", 121, "harcha – o‘rta pog‘ona", fig="p121-markaziy-orinlar", rule=True),
        card("Nega pog‘onali?", "Kichik joyda talab kam. Klinika u yerda yopilib qoladi.", 121, "punktlarida esa ko‘p turdagi xizmatlarga", rule=True),
        card("Masofa", "Nonga 300 m yuramiz. Yaxshi shifokorga 200 km boramiz.", 121, "dan shunchalik yaqin masofada", rule=True),
        card("Bizda", "Tuman markazi — tumanga, viloyat markazi — viloyatga, Toshkent — hammaga.", 119, "viloyat markazlari o‘z viloyatlariga", rule=True),
    ],
    examples=[
        ex("Qaysi pog‘ona?", "Universitet, tish shifokori, non do‘koni. Qaysi biri qayerda?", ["Non — qishloqda ham.", "Tish shifokori — tuman markazida.", "Universitet — yirik shaharda."], "Quyi, o‘rta, yuqori", 122, "oliy ta‘lim tashkiloti", fig="p121-markaziy-orinlar"),
        ex("Denov", "Surxondaryoda markaz — janubda, Termizda. Shimoldagilar qayerga boradi?", ["Termiz uzoq.", "Shimolda katta shahar — Denov."], "Denovga", 122, "viloyat markazi uning janubiy"),
    ],
    qs=[
        ch("Eng yuqori pog‘ona qaysi?", ["Yirik shahar", "Tuman markazi", "Qishloq"], ["Xizmat eng ko‘p.", "Yirik shahar."], 121, "atrofidagi kichikroq aholi punktlariga", fig="p121-markaziy-orinlar"),
        ch("Qaysi biri qishloqda ham bo‘ladi?", ["Umumta’lim maktabi", "Avtomobil saloni", "Universitet"], ["Har kuni kerak.", "Maktab."], 122, "umumta‘lim maktabi"),
        ch("Qaysi xizmat uchun odam eng uzoqqa boradi?", ["Murakkab jarrohlik", "Soch oldirish", "Non olish"], ["Kam uchraydi, muhim.", "Jarrohlik."], 121, "uzoqroqqa borishlari ham mumkin"),
        ch("Shahar kattalashsa, xizmat hududi nima bo‘ladi?", ["Kengayadi", "Torayadi", "O‘zgarmaydi"], ["Ko‘proq odam keladi.", "Kengayadi."], 121, "xizmat ko‘rsatish masofasi (radiusi)"),
        ch("Viloyat markazi kimga xizmat qiladi?", ["Butun viloyatga", "Faqat o‘z mahallasiga", "Butun dunyoga"], ["Pog‘onani eslang.", "Viloyatga."], 119, "viloyat markazlari o‘z viloyatlariga"),
    ])

lesson("Tashqi iqtisodiy aloqalar",
    figures=[sav, ham, eks, imp],
    cards=[
        card("Eksport va import", "Eksport — chetga sotamiz. Import — chetdan olamiz.", 123, "Tashqi iqtisodiy aloqalarning eng muhim", rule=True),
        card("Aylanma va saldo", "Aylanma = eksport + import. Saldo = eksport − import.", 123, "Tashqi savdo balansi", rule=True),
        card("2024-yil", "Eksport 27,3, import 39,9 mlrd dollar. Saldo −12,6: ko‘proq olamiz.", 123, "Tashqi savdo aylanmasi – mamlakat", fig="c-savdo", rule=True),
        card("Asosiy hamkorlar", "Xitoy, Rossiya, Qozog‘iston, Turkiya, Koreya — savdoning yarmi.", 123, "Bu besh ta mamlakatga", fig="c-hamkorlar", rule=True),
        card("Nima sotamiz?", "Xizmat va oltin — yarmidan ko‘pi. Keyin to‘qimachilik, meva-sabzavot.", 124, "bekiston boshqa mamlakatlarga eng", fig="c-eksport", rule=True),
        card("Nima olamiz?", "Eng ko‘pi — mashina va uskuna: 37,7 foiz.", 124, "importida mashina va asbob", fig="c-import", rule=True),
    ],
    examples=[
        ex("Xitoy bilan savdo", "Eksport 2 054,9, import 10 431,8 mln dollar.", ["Aylanma: 2 054,9 + 10 431,8 = 12 486,7.", "Saldo: 2 054,9 − 10 431,8 = −8 376,9."], "12,5 mlrd; saldo −8,4 mlrd", 125, "itoy 2054,9 10431,8"),
        ex("Paxtami, ko‘ylakmi?", "Qaysi birini sotish foydali?", ["Ko‘ylak qimmatroq.", "Ish joyi ham yurtda qoladi."], "Ko‘ylakni", 124, "kunda esa paxta xomashyosi"),
    ],
    qs=[
        num("Eksport 27,3, import 39,9 mlrd. Saldo necha mlrd dollar?", "-12.6", ["27,3 − 39,9.", "−12,6."], 123, "Tashqi savdo balansi", unit="mlrd", fig="c-savdo"),
        ch("Eng yirik savdo hamkorimiz?", ["Xitoy", "Turkiya", "Germaniya"], ["18,9 foiz.", "Xitoy."], 123, "Bu borada, ayniqsa, Xitoy", fig="c-hamkorlar"),
        ch("Importda birinchi nima?", ["Mashina va uskuna", "Oltin", "Paxta"], ["37,7 foiz.", "Mashina."], 124, "importida mashina va asbob", fig="c-import"),
        num("Rossiyaga eksport 3 683, import 7 947 mln dollar. Aylanma necha mln?", "11630", ["3 683 + 7 947.", "11 630."], 125, "Rossiya 3682,9 7947,3", unit="mln"),
        ch("Saldo manfiy bo‘lsa, bu nima degani?", ["Import eksportdan ko‘p", "Eksport importdan ko‘p", "Savdo yo‘q"], ["Eksport − import < 0.", "Ko‘proq olamiz."], 123, "Tashqi savdo balansi"),
        ch("Eksportda paxta tolasining o‘rnini nima egalladi?", ["Tayyor to‘qimachilik mahsuloti", "Xom teri", "Ko‘mir"], ["Paxta yurtda qayta ishlanadi.", "Mato va kiyim."], 124, "kunda esa paxta xomashyosi", fig="c-eksport"),
    ])

sys.exit(finish())
