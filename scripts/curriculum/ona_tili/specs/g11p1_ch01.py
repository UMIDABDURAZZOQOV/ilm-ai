"""Ona tili 11-sinf, 1-qism: O‘zbek tili va nutq madaniyati (PDF 6–18)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p1", 1, "O‘zbek tili va nutq madaniyati", "grade11/g11p1-ch01-nutq-madaniyati.json", first=1)

# 1 ─ O‘zbek tili va uning taraqqiyoti
lesson(
    "O‘zbek tili va uning taraqqiyoti",
    cards=[
        rule("O‘zbek tili",
             "O‘zbek tili **turkiy tillar** oilasiga mansub, eng qadimiy va boy tillardan. U O‘zbekistonning "
             "**davlat tili**.",
             6, "O‘zbek tili turkiy tillar oilasiga mansub bo‘lib, u yer yuzidagi eng qadimiy va boy tillardan hisoblanadi"),
        rule("Taraqqiyot ko‘zgusi — lug‘at",
             "Tildagi o‘zgarishlarning birlamchi **ko‘zgusi — lug‘at boyligi**: jamiyatdagi har qanday o‘zgarish "
             "avvalo so‘zlarda aks etadi.",
             6, "Tildagi o‘sish-o‘zgarishlarning xolis va birlamchi ko‘zgusi uning lug‘at boyligidir"),
        rule("Lug‘at qanday boyiydi",
             "1) **yangi so‘z yasaladi**: *dasturchi, kafolatnoma, notijorat*; 2) **eskirgan so‘z qaytadi**: *ma’naviyat, "
             "matbaa, tashxis, tijorat*; 3) **yangi ma’no** oladi: *vazir, viloyat, hokim*; 4) eski tushuncha so‘zi "
             "**nofaol** bo‘ladi: *kolxoz, sovxoz*; 5) salbiy bo‘yoq **ijobiyga** o‘tadi: *biznes, fermer, janob*; "
             "6) chet so‘z **bevosita** o‘zlashtiriladi: *bankomat, reyting*.",
             7, "eskirgan deb qaralgan so‘zlar qaytadan tilga olib kirilmoqda"),
        card("Lug‘at: yangi tiklangan so‘zlar",
             "**Ibtido** — boshlanish, **intiho** — tugash; **istifoda** — foydalanish; **munaqqid** — tanqidchi; "
             "**tijorat** — savdo; **unsur** — tarkibiy qism.",
             11, "Biror narsa, ish-harakat, voqea-hodisa va shu kabilarning boshlanish davri"),
    ],
    examples=[
        ex("Hodisani aniqlash",
           "«Hokim» so‘zi bugun qanday o‘zgarishga uchragan?",
           ["Eski so‘z saqlangan.", "Unga yangi (ma’muriy lavozim) ma’no yuklangan."],
           "yangi ma’no yuklangan", 7, "(masalan, vazir, viloyat, tuman, hokim, zobit kabi)"),
        ex("Bo‘yoq o‘zgarishi",
           "«Biznesmen» so‘zining bo‘yog‘i qanday o‘zgardi?",
           ["Ilgari salbiy ma’noda qo‘llangan.", "Bugun ijobiy bo‘yoq kasb etgan."],
           "salbiydan ijobiyga", 7, "Ilgari salbiylik bo‘yog‘iga ega bo‘lgan so‘zlar davr taqozosiga ko‘ra ijobiy bo‘yoq kasb etmoqda"),
    ],
    qs=[
        ch("O‘zbek tili qaysi til oilasiga mansub?",
           ["turkiy", "hind-yevropa", "som", "xitoy-tibet"],
           ["Turkiy tillar oilasi."],
           6, "O‘zbek tili turkiy tillar oilasiga mansub"),
        ch("Til taraqqiyotining birlamchi ko‘zgusi nima?",
           ["lug‘at boyligi", "imlo qoidalari", "alifbo", "tinish belgilari"],
           ["Lug‘at boyligi."],
           6, "Tildagi o‘sish-o‘zgarishlarning xolis va birlamchi ko‘zgusi uning lug‘at boyligidir"),
        ch("«Dasturchi, kafolatnoma» so‘zlari qanday paydo bo‘lgan?",
           ["o‘zbek tilining ichki imkoniyati bilan yasalgan", "ruschadan olingan", "inglizchadan olingan",
            "shevadan kirgan"],
           ["Yangi yasalgan."],
           7, "yangi so‘zlar yasalmoqda (masalan, dasturchi, ahdnoma, kafolatnoma"),
        ch("«Matbaa, tashxis, tijorat» so‘zlari bilan nima yuz bergan?",
           ["eskirgan so‘z sifatida qaytadan faollashgan", "yangi yasalgan", "chetdan kirgan", "nofaol bo‘lgan"],
           ["Qaytadan tilga kirgan."],
           7, "millatparvar, qadriyat, jarroh, matbaa, muallif, munaqqid, tashxis, tijorat"),
        ch("«Kolxoz, sovxoz» so‘zlari bugun qayerda?",
           ["nofaol zaxirada", "eng faol so‘zlar qatorida", "ilmiy atamalarda", "yangi so‘zlar qatorida"],
           ["Nofaol zaxirada."],
           7, "nofaol zaxiradan joy olmoqda (masalan, kolxoz, sovxoz, ateist kabi)"),
        ch("«Biznes, fermer, janob» so‘zlarida qanday o‘zgarish bo‘lgan?",
           ["salbiy bo‘yoq ijobiyga o‘zgargan", "ma’nosi yo‘qolgan", "nofaol bo‘lgan", "yangi yasalgan"],
           ["Ijobiy bo‘yoq."],
           7, "(masalan, biznes, biznesmen, millioner"),
        ch("Chet so‘zlar bugun qanday o‘zlashtirilmoqda?",
           ["to‘g‘ridan to‘g‘ri, me’yorga amal qilib", "faqat rus tili orqali", "o‘zlashtirilmaydi",
            "faqat tarjima qilib"],
           ["Bevosita."],
           7, "to‘g‘ridan to‘g‘ri va me‘yorga amal qilgan holda so‘zlar o‘zlashtirilmoqda"),
        ch("«Ibtido» so‘zi nimani bildiradi?",
           ["boshlanish davri", "tugash davri", "foydalanish", "tanqidchi"],
           ["Boshlanish."],
           11, "Biror narsa, ish-harakat, voqea-hodisa va shu kabilarning boshlanish davri"),
        ch("«Tijorat» so‘zining ma’nosi?",
           ["savdo-sotiq", "tibbiy xulosa", "tarkibiy qism", "foydalanish"],
           ["Savdo."],
           11, "Savdo-sotiq, savdo (savdogarlik) ishlari"),
        ch("Olimlar hisobicha, bilimlar hajmi qancha vaqtda ikki barobar ortmoqda?",
           ["har o‘n yilda", "har yili", "har yuz yilda", "har ming yilda"],
           ["Har o‘n yilda."],
           10, "insoniyat tasarrufidagi bilimlar hajmi har o‘n yilda ikki barobarga ortib bormoqda"),
    ],
)

# 2 ─ Nutq madaniyati va kommunikativ sifatlar
lesson(
    "Nutq madaniyati va nutqning kommunikativ sifatlari",
    cards=[
        rule("Nutq madaniyati",
             "Fikrni **mustaqil, ravon, go‘zal** va **nutq vaziyatiga muvofiq** ifodalash. Bu tushuncha **nutq odobini** "
             "ham o‘z ichiga oladi.",
             13, "Nutq madaniyati fikrni mustaqil, ravon, go‘zal va nutq vaziyatiga muvofiq tarzda ifodalashni nazarda tutadi"),
        rule("Terminning ikki ma’nosi",
             "1) tildan maqsad va vaziyatga mos foydalanish **ko‘nikma va bilimlari**; 2) shu qoidalarni o‘rganadigan "
             "**tilshunoslik bo‘limi**.",
             13, "Tilshunoslikda «nutq madaniyati» termini, asosan, ikki xil"),
        rule("Kommunikativ sifatlar",
             "Madaniy nutq sifatlari: **to‘g‘rilik, aniqlik, mantiqiylik, ifodalilik, boylik, soflik, jo‘yalilik**. "
             "**1-bosqich** — to‘g‘rilik; **2-, oliy bosqich** — qolgan sifatlarni ham mujassamlashtirish.",
             16, "to‘g‘rilik, aniqlik, mantiqiylik, ifodalilik, boylik, soflik, jo‘yalilik"),
        card("Nutq odobi an’anasi",
             "Mahmud Koshg‘ariy: «**Odobning boshi tildir**». Yusuf Xos Hojib — «til ardami» (nutq odobi). Navoiy: "
             "*Bir deganni ikki demak xush emas*. Ota-onani **otajon, onajon**, *volidamiz* deb atash — odob; "
             "«boboy», «kampir» — beodoblik.",
             12, "«Odobning boshi tildir» degan maqol qayd qilingan"),
        card("To‘g‘ri shakl: hayratomuz emas",
             "**Hayratomiz** («hayrat aralash») to‘g‘ri; *hayratomuz* «hayrat o‘rgatar» bo‘lib qoladi. Shunga o‘xshash: "
             "**omixta** yog‘. *Xonim, begim*dagi **-im** — egalik emas, «uma» (ona) so‘zidan.",
             18, "hayratomuz emas, hayratomiz degan to‘g‘ridir"),
    ],
    examples=[
        ex("Bosqichni aniqlash",
           "Nutq xatosiz, lekin quruq va zerikarli. U nutq madaniyatining qaysi bosqichida?",
           ["To‘g‘rilik bor — 1-bosqich.", "Ifodalilik, boylik yo‘q — 2-bosqichga yetmagan."],
           "birinchi bosqich", 16, "nutqda to‘g‘rilik sifatining mavjudligi nutq madaniyatining birinchi bosqichi hisoblanadi"),
        ex("Iborani izohlash",
           "«Ipidan ignasigacha so‘rab oldi» — ma’nosi?",
           ["Ibora butunlikni bildiradi.", "Ma’nodoshi: miridan sirigacha."],
           "butun tafsiloti bilan, batafsil", 18, "Butun tafsiloti bilan, mayda-chuydasigacha batafsil"),
    ],
    qs=[
        ch("Nutq madaniyati nimani nazarda tutadi?",
           ["fikrni mustaqil, ravon, go‘zal va vaziyatga mos ifodalash", "faqat imloni bilish",
            "ko‘p gapirish", "chet so‘zlarni ko‘p ishlatish"],
           ["Mustaqil, ravon, go‘zal, vaziyatga mos."],
           13, "Nutq madaniyati fikrni mustaqil, ravon, go‘zal va nutq vaziyatiga muvofiq tarzda ifodalashni"),
        ch("Nutq madaniyati tushunchasi nimani ham o‘z ichiga oladi?",
           ["nutq odobini", "faqat imloni", "faqat talaffuzni", "hech narsani"],
           ["Nutq odobini."],
           13, "Bugungi nutq madaniyati tushunchasi nutq odobini ham o‘z ichiga oladi"),
        ch("Qaysi qator nutqning kommunikativ sifatlari?",
           ["to‘g‘rilik, aniqlik, mantiqiylik, soflik", "uzunlik, balandlik, tezlik", "ko‘plik, birlik",
            "yozma, og‘zaki"],
           ["Kommunikativ sifatlar."],
           16, "to‘g‘rilik, aniqlik, mantiqiylik, ifodalilik, boylik, soflik, jo‘yalilik"),
        ch("Nutq madaniyatining birinchi bosqichi nima?",
           ["nutqda to‘g‘rilik sifatining mavjudligi", "barcha sifatlarning mavjudligi", "chiroyli ovoz",
            "ko‘p so‘z bilish"],
           ["To‘g‘rilik."],
           16, "nutqda to‘g‘rilik sifatining mavjudligi nutq madaniyatining birinchi bosqichi hisoblanadi"),
        ch("Oliy bosqich nimani talab qiladi?",
           ["boshqa sifatlarni ham mujassamlashtirishni", "faqat to‘g‘rilikni", "faqat ovozni", "faqat tezlikni"],
           ["Barcha sifatlar."],
           16, "nutqda qolgan boshqa sifatlarni ham mujassamlashtirish esa nutq madaniyatining ikkinchi"),
        ch("Har qanday nutqning asosiy maqsadi nima?",
           ["axborot va hissiy holatni yetkazib, ta’sir qilish", "vaqt o‘tkazish", "o‘zini ko‘rsatish", "so‘z yodlash"],
           ["Axborot yetkazish va ta’sir."],
           16, "Har qanday nutqning asosiy maqsadi muayyan axborot va hissiy holatni tinglovchi (o‘quvchi)ga yetkazish"),
        ch("«Odobning boshi tildir» maqoli qaysi asarda qayd qilingan?",
           ["«Devonu lug‘otit turk»", "«Qutadg‘u bilig»", "«Xamsa»", "«Boburnoma»"],
           ["Mahmud Koshg‘ariy asari."],
           12, "«Odobning boshi tildir» degan maqol qayd qilingan"),
        ch("Yusuf Xos Hojib «til ardami» deganda nimani nazarda tutgan?",
           ["nutq odobi", "til tarixi", "alifbo", "she’r vazni"],
           ["Nutq odobi."],
           12, "«til ardami» (nutq odobi)"),
        ch("Qaysi shakl to‘g‘ri?",
           ["hayratomiz", "hayratomuz", "hayratamuz", "hayratomaz"],
           ["«hayrat aralash»."],
           18, "hayratomuz emas, hayratomiz degan to‘g‘ridir"),
        ch("«Istarasi issiq» iborasi nimani bildiradi?",
           ["xush ko‘rinishli, yoqimli", "issiqlab qolgan", "jahldor", "kasal"],
           ["Yoqimli."],
           18, "Xush ko‘rinishli, yoqimli, jozibador"),
    ],
)

sys.exit(finish())
