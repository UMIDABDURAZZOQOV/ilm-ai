"""Ona tili 8-sinf, Kirish va 1-bo‘lim: O‘tilganlarni takrorlash (PDF 3–14).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 1, "Kirish. O‘tilganlarni takrorlash", "grade8/g8-ch01-takrorlash.json", first=1)

# 1 ─ So‘z ma’nosi, adabiy nutq va uslublar
lesson(
    "Adabiy nutq me’yorlari va nutq uslublari",
    cards=[
        rule("Tilni bilish nima?",
             "Tilni bilish — **so‘z boyligiga** ega bo‘lish, so‘zning **ma’no nozikliklarini** anglash va ulardan "
             "to‘g‘ri, o‘rinli, odob bilan foydalanish.",
             3, "Tilni bilish so‘z boyligiga ega bo‘lish"),
        rule("Adabiy nutq va sheva",
             "Til ikki ko‘rinishda namoyon bo‘ladi: **adabiy nutq** va **sheva nutqi**. Faqat adabiy nutq yozma "
             "shaklga ega. Adabiy nutq — xalq tilining ishlov berilgan, qat’iy qoidalashtirilgan ko‘rinishi. "
             "Oila davrasida shevada so‘zlash ayb emas.",
             4, "Faqat adabiy nutq yozma shaklga ega"),
        rule("Nutq uslublari",
             "Adabiy nutqning biror sohaga xoslangan ko‘rinishi — **uslub**: **so‘zlashuv** (oilada, ko‘chada, "
             "ko‘pincha dialog), **badiiy** (ta’sirchanlik kuchli), **publitsistik** (OAV), **ilmiy** (atamalar "
             "ko‘p, ko‘chma ma’no kam), **rasmiy-idoraviy** (qonun, farmon, hujjatlar).",
             5, "adabiy nutq uslubi deyiladi"),
        card("Rasmiy-idoraviy uslub",
             "Gaplar **ixcham va aniq** quriladi, ko‘pincha **egasiz**, kesimlari **majhul** nisbatda bo‘ladi: "
             "«Ma’lumotnoma ... berildi».",
             5, "ko‘pincha, egasiz, kesimlari majhul nisbatda bo‘ladi"),
        card("So‘zlar ma’nosi",
             "**Viqor** — mag‘rurona, ulug‘vor ko‘rinish, salobat. **Kibr** — o‘zini hammadan yuqori his etish, "
             "manmanlik. **Iffat** — vijdoni poklik, nomus. **Hayo** — ishda, so‘zda odobga rioya qilish.",
             3, "Viqor deb kibr va g‘ururdan"),
    ],
    examples=[
        ex("Uslubni aniqlaymiz",
           "«Kimyoviy suv molekulasi bir atom kislorod va ikki atom vodoroddan tashkil topadi.» Qaysi uslub?",
           ["Atamalar bor: molekula, atom.", "Ko‘chma ma’no yo‘q, axborot aniq."],
           "ilmiy uslub", 6, "Kimyoviy suv molekulasi bir atom kislorod"),
        ex("Sheva qachon joiz?",
           "Oila a’zolari uyda shevada suhbatlashmoqda. Bu xatomi?",
           ["Adabiy nutq me’yori faqat rasmiy holatlarda talab etiladi.", "Oila davrasida sheva ayb emas."],
           "Xato emas", 5, "oila davrasida, o‘zaro suhbatlarda sheva nutqida"),
    ],
    qs=[
        ch("Qaysi nutq ko‘rinishi yozma shaklga ega?",
           ["adabiy nutq", "sheva nutqi", "ikkalasi ham", "hech biri"],
           ["Faqat adabiy nutq yozma shaklga ega."],
           4, "Faqat adabiy nutq yozma shaklga ega"),
        ch("Adabiy nutq me’yorlariga qachon qat’iy rioya qilish talab etiladi?",
           ["rasmiy holatlarda", "oila davrasida", "do‘stlar suhbatida", "hech qachon"],
           ["Faqat rasmiy holatlarda."],
           5, "Faqat rasmiy holatlarda adabiy nutq"),
        ch("Ko‘pincha dialog shaklida bo‘ladigan uslub qaysi?",
           ["so‘zlashuv uslubi", "ilmiy uslub", "rasmiy-idoraviy uslub", "publitsistik uslub"],
           ["So‘zlashuv uslubi, ko‘pincha, dialog shaklida bo‘ladi."],
           5, "So‘zlashuv uslubi, ko‘pincha, dialog shaklida bo‘ladi"),
        ch("Ilmiy atamalar keng qo‘llanib, ko‘chma ma’noli ifodalar juda kam ishlatiladigan uslub qaysi?",
           ["ilmiy", "badiiy", "so‘zlashuv", "publitsistik"],
           ["Ilmiy uslub."],
           5, "ilmiy atamalardan keng foydalaniladi"),
        ch("Gazeta, radio-televideniye uslubi qanday ataladi?",
           ["publitsistik", "badiiy", "ilmiy", "rasmiy-idoraviy"],
           ["Ommaviy axborot vositalari uslubi — publitsistik."],
           5, "Publitsistik uslub – rasmiy axborot berishga"),
        ch("Prezident farmonlari, qonunlar qaysi uslubda yoziladi?",
           ["rasmiy-idoraviy", "badiiy", "so‘zlashuv", "publitsistik"],
           ["Rasmiy-idoraviy uslubda."],
           5, "davlat qonunlari, Prezident farmonlari"),
        ch("Badiiylik, ifodaviylik, ta’sirchanlik kuchli bo‘lgan uslub qaysi?",
           ["badiiy", "ilmiy", "rasmiy-idoraviy", "so‘zlashuv"],
           ["Badiiy uslub."],
           5, "Badiiy uslub – badiiy adabiyotga xos nutq turi"),
        ch("«O‘zini hammadan yuqori his etish, manmanlik» qaysi so‘zning ma’nosi?",
           ["kibr", "viqor", "iffat", "hayo"],
           ["Kibr — manmanlik, kekkayish."],
           3, "o‘zini hammadan yuqori his etish; manmanlik"),
        ch("«Vijdoni poklik, nomus» qaysi so‘zning ma’nosi?",
           ["iffat", "kibr", "g‘urur", "ziyo"],
           ["Iffat — vijdoni poklik, nomus."],
           3, "vijdoni poklik, nomus"),
        txt("Umumxalq tilining ma’lum hududga xos tarmog‘i, mahalliy til qanday ataladi? (bir so‘z)",
            "sheva", ["Sheva."],
            6, "umumxalq tilining ma‘lum hududga xos tarmog‘i"),
    ],
)

# 2 ─ Mustaqil va yordamchi so‘zlar
lesson(
    "Mustaqil va yordamchi so‘zlar",
    cards=[
        rule("Mustaqil so‘z",
             "Mustaqil so‘z **lug‘aviy ma’no** anglatadi, **so‘roqqa javob** bo‘lib, biror **gap bo‘lagi** "
             "vazifasida keladi: ot, sifat, son, fe’l, ravish, olmosh.",
             8, "Mustaqil so‘z lug‘aviy ma‘no anglatadi"),
        card("Turkumlar so‘rog‘i",
             "**Ot** — kim? nima? (kuz, chiroy). **Sifat** — qanday? (buyuk, shirin). **Son** — nechta? (mingta, "
             "uchala). **Fe’l** — nima qilmoq? (bormoq). **Ravish** — qachon? qanday? (ertalab, ohista). "
             "**Olmosh** — biz, har kim, hamma.",
             6, "Berilgan so‘zlarni qanday so‘roqqa javob bo‘lishiga ko‘ra"),
        rule("Yordamchi so‘zlar",
             "Yordamchi so‘zlar mustaqil ma’noga ega emas, so‘roqqa javob bo‘lmaydi. Ular uch turkum: **ko‘makchi** "
             "(qadar, sari, orqali, keyin), **bog‘lovchi** (agar, chunki, balki, basharti), **yuklama** (nahotki, "
             "axir, hatto, faqat).",
             8, "Nahotki, basharti, qadar, agar, axir"),
        card("Yuklama nima beradi?",
             "«Men **faqat** a’lo baholarga o‘qiyman» — «Men a’lo baholarga o‘qiyman». Yuklama olib tashlansa, "
             "ma’no **kuchsizlanib** qoladi.",
             10, "Yuklama olib o‘qilganda, ma‘no kuchsizlanib qoladi"),
    ],
    examples=[
        ex("Turkumni topamiz",
           "«Ertalab» so‘zi qaysi so‘roqqa javob beradi va qaysi turkum?",
           ["So‘roq: qachon?", "Payt bildiradi — ravish."],
           "qachon? — ravish", 6, "Kuz, biz, ertalab, o‘tirmoq"),
        ex("Yordamchi so‘zni ajratamiz",
           "«chunki» qaysi yordamchi so‘z turkumiga kiradi?",
           ["U gaplarni sabab munosabati bilan bog‘laydi.", "Bog‘lash vazifasi — bog‘lovchi."],
           "bog‘lovchi", 8, "hatto, sari, chunki, xuddi"),
    ],
    qs=[
        ch("Lug‘aviy ma’no anglatib, so‘roqqa javob bo‘ladigan so‘zlar qanday ataladi?",
           ["mustaqil so‘zlar", "yordamchi so‘zlar", "undovlar", "taqlid so‘zlar"],
           ["Mustaqil so‘zlar."],
           8, "Mustaqil so‘z lug‘aviy ma‘no anglatadi"),
        ch("«Chiroyli» so‘zi qaysi turkumga kiradi?",
           ["sifat", "ot", "fe’l", "ravish"],
           ["Qanday? so‘rog‘iga javob — sifat."],
           6, "uyqu, chiroyli, bugun, hamma"),
        ch("«Mingta» so‘zi qaysi turkumga kiradi?",
           ["son", "sifat", "ot", "olmosh"],
           ["Nechta? — son."],
           7, "uzun, mingta, har narsa"),
        ch("«Har kim» qaysi turkumga kiradi?",
           ["olmosh", "ot", "ravish", "son"],
           ["Har kim — olmosh."],
           6, "o‘ntacha, buyuk, bormoq, har kim"),
        ch("«sari» qaysi yordamchi so‘z turkumiga kiradi?",
           ["ko‘makchi", "bog‘lovchi", "yuklama", "undov"],
           ["Sari — ko‘makchi: uy sari."],
           8, "hatto, sari, chunki, xuddi"),
        ch("«nahotki» qaysi yordamchi so‘z turkumiga kiradi?",
           ["yuklama", "ko‘makchi", "bog‘lovchi", "modal so‘z"],
           ["Nahotki — so‘roq-taajjub yuklamasi."],
           8, "Nahotki, basharti, qadar, agar, axir"),
        ch("«Men faqat a’lo baholarga o‘qiyman» gapidan «faqat» olib tashlansa nima bo‘ladi?",
           ["ma’no kuchsizlanadi", "gap buziladi", "ma’no kuchayadi", "hech narsa o‘zgarmaydi"],
           ["Yuklama olib o‘qilganda ma’no kuchsizlanib qoladi."],
           10, "Yuklama olib o‘qilganda, ma‘no kuchsizlanib qoladi"),
        ch("Quyidagilardan qaysi biri yordamchi so‘z EMAS?",
           ["kitob", "agar", "orqali", "hatto"],
           ["Kitob — ot, mustaqil so‘z."],
           8, "agar, axir, go‘yo, boshqa, hatto"),
        ch("«Xaloyiq» so‘zining ma’nosi qaysi?",
           ["odamlar, jamoa", "qo‘shni", "iste’dod", "qishloq"],
           ["Xaloyiq — odamlar, jamoa."],
           9, "odamlar, jamoa"),
        txt("«Bir ariqdan suv ichmoq» iborasining ma’nosi: yonma-yon, ... bo‘lib yashamoq. (bir so‘z)",
            "qo‘shni", ["Yonma-yon, qo‘shni bo‘lib yashamoq."],
            9, "yonma-yon, qo‘shni bo‘lib yasha"),
    ],
)

# 3 ─ Undov, taqlid, modal; olmosh va ravish ma’no turlari
lesson(
    "Undov, taqlid, modal so‘zlar; olmosh va ravish turlari",
    cards=[
        rule("Undov, taqlid, modal",
             "**Undov** his-hayajonni bildiradi: eh, evoh, ofarin, hoy. **Taqlid** tovush yoki holatga taqlid "
             "qiladi, ko‘pincha **juft va takror**: g‘ir-g‘ir, taqir-tuqur, yalt-yult. **Modal** so‘zlovchining "
             "fikrga **munosabatini** bildiradi: ehtimol, shekilli, albatta, afsuski.",
             10, "Ehtimol, eh, g‘ir-g‘ir, ofarin, taqir-tuqur"),
        card("Olmoshning ma’no turlari",
             "**Kishilik**: men, sen, biz. **O‘zlik**: o‘zim, o‘zing. **Ko‘rsatish**: bu, o‘sha, ana. **So‘roq**: "
             "qaysi, qachon, nega. **Belgilash**: hamma, barcha, har kim. **Bo‘lishsizlik**: hech qaysi, hech "
             "qachon. **Gumon**: allakim, nimadir, qaysidir.",
             11, "O‘sha, hamma, qaysi, o‘zim, allakim"),
        card("Ravishning ma’no turlari",
             "**Holat**: zo‘rg‘a, tez, mardlarcha, do‘stona. **Payt**: kecha, ertalab, endi. **O‘rin**: uzoqda, olg‘a, "
             "yuqoridan. **Miqdor-daraja**: sal, juda, ozgina, ko‘p. Bu mashqdagi 20 so‘z to‘rt turga 5 tadan bo‘linadi.",
             12, "zo‘rg‘a, kecha, uzoqda, sal, mardlarcha"),
        card("Fil hikoyati",
             "Qorong‘i xonada filni paypaslagan har kishi uni **o‘zi ushlagan narsasidek** tasavvur qildi: xartumi — "
             "arqon, qulog‘i — yelpig‘ich, oyog‘i — ustun. Hikmat: qisman bilim butun haqiqat emas.",
             13, "har bir kishi filni o‘zi paypaslagan"),
    ],
    examples=[
        ex("So‘z turini aniqlaymiz",
           "«Taqir-tuqur» qaysi turkum?",
           ["Tovushga taqlid qiladi.", "Juft holda keladi."],
           "taqlid so‘z", 10, "ofarin, taqir-tuqur, shekilli"),
        ex("Olmosh turini topamiz",
           "«hech qachon» olmoshining ma’no turi qaysi?",
           ["«hech» bilan boshlanadi.", "Inkorni bildiradi."],
           "bo‘lishsizlik olmoshi", 11, "qaysidir, hech qachon, qanaqa"),
    ],
    qs=[
        ch("So‘zlovchining o‘z fikriga munosabati ko‘pincha qaysi so‘zlar bilan ifodalanadi?",
           ["modal so‘zlar", "taqlid so‘zlar", "ko‘makchilar", "sonlar"],
           ["Modal so‘zlar: albatta, ehtimol, shekilli."],
           11, "So‘zlovchining o‘z fikriga munosabati"),
        ch("Qaysi so‘z undov?",
           ["ofarin", "shekilli", "yalt-yult", "albatta"],
           ["Ofarin — maqtov, his-hayajon undovi."],
           10, "Ehtimol, eh, g‘ir-g‘ir, ofarin"),
        ch("Qaysi so‘z modal so‘z?",
           ["shubhasiz", "duv-duv", "hoy", "beh-beh"],
           ["Shubhasiz — ishonchni bildiruvchi modal so‘z."],
           10, "shubhasiz, hoy, duv-duv"),
        ch("Odatda juft va takror holda qo‘llanadigan so‘zlar qaysilar?",
           ["taqlid so‘zlar", "modal so‘zlar", "bog‘lovchilar", "olmoshlar"],
           ["Taqlid: g‘ir-g‘ir, qars-qurs."],
           11, "odatda, juft va takror holda qo‘llanadi"),
        ch("«allakim» olmoshining ma’no turi qaysi?",
           ["gumon", "kishilik", "so‘roq", "belgilash"],
           ["Alla- bilan — gumon olmoshi."],
           11, "qaysi, o‘zim, allakim"),
        ch("«barcha» olmoshining ma’no turi qaysi?",
           ["belgilash", "ko‘rsatish", "o‘zlik", "gumon"],
           ["Barcha, hamma — belgilash olmoshi."],
           11, "men, barcha, o‘zi"),
        ch("«o‘zing» olmoshining ma’no turi qaysi?",
           ["o‘zlik", "kishilik", "so‘roq", "bo‘lishsizlik"],
           ["O‘z- — o‘zlik olmoshi."],
           11, "nimadir, o‘zingiz, allaqancha"),
        ch("«kecha» ravishining ma’no turi qaysi?",
           ["payt", "o‘rin", "holat", "miqdor-daraja"],
           ["Qachon? — payt ravishi."],
           12, "zo‘rg‘a, kecha, uzoqda"),
        ch("«juda» ravishining ma’no turi qaysi?",
           ["miqdor-daraja", "payt", "o‘rin", "holat"],
           ["Juda, sal, ozgina — miqdor-daraja."],
           12, "avval, to‘g‘riga, juda, do‘stona"),
        ch("Fil hikoyatida filning qulog‘ini ushlagan kishi uni nimaga o‘xshatdi?",
           ["yelpig‘ichga", "arqonga", "ustunga", "qoyaga"],
           ["Qulog‘ini ushlagani yelpig‘ichga o‘xshatdi."],
           13, "qulog‘ini ushlagani yelpig‘ichga"),
    ],
)

sys.exit(finish())
