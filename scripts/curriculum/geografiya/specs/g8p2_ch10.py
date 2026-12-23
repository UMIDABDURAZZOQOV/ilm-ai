import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-8b/"
def P(name, page, box, turn=0): return pic(B + f"p{page:03d}-{name}.webp", page, box, raw=True, turn=turn)
start("geo-uz-g8-p2", 10, "Quyi Amudaryo rayoni va takrorlash", "grade8/g8p2-ch10-quyi-amudaryo.json", first=58)
qa = P("quyi-amudaryo", 161, "327,208,433,360")
sho = P("sholi", 162, "53,41,212,135")
xos = P("xorazm-salmogi", 163, "298,148,433,358")
xo = P("xorazm", 164, "55,43,450,313")
xiva = P("xiva", 165, "311,43,433,225")
otov = P("otov", 166, "53,42,153,185")
mil = P("milliy-tarkib", 166, "133,432,376,551")
qqs = P("qoraqalpoq-salmogi", 167, "299,304,434,514")
qq = P("qoraqalpogiston", 168, "52,42,451,312.5")
ray = P("iqtisodiy-rayonlar", 107, "334,42,434,526")

lesson("Quyi Amudaryo iqtisodiy rayoni",
    figures=[qa, sho],
    cards=[
        card("Tarkibi", "Qoraqalpog‘iston Respublikasi va Xorazm viloyati.", 161, "Bu rayon Qoraqalpog‘iston Respublikasi", fig="p161-quyi-amudaryo", rule=True),
        card("Hayot — daryo bo‘yida", "Odamlar Amudaryo atrofida. Orolga yaqinlashgan sari aholi kamayadi.", 161, "Aholi Orol dengiziga tomon", fig="p161-quyi-amudaryo", rule=True),
        card("Sholi", "Yurtimiz sholisining yarmidan ko‘pi shu yerda.", 161, "sholining yarmidan ko‘pini", fig="p162-sholi", rule=True),
        card("Yaylov", "Qishloq xo‘jaligi yerining 90 foizi. Qorako‘l qo‘yi boqiladi.", 161, "ning deyarli 90 foizi yaylov", rule=True),
        card("Yangi sanoat", "Qo‘ng‘irot — soda. Ustyurt — gaz-kimyo.", 162, "Ustyurt gaz-kimyo majmuaga", rule=True),
        card("Tuyamo‘yin", "Suv ombori va GES. Suv ham, elektr ham beradi.", 162, "bo‘lgan Tuyamo‘yin", rule=True),
    ],
    examples=[
        ex("Nega sholi shu yerda?", "Sholiga ko‘p suv va issiqlik kerak.", ["Amudaryo yonida.", "Yoz issiq, yer tekis."], "Suv va issiqlik bor", 161, "sholining yarmidan ko‘pini", fig="p162-sholi"),
        ex("Suv kam yilda-chi?", "Amudaryoga suv kam keldi. Eng ko‘p kim qiynaladi?", ["Suvni avval yuqoridagilar oladi.", "Bu rayon eng oxirida."], "Quyi oqimdagilar", 161, "Tabiiy tafovutlar aholining", fig="p161-quyi-amudaryo"),
    ],
    qs=[
        ch("Bu rayonga nima kiradi?", ["Qoraqalpog‘iston va Xorazm", "Buxoro va Xorazm", "Navoiy va Qoraqalpog‘iston"], ["Xaritada Nukus va Urganch.", "Shu ikkisi."], 161, "Bu rayon Qoraqalpog‘iston Respublikasi", fig="p161-quyi-amudaryo"),
        ch("Soda zavodi qayerda?", ["Qo‘ng‘irotda", "Xivada", "Mo‘ynoqda"], ["Tuz va ohaktosh yaqin.", "Qo‘ng‘irot."], 162, "irot soda zavodi"),
        ch("Bu yerda qaysi don ko‘p?", ["Sholi", "Arpa", "Javdar"], ["Suvda o‘sadi.", "Sholi."], 161, "sholining yarmidan ko‘pini", fig="p162-sholi"),
        ch("Orolga yaqin joyda nega odam oz?", ["Suv yo‘q, yer sho‘r", "Tog‘ baland", "O‘rmon qalin"], ["Dengiz qurigan.", "Yashash qiyin."], 161, "Aholi Orol dengiziga tomon"),
        num("Navoiy–Nukus temiryo‘li 345 km. Poyezd 69 km/soat yursa, necha soat?", "5", ["345 : 69.", "5."], 162, "345 kilometrlik Navoiy", unit="soat"),
    ])

lesson("Xorazm viloyati",
    figures=[xo, xos, xiva],
    cards=[
        card("Kichik va tekis", "Hududi 1,3 foiz. Yer Amudaryo loyqasidan hosil bo‘lgan.", 163, "yuzasi tekis bo‘lib, daryo", fig="p163-xorazm-salmogi", rule=True),
        card("Kanallar", "Shovot, Polvon va boshqalar suvni hammaga tarqatadi.", 163, "Polvon, Yermish, Shovot", fig="p164-xorazm", rule=True),
        card("Dala", "Paxta, sholi, qovun. Gurlan — sholi yurti.", 163, "Gurlan tumanida esa", fig="p164-xorazm", rule=True),
        card("Qalin paxsa uy", "Yozda salqin, qishda iliq. Yerto‘la yo‘q: yerosti suvi yaqin.", 163, "Qalin paxsa devor uy", rule=True),
        card("Urganch", "Viloyat markazi. Paxta, moy, mato korxonalari.", 165, "Urganch viloyatning", rule=True),
        card("Xiva", "Ichan qal’a. Al-Xorazmiy yurti, sayyohlar shahri.", 165, "Xiva viloyatdagi qadimiy", fig="p165-xiva", rule=True),
    ],
    examples=[
        ex("Zichlik", "1 805 ming kishi, 6,1 ming kv. km.", ["1 805 : 6,1 ≈ 296."], "296 kishi — zich", 171, "asosiy ijtimoiy ko‘rsatkichlar"),
        ex("Paxsa uyning siri", "Ko‘chada 42 °C, uyda 26 °C. Farqi?", ["42 − 26 = 16.", "Qalin devor issiqni sekin o‘tkazadi."], "16 °C salqin", 163, "Qalin paxsa devor uy"),
    ],
    qs=[
        ch("Xorazmda yerto‘la nega qazilmaydi?", ["Yerosti suvi yaqin", "Yer qattiq tosh", "Taqiqlangan"], ["Chuqur suvga to‘ladi.", "Suv yaqin."], 163, "Yerosti suvi yer yuza"),
        ch("Viloyat markazi?", ["Urganch", "Xiva", "Pitnak"], ["Xaritada katta harfda.", "Urganch."], 165, "Urganch viloyatning", fig="p164-xorazm"),
        ch("Sholi eng ko‘p ekiladigan tuman?", ["Gurlan", "Hazorasp", "Yangiariq"], ["Shimolda.", "Gurlan."], 163, "Gurlan tumanida esa"),
        ch("Xiva nima bilan mashhur?", ["Qadimiy obidalar", "Neft", "Tog‘ kurorti"], ["Rasmda minora.", "Obidalar."], 165, "Xiva viloyatdagi qadimiy", fig="p165-xiva"),
        num("Aholida ulushi 5,5, hududda 1,3 foiz. Farqi?", "4.2", ["5,5 − 1,3.", "4,2."], 163, "viloyatining salmog‘i", unit="%", fig="p163-xorazm-salmogi"),
    ])

lesson("Qoraqalpog‘iston Respublikasi",
    figures=[qq, qqs, mil, otov],
    cards=[
        card("Eng katta hudud", "Yurtimizning 37 foizi. Aholisi 5,6 foiz.", 165, "Respublikasi mamlakatimizning shimoli", figs=["p168-qoraqalpogiston", "p167-qoraqalpoq-salmogi"], rule=True),
        card("Xalqi", "O‘zbek, qoraqalpoq, qozoq birga yashaydi.", 166, "Aholining 1/3 qismini o‘zbeklar", fig="p166-milliy-tarkib", rule=True),
        card("O‘tov", "Cho‘lning ko‘chma uyi. Nukusda o‘tov jundan to‘qiladi.", 166, "dagi jundan o‘tov", fig="p166-otov", rule=True),
        card("Dala va yaylov", "Sholi, paxta, beda. Cho‘lda qo‘y va tuya.", 166, "beda va sholi yetishtirish", rule=True),
        card("Nukus va Taxiatosh", "Nukus — poytaxt. Taxiatosh — elektr va to‘g‘on.", 168, "Respublikada 12 ta shahar", fig="p168-qoraqalpogiston", rule=True),
        card("Mo‘ynoq", "Dengiz porti edi. Orol quridi, dengiz uzoqda qoldi.", 169, "dengizi sohilidagi sobiq port", rule=True),
    ],
    examples=[
        ex("Zichlik", "1 842 ming kishi, 166,6 ming kv. km.", ["1 842 : 166,6 ≈ 11."], "Bir kv. km da 11 kishi", 171, "asosiy ijtimoiy ko‘rsatkichlar"),
        ex("Mo‘ynoq saboqi", "Nega port shahar portsiz qoldi?", ["Daryo suvi dalaga ko‘p olindi.", "Orolga suv yetib bormadi.", "Qirg‘oq uzoqlashdi."], "Dengiz qurigani uchun", 169, "Orol suv sathining"),
    ],
    qs=[
        ch("Poytaxti?", ["Nukus", "To‘rtko‘l", "Mo‘ynoq", "Beruniy"], ["1939-yildan beri.", "Nukus."], 168, "Respublikada 12 ta shahar", fig="p168-qoraqalpogiston"),
        ch("Mo‘ynoqda ilgari nima bo‘lgan?", ["Dengiz porti", "Oltin koni", "Metro"], ["Orol bo‘yida edi.", "Port."], 169, "dengizi sohilidagi sobiq port"),
        num("Aholining 40,0 foizi o‘zbek, 36,9 foizi qoraqalpoq. Birga necha foiz?", "76.9", ["40,0 + 36,9.", "76,9."], 166, "aholisining milliy tarkibi", unit="%", fig="p166-milliy-tarkib"),
        ch("Eng yirik elektr stansiya?", ["Taxiatosh IES", "Sirdaryo IES", "Farhod GES"], ["Amudaryo bo‘yida.", "Taxiatosh."], 167, "IES shular ichida eng"),
        ch("Bu yer hududining ko‘p qismi nima?", ["Cho‘l yaylov", "Bog‘", "Tog‘ o‘rmoni"], ["Xaritada sarg‘ish rang.", "Cho‘l."], 167, "Keng yaylovlar va Amudaryo", fig="p168-qoraqalpogiston"),
    ])

lesson("O‘zbekiston rayonlari: takrorlash",
    figures=[ray, table("rayon-solishtirish", ["Rayon", "Aholisi (2017), mln", "Maydoni, ming kv. km", "Asosiy ishi"], [
        ["Toshkent", "5,3", "15,6", "Metall, mashina, elektr"],
        ["Mirzacho‘l", "2,1", "25,5", "Paxta, don, elektr"],
        ["Farg‘ona", "9,3", "18,3", "Avtomobil, ipak, meva"],
        ["Zarafshon", "6,5", "168,1", "Oltin, gaz, qorako‘l"],
        ["Janubiy", "5,7", "48,7", "Gaz, don, paxta"],
        ["Quyi Amudaryo", "3,6", "172,7", "Sholi, paxta, soda"]])],
    cards=[
        card("Olti rayon — olti ish", "Jadvalga qarang. Har rayonning o‘z boyligi va ishi bor.", 108, "mamlakat miqyosida ixtisoslashgan", figs=["p107-iqtisodiy-rayonlar", "rayon-solishtirish"], rule=True),
        card("Eng zich", "Farg‘ona vodiysi: 1 kv. km da 508 kishi.", 128, "Rayon aholisining soni, zichligi", rule=True),
        card("Eng siyrak", "Quyi Amudaryo va Zarafshon: cho‘l ko‘p.", 171, "asosiy ijtimoiy ko‘rsatkichlar", fig="rayon-solishtirish", rule=True),
        card("Rayonni o‘rganish tartibi", "O‘rni, boyligi, aholisi, xo‘jaligi, yo‘llari, shaharlari.", 170, "Iqtisodiy rayonni geografik", rule=True),
    ],
    examples=[
        ex("Stansiyalar ulushi", "IES 51, GES 8 mlrd kW·soat berdi. GES ulushi?", ["Jami: 51 + 8 = 59.", "8 : 59 ≈ 0,136."], "Taxminan 13,6 foiz", 170, "issiqlik elektrostansiyalari hisobidan"),
        ex("Tarmoq asosiymi?", "Samarqandda aholining 11,1 foizi, donning 17 foizi.", ["K = 17 : 11,1 ≈ 1,53.", "Birdan katta."], "Ha, don — ixtisos tarmog‘i", 169, "Samarqand viloyatida respublika"),
        ex("Andijon va Navoiy", "Zichligi 717 va 8,6. Necha marta farq?", ["717 : 8,6 ≈ 83."], "83 marta", 169, "Andijon va N avoiy"),
    ],
    qs=[
        num("Quyi Amudaryoda 3 647 ming kishi, 172,7 ming kv. km. Zichlik? (butun songacha)", "21", ["3 647 : 172,7.", "≈ 21."], 171, "asosiy ijtimoiy ko‘rsatkichlar", unit="kishi/kv. km"),
        ch("Oltin va gaz qaysi rayonning boyligi?", ["Zarafshon", "Mirzacho‘l", "Farg‘ona"], ["Muruntov va Gazli.", "Zarafshon."], 138, "Muruntov oltin koni"),
        ch("Avtomobil zavodi Asaka qaysi rayonda?", ["Farg‘ona", "Toshkent", "Janubiy"], ["Asaka — Andijonda.", "Farg‘ona rayoni."], 132, "Asaka mamlakatning avtomobilsozlik"),
        ch("Nukusdan Toshkentga borishda qaysi viloyat yo‘l ustida?", ["Navoiy", "Namangan", "Surxondaryo"], ["Temiryo‘l Uchquduq orqali.", "Navoiy viloyati."], 162, "345 kilometrlik Navoiy"),
        ch("Eng ko‘p sanoat tarmog‘i qaysi rayonda?", ["Toshkent", "Quyi Amudaryo", "Mirzacho‘l"], ["Deyarli hamma tarmoq bor.", "Toshkent."], 111, "bekistondagi sanoat tarmog"),
        ch("Quyidagi qaysi juftlik to‘g‘ri?", ["Olmaliq — mis", "Angren — oltin", "Marg‘ilon — gaz", "Shirin — ipak"], ["Angren — ko‘mir, Marg‘ilon — ipak, Shirin — elektr.", "Olmaliq — mis."], 113, "tog‘-metallurgiya kombinati"),
    ])
sys.exit(finish())
