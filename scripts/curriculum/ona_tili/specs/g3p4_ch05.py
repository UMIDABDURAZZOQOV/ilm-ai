"""3-sinf, 4-qism: fe’l ma’nolari, imlosi va ijodiy ishlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g3-p4", 5, "Fe’l ma’nolari, talaffuzi va ijodiy yozuv",
      "grade3/g3p4-ch05-fel-imlosi-va-ssenariy.json", first=15)

JADVAL = "Jadvaldagi so‘zlarning so‘roqlarga mosini raqamlari bo‘yicha ajratib yozing"
TAHLIL = "Berilgan matndagi fe‘llarni ajrating va namuna asosida tahlil qiling"
MOS = "Nuqtalar o‘rniga mos fe‘llarni topib, matnni ko‘chiring"
SAVOL = "Tezkor savol-javob o‘tkazing"
IMLO = "doimo -may deb yoziladi"
DIALOG = "Voqea tafsilotini dialog usulida bering"
HIKOYA = "Chizmadan foydalanib, sabzavotlar haqida hikoya tuzing"


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        if isinstance(answer, str):
            assessments.append(txt(prompt, answer, [feedback], page, quote))
        else:
            assessments.append(ch(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Fe’l ma’nolari: so‘roq guruhi va matndagi vazifa",
    ("So‘roq bilan ajrating", "Nima qildi? so‘rog‘i bo‘lib o‘tgan ishni bildirgan fe’lni topishga yordam beradi.", 42, JADVAL),
    ("Harakat va natija", "Matnda kim nima qilgani va ish nimaga ta’sir qilganini aniqlang.", 43, "saqlanishini kuzatib turadilar"),
    ("Jadvaldagi so‘zlar", "«Ochildi», «shirin», «beshta» so‘zlarini so‘roqqa moslab yozing.",
     ["Nima qildi? Ochildi.", "Qanday? Shirin. Nechta? Beshta."], "ochildi — fe’l; shirin — sifat; beshta — son",
     42, "ochildi 6. shirin 7. to‘rt 8. turdi"),
    [
        ("«Kuldi» qaysi so‘roqqa javob beradi?", ["nima qildi?", "qanday?", "nechta?"], "Kuldi bajarilgan harakatni bildiradi.", 42, "Nima qildi? - 3"),
        ("Qaysi so‘z fe’l turkumiga kiradi?", ["ochildi", "bodom", "shirin"], "Ochildi nima qildi? so‘rog‘iga javob.", 42, "bodom 5. ochildi 6. shirin"),
        ("«Ishchi» va «turdi»dan qaysi biri nima qildi? so‘rog‘iga javob?", "turdi", "Turdi harakatni bildiradi.", 42, "turdi 9. ishchi"),
        ("«Mutaxassislar choyning sifatini kuzatadilar» gapida harakat qaysi?", ["kuzatadilar", "mutaxassislar", "sifatini"], "Nima qiladilar? Kuzatadilar.", 43, "saqlanishini kuzatib turadilar"),
        ("«Uskunalar ishni bajaradi» gapida uskunalar nima qiladi?", ["bajaradi", "ishini", "uskunalar"], "Bajaradi uskunalarning ishini ifodalaydi.", 43, "uskunalar bajaradi"),
    ],
)

practice(
    "Fe’l ma’nolari: odat va voqeani matnda ifodalash",
    ("Harakatga savol bering", "Matndan fe’lni toping va uning kimga yoki nimaga tegishli ekanini ayting. Harakat odatda takrorlansa, nima qiladi? so‘rog‘i mos kelishi mumkin.", 44, TAHLIL),
    ("Gapni to‘ldiring", "Gapda kim yoki nima borligini, nimaga nisbatan ish bajarilganini o‘qing. Shunga mos fe’l tanlang.", 46, MOS),
    ("Ketma-ket ikki harakat", "«Bola qo‘llarini yuvadi, keyin onasiga yordamlashadi» gapida fe’llarni toping.",
     ["Bola nima qiladi? Yuvadi.", "Keyin nima qiladi? Yordamlashadi."],
     "yuvadi, yordamlashadi", 44, "qo‘llarini sovun bilan yuvadi"),
    [
        ("«Bola suv bilan qo‘llarini yuvadi» gapidagi fe’lni yozing.", "yuvadi", "Yuvadi — nima qiladi? so‘rog‘iga javob.", 44, "qo‘llarini sovun bilan yuvadi"),
        ("«Bola onasiga yordamlashadi» gapida harakatni kim qiladi?", ["bola", "ona", "ikkalasi ham gapning egasi"], "Bola — ishni bajaruvchi ega.", 44, "taomlarni keltirishda onasiga yordamlashadi"),
        ("«Bolg‘a mixni …» gapiga qaysi fe’l mos?", ["qoqdi", "pishdi", "yig‘ladi"], "Bolg‘a bilan mix qoqiladi.", 45, "qoqib qo‘ymoqda"),
        ("«Bola mevalarni savatga …» gapini to‘ldiring.", ["soldi", "o‘sdi", "pishdi"], "Soldi fe’li bola mevalarni savatga joylaganini bildiradi.", 46, MOS),
        ("Qaysi so‘z davom etayotgan harakatni bildiradi?", ["qoqmoqda", "qoqdi", "qoqadi"], "Qoqmoqda hozir bajarilayotgan harakatga mos.", 45, "qoqib qo‘ymoqda"),
    ],
)

practice(
    "Tezkor takrorlash: o‘qilgan matndan fe’l va boshqa turkumlarni topish",
    ("Turkumni ma’no orqali tekshiring", "Fe’l harakatni, ot nomni, sifat belgini bildiradi. So‘zning gapdagi ma’nosiga mos so‘roq bering.", 47, SAVOL),
    ("O‘qilgan ishni qayta ayting", "Matndagi ishni kim bajarganini va nima qilganini ayting. Bir gapda ot bilan fe’lni birga belgilang.", 48, "asarlarida bayon qilishgan"),
    ("Xabarni tahlil qilish", "«Yozuvchilar yangi g‘oyalarni asarlarida bayon qilishgan» gapida ish va bajaruvchini toping.",
     ["Kimlar? Yozuvchilar.", "Nima qilishgan? Bayon qilishgan."],
     "yozuvchilar — ot; bayon qilishgan — fe’l", 48, "ancha oldin asarlarida bayon qilishgan"),
    [
        ("Qaysi javobda ega ot, kesim fe’l?", ["Yozuvchi o‘qidi.", "Kosmik asar.", "Ikki yozuvchi."], "Yozuvchi kim? o‘qidi nima qildi? so‘rog‘iga javob.", 47, SAVOL),
        ("«Kosmik sarguzashtlar» birikmasidagi sifat qaysi?", ["kosmik", "sarguzashtlar", "ikkalasi"], "Kosmik sarguzashtning belgisini bildiradi.", 48, "kosmik sarguzashtlar haqida filmlar"),
        ("«Filmlar» qaysi turkumga kiradi?", ["ot", "fe’l", "sifat"], "Filmlar — nimalar? so‘rog‘iga javob.", 48, "filmlar tomosha qilishni yaxshi ko‘ramiz"),
        ("«Muallif qiziqarli hikoya …» gapiga qaysi fe’l mos?", ["yozdi", "o‘sdi", "eritdi"], "Yozdi muallif hikoyani yaratganini bildiradi.", 47, "Nuqtalar o‘rniga mos fe‘llarni tanlab"),
        ("«O‘quvchi kitobni o‘qidi» gapidagi fe’lni yozing.", "o‘qidi", "O‘qidi bajarilgan harakatni bildiradi.", 48, "kitoblarini o‘qishni"),
    ],
)

practice(
    "Fe’llarning talaffuzi va imlosi: -may shaklini yozish",
    ("Yozuvdagi -may", "So‘zlashuvda bormayman boshqacha eshitilishi mumkin. Yozuvda bo‘lishsizlik shaklida -may saqlanadi.", 49, "bormiyman - bormayman"),
    ("Yaqin fe’llar orasidagi farq", "Yiqilmoq va yumalamoq yaqin vaziyatlarda ishlatilishi mumkin. Yiqilish pastga tushish, yumalash esa aylanib harakatlanishni bildiradi.", 51, "Yiqilmoq, qulamoq, ag‘anamoq, yumalamoq"),
    ("Talaffuzdan yozuvga", "«Men bugun xat yozmiyman» gapidagi fe’lni imloga moslang.",
     ["Fe’lning asosi — yoz.", "Inkor shakli -may bilan yoziladi."],
     "Men bugun xat yozmayman.", 49, "yozmiyman - yozmayman kabi"),
    [
        ("Qaysi shakl imloga mos?", ["bormayman", "bormiyman", "bormeyman"], "Bu bo‘lishsizlik shakli -may bilan yoziladi.", 49, "bormiyman - bormayman"),
        ("«Yozmiyman» so‘zini to‘g‘ri yozing.", "yozmayman", "Yozmayman so‘zida -may yoziladi.", 49, "yozmiyman - yozmayman kabi"),
        ("«O‘qimayman» so‘zining bo‘lishsiz qismi qaysi?", ["-may", "-man", "-qim"], "-may bu yerda harakat bajarilmasligini ifodalaydi.", 49, IMLO),
        ("«To‘p qiyalikdan aylanib tushdi» gapiga qaysi fe’l aniqroq mos?", ["yumaladi", "quladi", "sakradi"], "Yumaladi aylanib harakatlanganini bildiradi.", 51, "Yiqilmoq, qulamoq, ag‘anamoq, yumalamoq"),
        ("«Bola toyib yerga tushdi» gapiga qaysi fe’l mos?", ["yiqildi", "quvondi", "yozdi"], "Toyib yiqildi — vaziyatga mos harakat.", 51, "Yiqilmoq, qulamoq, ag‘anamoq, yumalamoq"),
    ],
)

practice(
    "Ijodkorlik soati: ssenariy va dialog",
    ("Ssenariy rejasi", "Avval vaziyat va qahramonlarni tanishtiring. Keyin muammoni, uning yechimini va yakunini yozing.", 52, "Qahramonlarni tanishtirish. 3. Muammo. 4. Yechim"),
    ("Dialog bilan rivojlantiring", "Sherigingiz bilan ikki qahramon o‘ylab toping. Har birining gapini alohida yozing. Suhbat muammoni yechimga olib borsin.", 52, DIALOG),
    ("Qisqa sahna", "Ikki sinfdosh sirkka kelib, chiptalarini topolmay qoldi. Dialog yozing.",
     ["Birinchi qahramon muammoni aytsin.", "Ikkinchisi aniq yechim taklif qilsin."],
     "Aziza: Chiptalar qayerda? Otabek: Ularni sumkamizning old cho‘ntagidan qidiraylik. Aziza: Topdim, yur!",
     52, "Sirkka sayohat"),
    [
        ("Ssenariyda muammodan keyin nima keladi?", ["yechim", "sarlavhadagi harflar soni", "yangi mavzu"], "Rejada muammodan so‘ng yechim beriladi.", 52, "Qahramonlarni tanishtirish. 3. Muammo. 4. Yechim"),
        ("Qaysi bo‘lak dialogga misol?", ["— Chipta qayerda? — Sumkada.", "Ular sirkka bordilar.", "Sirk chiptasi."], "Ikki qahramonning navbatma-navbat gapi dialogdir.", 52, DIALOG),
        ("«Chiptani yo‘qotdik!» degan gap ssenariyda nimani bildiradi?", ["muammoni", "sahnani bezashni", "yakuniy xulosani"], "Bu qahramonlar yechishi kerak bo‘lgan vaziyat.", 52, "Qahramonlarni tanishtirish. 3. Muammo. 4. Yechim"),
        ("Qaysi gap shifokorning ishini bildiradi?", ["Shifokor bemorni tekshiradi.", "Shifokorning xonasi katta.", "Ikkita shifokor."], "Tekshiradi fe’li shifokor nima qilishini aytadi.", 53, "ularning bajaradigan harakat va yumushlarini yozing"),
        ("«Men bog‘bon bo‘lmoqchiman» gapiga qaysi davom sabab bildiradi?", ["Chunki daraxtlarni parvarishlashni yaxshi ko‘raman.", "Daftarim sariq.", "Xonada ikkita stul bor."], "Chunki bilan boshlangan gap kasb tanlash sababini tushuntiradi.", 53, "Nima uchun aynan shu kasbni tanladingiz"),
    ],
)

practice(
    "Ijodiy yozuv: sabzavot haqida voqeani tartib bilan bayon qilish",
    ("Voqealar tartibi", "Yaxshi bilgan sabzavotni tanlang. Uni qanday ekish, parvarishlash yoki terib olishganini ketma-ket gaplar bilan ayting.", 54, HIKOYA),
    ("Ishlarni fe’l bilan ifodalang", "Qisqa hikoyada har bosqichga mos fe’l qo‘llang. Yozib bo‘lgach, gaplar bir mavzuga bog‘langanini tekshiring.", 54, "Tuzgan hikoyangiz to‘liq, qiziqarli bo‘lishiga harakat qiling"),
    ("Ikki gapli voqea", "Pomidorni parvarishlash haqida ikki voqea yozing.",
     ["Birinchi ish — tuproqni tayyorlash va ko‘chat ekish.", "Keyingi ish — uni sug‘orish."],
     "Otam pomidor ko‘chatini ekdilar. Men ko‘chatlarni sug‘ordim.", 54, HIKOYA),
    [
        ("Qaysi fe’l ko‘chatni yerga joylashtirishni bildiradi?", ["ekdi", "uzdi", "yuvdi"], "Ekdi ko‘chatni yerga o‘tqazganini bildiradi.", 54, HIKOYA),
        ("«Men ko‘chatni sug‘ordim» gapidagi fe’lni yozing.", "sug‘ordim", "Nima qildim? Sug‘ordim.", 54, "qanday o‘sib-yetilganini ko‘rganingizni"),
        ("Qaysi voqealar tartibi tabiiy?", ["ko‘chat ekildi, sug‘orildi, hosil terildi", "hosil terildi, hosil ekildi, urug‘ terildi", "hosil terildi, ko‘chat endi ekildi, hosil pishdi"], "Ekilgan va parvarish qilingan o‘simlikdan keyin hosil olinadi.", 54, HIKOYA),
        ("Pomidor yetishtirish haqidagi matnga qaysi sarlavha mos?", ["Pomidorimizning o‘sishi", "Kitob do‘koniga sayohat", "Qishki sport"], "Sarlavha asosiy mavzuga mos.", 54, HIKOYA),
        ("«Qovoq pishdi» gapini qaysi jumla mazmunan davom ettiradi?", ["Biz uni uzib, uyga olib keldik.", "Kutubxona yopildi.", "Sinfxona katta."], "Uni so‘zi oldingi gapdagi qovoqqa ishora qiladi.", 54, "Tuzgan hikoyangiz to‘liq, qiziqarli bo‘lishiga harakat qiling"),
    ],
)

sys.exit(finish())
