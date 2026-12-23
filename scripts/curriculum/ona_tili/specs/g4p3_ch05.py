"""4-sinf, 3-qism. Sifat yasash, imlo va matn tahlili."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p3", 5, "Sifat yasash, imlo va matn tahlili",
      "grade4/g4p3-ch05-sifat-yasash-imlo-tahlil.json", first=18)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Otdan sifat yasash. -li, -siz, -dor",
    ("Belgi qanday hosil bo‘ladi?", "Bilim otiga -li qo‘shsak, bilimli sifati yasaladi. -li va -dor biror narsaga egalikni, -siz uning yo‘qligini bildirishi mumkin. Masalan, gulli mato, guldor ko‘ylak, gulsiz novda.", 48, "bilim - bilimli o‘quvchi"),
    ("Sifatga mos ot tanlang", "Ma’nodosh sifatlar ham har bir otga birdek mos kelavermaydi. «Ulug‘ olim» va «katta bino» birikmalarida insonning xizmatini va binoning hajmini farqlang. Ikki yasama sifat bilan gap tuzing.", 47, "Ma‘nodosh sifatlarning har biri"),
    ("Odobdan belgiga", "«Odob» asosidan o‘quvchining yaxshi xislatini bildiruvchi sifat yasang.", ["Odobga -li qo‘shaman.","Qanday o‘quvchi? Odobli o‘quvchi."], "Odobli o‘quvchi mehmonlarga salom berdi.", 50, "sifat yasovchi qo‘shimchalardan foydalanib"),
    [
        ("«Bilimli» sifatining asosini yozing.", "bilim", "Bilim + li shaklida ot sifatga aylangan.", 48, "bilim - bilimli o‘quvchi"),
        ("Shakar qo‘shilmagan choyni qanday ataysiz?", ["shakarsiz choy","shakarli choy","shakardor choy"], "-siz shakarning yo‘qligini bildiradi.", 48, "bilim - bilimli o‘quvchi"),
        ("«Puldor»dagi sifat yasovchini chiziqchasiz yozing.", "dor", "Pul asosiga -dor qo‘shilgan.", 48, "bilim - bilimli o‘quvchi"),
        ("«Olis joy» birikmasiga ma’nodosh juftlikni toping.", ["uzoq joy","yaqin joy","tor joy"], "Olis va uzoq masofaning kattaligini bildiradi.", 49, "Olis joyni der uzoq"),
        ("«Odob»ga -li qo‘shib sifatni yozing.", "odobli", "Odobli so‘zi shaxsning xislatini bildiradi.", 50, "sifat yasovchi qo‘shimchalardan foydalanib"),
    ])

practice(
    "Bir asosdan qarama-qarshi belgilar yasaymiz",
    ("Bir asos, ikki belgi", "Bir asosga navbat bilan -li va -siz qo‘shing. «Tuzli» va «tuzsiz» sifatlarining asosi bitta. Qo‘shimchalar esa bir-biriga zid ma’no beradi.", 52, "gulli - gulsiz, odobli - odobsiz"),
    ("Matndan juftlik toping", "«Ilmsiz inson mevasiz daraxt kabidir» jumlasida inson va daraxt qanday tasvirlanganini toping. Ikkala sifatni asos va qo‘shimchaga ajrating. Keyin belgilarni teskarisiga o‘zgartiring.", 51, "Ilmsiz inson mevasiz daraxt"),
    ("Guldor ko‘ylak", "«Guldor ko‘ylak» birikmasidan gul bezagi yo‘qligini qanday ifodalaymiz?", ["Guldor so‘zining asosi gul.","-dor o‘rniga -siz qo‘shaman."], "Gulsiz ko‘ylak.", 51, "Guldor ko‘ylagimni kiyib"),
    [
        ("«Ilmsiz inson» birikmasidagi sifatning asosi nima?", "ilm", "Ilm otidan -siz bilan sifat yasalgan.", 51, "Ilmsiz inson mevasiz daraxt"),
        ("«Mevasiz daraxt»dagi sifatni zidiga almashtiring. Faqat sifatni yozing.", "mevali", "Meva + li meva borligini bildiradi.", 51, "Ilmsiz inson mevasiz daraxt"),
        ("«Guldor» qaysi qismlardan tuzilgan?", ["gul + dor","guld + or","gu + ldor"], "Gul otiga sifat yasovchi -dor qo‘shilgan.", 51, "Guldor ko‘ylagimni kiyib"),
        ("«Odobli»ga zid sifatni shu asosdan yasang.", "odobsiz", "Odob asosini saqlab, -li ni -siz ga almashtiramiz.", 52, "gulli - gulsiz, odobli - odobsiz"),
        ("Qaysi qatordagi sifatlar bitta asosdan yasalgan?", ["suvli, suvsiz","ishli, tuzli","gulli, odobsiz"], "Suv ikkala sifatga ham asos bo‘lgan.", 52, "gulli - gulsiz, odobli - odobsiz"),
    ])

practice(
    "Kuchaytirilgan sifatlar va -q bilan yasalgan so‘zlar",
    ("Uch xil yozuv", "Tip-tiniq va sap-sariq chiziqcha bilan yoziladi. Oppoq va ko‘kimtir qo‘shib yoziladi. Och pushti va to‘q qizil rang nomlarida so‘zlar ajratiladi.", 54, "to‘ppa-to‘g‘ri, sap-sariq"),
    ("Fe’ldan sifat", "Quvna, qayna va tarqa fe’llariga -q qo‘shilganda asos oxiridagi a o ga almashadi. Quvnoq bola, qaynoq suv, tarqoq bulut birikmalarini ishlatib kichik matn yozing.", 54, "sifat yasovchi qo‘shimchasi orqali fe‘ldan sifat"),
    ("Belgi kuchayganda", "«Tiniq suv» va «tip-tiniq suv» birikmalarini taqqoslang.", ["Ikkalasida ham suvning tiniqligi aytilgan.","Ikkinchi birikmada tiniqlik kuchliroq ifodalangan."], "Jilgada tip-tiniq suv oqadi.", 53, "Tiniq suv - tip-tiniq suv"),
    [
        ("Qaysi yozuv to‘g‘ri?", ["sap-sariq","sap sariq","sapsariq"], "Kuchaytiruvchi sap qismi chiziqcha bilan yoziladi.", 54, "to‘ppa-to‘g‘ri, sap-sariq"),
        ("Qaysi rang nomi qo‘shib yoziladi?", ["oppoq","op-poq","op poq"], "Oppoq bitta so‘z sifatida yoziladi.", 54, "oppoq, ko‘kimtir"),
        ("Rangni to‘g‘ri yozing.", ["och pushti","ochpushti","och-pushti"], "Och rang nomidan ajratib yoziladi.", 54, "oppoq, ko‘kimtir"),
        ("«Quvna» fe’lidan -q bilan sifat yasang.", "quvnoq", "Quvna asosidagi oxirgi a o ga almashadi.", 54, "sifat yasovchi qo‘shimchasi orqali fe‘ldan sifat"),
        ("«Yum-yumaloq» so‘zi qaysi belgini kuchaytirgan?", ["Shaklni","Rangni","Mazani"], "Yumaloq shaklni bildiradi.", 55, "Yum-yumaloq, oy emas"),
        ("«Halol ish, lazzatli yemish» juftliklaridagi -li bilan yasalgan sifatni yozing.", "lazzatli", "Lazzat + li so‘zi yemishga bog‘langan.", 56, "Halol ish - lazzatli yemish"),
    ])

practice(
    "Belgini qiyoslash, ozaytirish va kuchaytirish",
    ("Qiyoslash", "Ikki buyumdagi belgini qiyoslash uchun sifatga -roq qo‘shib yozamiz. «Bu tosh unisidan silliqroq» gapida ikki toshning sirti qiyoslangan.", 57, "ozroq va silliqroq"),
    ("Rang kuchi", "Oq so‘zidan oppoq yasalganda rang kuchayadi. Ko‘kimtir esa ko‘kka moyil rangni bildiradi. Biror buyumning rangini oddiy va kuchaytirilgan shaklda yozing.", 57, "Devorlari oppoq maktab binosi"),
    ("Ikki ariq", "«Bu ariq narigi ariqdan katta» gapida qiyosni -roq bilan ifodalang.", ["Belgi bildirgan katta so‘zini topaman.","Katta so‘ziga -roq ni qo‘shib yozaman."], "Bu ariq narigi ariqdan kattaroq.", 57, "kattaroq ariq"),
    [
        ("«Silliq» so‘ziga qiyos qo‘shimchasini qo‘shib yozing.", "silliqroq", "Silliq + roq. Asosdagi q saqlanadi.", 57, "ozroq va silliqroq"),
        ("Qaysi so‘zda belgi kuchaygan?", ["oppoq","oq","oqish"], "Oppoq juda oq ma’nosini bildiradi.", 57, "Devorlari oppoq maktab binosi"),
        ("«Balandroq daraxt» birikmasida qiyosni ifodalagan qo‘shimchani chiziqchasiz yozing.", "roq", "Baland so‘ziga -roq qo‘shilgan.", 57, "ozroq va silliqroq"),
        ("Qaysi sifat fe’lga -q qo‘shib yasalgan?", ["qaynoq","odobli","tuzsiz"], "Qayna fe’lidan qaynoq yasalgan.", 58, "Sifat yasovchi qo‘shimchalarga -q kiradi"),
        ("«Toshsiz tog‘ bo‘lmas, ko‘chatsiz bog‘ bo‘lmas» gapidagi sifatlarni tanlang.", ["toshsiz, ko‘chatsiz","tog‘, bog‘","toshsiz, tog‘"], "Ikki sifat ham -siz bilan yasalgan.", 59, "Toshsiz tog‘ bo‘lmas, ko‘chatsiz bog‘ bo‘lmas"),
    ])

practice(
    "Matndagi sifatni to‘rt qadamda tahlil qilamiz",
    ("Tahlil tartibi", "Sifatni toping, unga so‘roq bering, qaysi otni tasvirlaganini ayting. Yasama sifat bo‘lsa, asos va qo‘shimchasini ko‘rsating.", 61, "Qo‘shimchalarni tegishlicha belgilang"),
    ("Belgi otdan keyin ham keladi", "«Sumka juda ham og‘ir edi» gapida og‘ir so‘zi sumkaning belgisini bildiradi. Ot oldida kelishi uchun birikmani «og‘ir sumka» deb qayta tuzing.", 61, "Sumka juda ham og‘ir edi"),
    ("Bulbulni tasvirlaymiz", "«Quvnoq va kulgili bulbul sayradi» gapidagi kulgili so‘zini tahlil qiling.", ["Qanday bulbul? Kulgili bulbul. Kulgili sifatdir.","Asos kulgi, yasovchi qo‘shimcha -li."], "Kulgili sifati bulbul otiga bog‘langan. Kulgi + li.", 61, "juda quvnoq va kulgili bulbul"),
    [
        ("«Gulli ko‘ylak»dagi sifatning asosini yozing.", "gul", "Gul + li shaklida ikki l yonma-yon keladi.", 60, "Gulli, gulsiz ko‘ylak"),
        ("«Gulsiz ko‘ylak»dagi sifatni tanlang.", ["gulsiz","ko‘ylak","gul"], "Gulsiz so‘zi kiyimning belgisini bildiradi.", 60, "Gulli, gulsiz ko‘ylak"),
        ("«Quvnoq va kulgili bulbul»da nechta sifat bor?", ["Ikkita","Bitta","Uchta"], "Quvnoq va kulgili bir otga bog‘langan.", 61, "juda quvnoq va kulgili bulbul"),
        ("«Sumka juda ham og‘ir edi» gapidan sifatni yozing.", "og‘ir", "Juda ham birikmasi belgini kuchaytirgan.", 61, "Sumka juda ham og‘ir edi"),
        ("«Kulgili» so‘zidagi yasovchini chiziqchasiz yozing.", "li", "Kulgi otiga -li qo‘shilgan.", 61, "juda quvnoq va kulgili bulbul"),
    ])

practice(
    "Bo‘lajak shifokorman. Maslahatlar varaqasi",
    ("Tushunarli maslahat", "Maslahat berayotganda nima qilish kerakligini sodda va aniq yozing. «Toza sochiqdan foydalaning» gapida toza so‘zi sochiqning belgisini, foydalaning esa bajariladigan ishni ko‘rsatadi.", 62, "tengdoshlaringiz sog‘lig‘i uchun muhim"),
    ("Odat va yechim", "Varaqni ikki ustunga bo‘ling. Chapga o‘zgartirmoqchi bo‘lgan odatingizni, o‘ngga unga mos amaliy taklifni yozing. Sinfdoshingizga ikki maslahat tuzing. Sevimli kitobingizdan sifatli gap topib, sarlavhasini ham yozing.", 63, "zararli odatlaringizni bir tomonga"),
    ("Yashirin so‘z", "«(G) go‘zal, (B) bahor, (U) uzun, (L) latif» qatoridagi sifatlardan oldingi harflarni oling.", ["Go‘zal, uzun va latif belgi bildiradi. Bahor ot.","Sifatlar oldidagi G, U, L harflarini birlashtiraman."], "Gul. Hovlida go‘zal gul ochildi.", 62, "Sifatlardan oldin kelgan qavs ichidagi harflarni"),
    [
        ("«(O) oq, (B) bulut, (Y) yorqin» ichida faqat sifatlar oldidagi harflar qanday so‘z hosil qiladi?", "oy", "Oq va yorqin sifat. O va Y harflarini olamiz.", 62, "Sifatlardan oldin kelgan qavs ichidagi harflarni"),
        ("«Toza sochiqdan foydalaning» gapida qaysi so‘z sifat?", "toza", "Qanday sochiq? Toza sochiq.", 62, "tengdoshlaringiz sog‘lig‘i uchun muhim"),
        ("Qaysi gap maslahat shaklida yozilgan?", ["Shaxsiy tarog‘ingizdan foydalaning.","Taroq shu yerda.","Taroq kimniki?"], "Foydalaning so‘zi o‘quvchini aniq ishga undaydi.", 62, "tengdoshlaringiz sog‘lig‘i uchun muhim"),
        ("«Ish stolimni tartibsiz qoldiraman» odatiga mos taklif qaysi?", ["Ishdan so‘ng buyumlarni joyiga qo‘yaman.","Yangi kitob o‘qiyman.","Derazadan qarayman."], "Buyumlarni yig‘ish stolni tartibga keltiradi.", 63, "zararli odatlaringizni bir tomonga"),
        ("«Qiziqarli kitob o‘qidim» gapidan sifatni o‘zi bog‘langan ot bilan ajrating.", ["qiziqarli kitob","kitob o‘qidim","qiziqarli o‘qidim"], "Qiziqarli sifati kitob otiga bog‘langan.", 63, "sarlavhasi bilan ko‘chirib yozing"),
    ])

sys.exit(finish())
