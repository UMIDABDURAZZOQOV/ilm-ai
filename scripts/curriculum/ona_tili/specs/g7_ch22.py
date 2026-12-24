"""7-sinf, 1-qism. Kasblar, to‘garak va munozara."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 22, "Kasblar, to‘garak va munozara",
      "grade7/g7-ch22-kasblar-munozara.json", first=45)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Kurash to‘garagi uchun ikki matn",
    ("Bog‘lanishni aniqlang", "“Akasi bilan keldi”da bilan hamrohlik ko‘makchisi. “Kurash va suzish”da va teng bo‘laklarni bog‘laydi.", 62, "Ko‘makchi hamda bog‘lovchilarni"),
    ("Guruh topshirig‘i", "Klub uchun qisqa shior tuzing. So‘ng mashg‘ulot turi, kuni, soati va joyini ko‘rsatgan e’lon yozing. Ikki matnda ishlatgan yordamchilarni izohlang.", 62, "Sport klubining reklama"),
    ("Shiorni e’longa aylantirish", "“Kurash bilan chiniqing!” jumlasini aniqlashtiring.", ["Guruhni nomlang.","Vaqt va joyni kiriting."], "Yangi guruh uchun kurash mashg‘ulotlari dushanba va juma kunlari soat 15 da maktab zalida o‘tadi.", 62, "to‘garaklar haqida e‘lon"),
    [
        ("“Sen uchun”da ko‘makchini yozing.", "uchun", "Uchun olmoshga bog‘langan.", 62, "Ko‘makchi hamda bog‘lovchilarni"),
        ("“Dushanba va juma”da va nima?", ["Bog‘lovchi","Ko‘makchi","Yuklama"], "Ikki kun nomini bog‘laydi.", 62, "Ko‘makchi hamda bog‘lovchilarni"),
        ("Shior uchun qaysi gap mos?", ["Kurash bilan chiniqing!","Zal ikkinchi qavatda.","Bugun juma."], "Shior harakatga undaydi.", 62, "Sport klubining reklama"),
        ("“Mashq ertaga soat uchda”da nima yetishmaydi?", ["Joy","Soat","Kun"], "Manzil ko‘rsatilmagan.", 62, "to‘garaklar haqida e‘lon"),
        ("“Bakovul kabi”da kabi qanday ma’no bildiradi?", ["O‘xshatish","Sabab","Vaqt"], "Bakovulga qiyoslanadi.", 62, "Ko‘makchi hamda bog‘lovchilarni"),
    ])

practice(
    "So‘rovnoma natijasidan essega",
    ("Tahliliy matn", "Avval savol va javoblar sonini, so‘ng natijani ayting. “O‘n kishidan oltitasi dasturchilikni tanladi” kuzatuv, “Menimcha, bunga texnikaga qiziqish sabab” taxmindir.", 72, "so‘rovnomangizning natijalari"),
    ("Kasblar kelajagi", "Robotlar qaysi kasbdagi ayrim ishlarni bajara olishi haqida esse yozing. Kirishdan so‘ng ikki yoki uch dalil keltiring. Xulosani ikki yoki uch gapda yozib, matnni tahrirlang.", 72, "fikringizni asoslovchi"),
    ("Tabrik matni", "Kasb bayrami uchun murojaat tuzing.", ["Kasb egasining mehnatini e’tirof eting.","Tilak bilan tugating."], "Aziz ustozlar! Bilim berganingiz uchun rahmat. Sizga ijodiy yutuqlar tilaymiz!", 72, "tabriknoma yozing"),
    [
        ("Natijani qaysi gap bildiradi?", ["Olti kishi shu kasbni tanladi.","Ehtimol, kasb qiziqdir.","Menimcha, yaxshi."], "Birinchi gap sanalgan javoblarni bildiradi.", 72, "so‘rovnomangizning natijalari"),
        ("Dalil qaysi qismda keng yoritiladi?", ["Asosiy qismda","Sarlavhada","Imzoda"], "Fikr asosiy qismda sharhlanadi.", 72, "fikringizni asoslovchi"),
        ("Qaysi so‘z taxminni bildiradi?", ["Ehtimol","Demak","Ammo"], "Ehtimol qat’iy bo‘lmagan fikrni anglatadi.", 72, "fikringizni asoslovchi"),
        ("“Aziz ustozlar!”ning vazifasi nima?", ["Murojaat","Xulosa","Hisobot"], "Tabrik kimga yo‘llangani aniq.", 72, "tabriknoma yozing"),
        ("Tabrikni qaysi gap bilan yakunlash mos?", ["Omad tilayman!","Nechta odam bor?","So‘rov tugadi."], "Tilak tabrik mazmuniga mos.", 72, "tabriknoma yozing"),
    ])

practice(
    "Jonivorlarga munosabat haqida dalilli matn",
    ("Tavsiya va dalil", "“Jonivorlarga ozor bermang” tavsiyadir. Matnda Anas bolalarning jonivorga qilgan muomalasini qoralagani tavsiyani asoslovchi dalildir.", 82, "Hayvonlarga shafqatsizlarcha"),
    ("Matn tuzing", "Hayvonlarga mehribon munosabat haqida ikkita qoida yozing. Darslikdagi voqeaga tayanib birini izohlang. Matnni tahrirlab, undan javob topiladigan ikki savol yozing.", 82, "qoidalaringizni hadislar"),
    ("Savolni tekshiring", "“Anas bolalar ishini qoraladi” jumlasiga savol tuzing.", ["Javobi gap ichida bo‘lishini tekshiring.","Shaxsni kim bilan so‘rang."], "Bolalar ishini kim qoraladi?", 82, "Yozgan matningizni tahrir"),
    [
        ("“Ozor bermang” qanday mazmun bildiradi?", ["Taqiq","Xabar","So‘roq"], "Harakatni bajarmaslik so‘ralgan.", 82, "Hayvonlarga shafqatsizlarcha"),
        ("Fikrni nima bilan dalillash so‘ralgan?", ["Matndagi rivoyat bilan","Sahifa bezagi bilan","Harf soni bilan"], "Hikoya qoidaning mazmunini ochadi.", 82, "qoidalaringizni hadislar"),
        ("Matnda Anas tilga olinsa, qaysi so‘roq unga mos?", ["Kim?","Nima?","Qachon?"], "Anas shaxs nomi.", 82, "Yozgan matningizni tahrir"),
        ("“Mehribon munosabat”da sifatni yozing.", "mehribon", "Munosabat belgisi ifodalangan.", 82, "Hayvonlarga shafqatsizlarcha"),
        ("Qaysi savolga “Anas bolalar ishini qoraladi”dan javob topilmaydi?", ["Voqea soat nechada bo‘lgan?","Kim qoraladi?","Kimlarning ishini qoraladi?"], "Vaqt berilmagan.", 82, "Yozgan matningizni tahrir"),
    ])

practice(
    "Taqlid fe’l va hayvon nomli iboralar",
    ("Tovushdan fe’lga", "Miyovlamoq tovushga, lapanglamoq holatga taqliddan hosil bo‘lgan. “Mushuk miyovladi”da -di o‘tgan zamonni bildiradi.", 83, "o‘tgan zamon shaklida"),
    ("Dialog", "Juftingiz bilan kichik voqea haqida suhbat yozing. Biri voqeani bo‘rttirsin, ikkinchisi mos ibora bilan javob bersin. Rollarni almashtiring.", 83, "og‘zaki dialoglar"),
    ("Iborani qo‘llash", "“Bitta vergul tushdi, butun matnim yaroqsiz!” degan do‘stingizga nima deysiz?", ["Xato kichik ekanini anglang.","Bo‘rttirishga mos iborani tanlang."], "Pashshadan fil yasama, vergulni tuzatamiz.", 83, "Pashshadan fil yasamoq"),
    [
        ("“Miyovlamoq”ni uchinchi shaxsda -di bilan yozing.", "miyovladi", "Miyovla asosiga -di qo‘shiladi.", 83, "o‘tgan zamon shaklida"),
        ("Holatga taqliddan yasalgan fe’lni toping.", ["lapanglamoq","miyovlamoq","vovullamoq"], "Lapanglash yurish holatini bildiradi.", 83, "o‘tgan zamon shaklida"),
        ("“Pashshadan fil yasamoq” nima degani?", ["Bo‘rttirmoq","Yordam bermoq","Kichraytirmoq"], "Kichik narsa ortiqcha kattalashtiriladi.", 83, "Pashshadan fil yasamoq"),
        ("“Ilonning yog‘ini yalagan” qanday kishiga aytiladi?", ["Ayyor","Sodda","Uyatchan"], "Ibora mug‘ombir kishini bildiradi.", 83, "og‘zaki dialoglar"),
        ("“It vovulladi” qaysi zamonda?", ["O‘tgan","Hozirgi","Kelasi"], "-di o‘tgan zamonni ko‘rsatadi.", 83, "o‘tgan zamon shaklida"),
    ])

practice(
    "Ixtiyoriy xarajat haqida ikki tomonlama esse",
    ("Munozara tuzilishi", "Bir holatning ijobiy va salbiy jihatini alohida yozing. Ularni “ammo” bilan qiyoslang. Xulosada o‘z fikringizga sabab keltiring.", 93, "ijobiy va salbiy"),
    ("Esse", "Qahramon hordiq uchun qo‘shimcha xarajat qildi. Bu tanlovning ikki tomonini muhokama qilib, essega sarlavha toping. Qoralamani sherigingiz bilan tahrirlang.", 93, "Essega chiroyli"),
    ("Dalillarni bog‘lang", "“Sayohat zavqli. U xarajat talab etadi.”", ["Qarama-qarshi tomonlarni ajrating.","Ikkinchi gapni ammo bilan bog‘lang."], "Sayohat zavqli, ammo u xarajat talab etadi.", 93, "ixtiyoriy xarajatlarini"),
    [
        ("Esse oldidan nima ro‘yxatlanadi?", ["Ijobiy va salbiy jihatlar","Faqat ismlar","Sahifa raqamlari"], "Ikki tomon qiyoslanadi.", 93, "ijobiy va salbiy"),
        ("“Ixtiyoriy”ga qarama-qarshi so‘z qaysi?", ["Majburiy","Erkin","Qiziqarli"], "Majburiy zaruratni bildiradi.", 93, "ixtiyoriy xarajatlarini"),
        ("Qaysi sarlavha mavzuga mos?", ["Zavq va xarajat","Osmon ranglari","Fe’l zamonlari"], "Sarlavha masalaning ikki tomonini ataydi.", 93, "Essega chiroyli"),
        ("Zidlov bog‘lovchisini toping.", ["ammo","hamda","yoki"], "Ammo fikrlarni qarshilantiradi.", 93, "ijobiy va salbiy"),
        ("Xulosada nima beriladi?", ["Asoslangan qarash","Tasodifiy savol","Yangi mavzu"], "Dalillardan muallif fikri kelib chiqadi.", 93, "ijobiy va salbiy"),
    ])

practice(
    "Oilaviy jadval va ravishli hikmat",
    ("Kirim va sarf so‘zlari", "Mablag‘ keladi, xarajat qilinadi, ortgan qism jamg‘ariladi. Namunaviy oilaga doir shu uch ma’lumotni jadvalga, so‘ng matnga aylantiring.", 97, "Oilaviy byudjetingiz"),
    ("Hikmatni davom ettiring", "“Yoshlik bilan keksalik orasidagi muddat naqadar qisqa!” jumlasidan boshlab matn yozing. Avval, hozir, hamisha ravishlarini ishlating.", 100, "Matningizda ravishlardan"),
    ("Shartli hisob", "Hikoya qahramoni har oy ikki birlikdan yig‘sa, bir yilda qancha bo‘ladi?", ["Bir yilda 12 oy bor.","Ikki birlikni 12 marta hisoblang."], "U bir yilda 24 birlik jamg‘aradi.", 100, "Taxminiy pensiya"),
    [
        ("Daromadni bildiradigan birikma qaysi?", ["Mablag‘ kelib tushdi.","Pul sarflandi.","Xarajat qilindi."], "Birinchi gap kirimni bildiradi.", 97, "Oilaviy byudjetingiz"),
        ("“Naqadar qisqa”da darajani qaysi so‘z bildiradi?", "naqadar", "Qisqalik darajasi ta’kidlangan.", 100, "Matningizda ravishlardan"),
        ("“Avval uchrashdik”da ravish nimani bildiradi?", ["Paytni","O‘rinni","Sababni"], "Qachon uchrashdik deb so‘raladi.", 100, "Matningizda ravishlardan"),
        ("Hisob taxmin ekanini qaysi so‘z ko‘rsatadi?", ["Taxminan","Albatta","Shubhasiz"], "Taxminan aniq bo‘lmagan qiymatni bildiradi.", 100, "Taxminiy pensiya"),
        ("“Hamisha”ga yaqin so‘zni toping.", ["Doimo","Ba’zan","To‘satdan"], "Hamisha muntazamlikni bildiradi.", 100, "Matningizda ravishlardan"),
    ])

practice(
    "Imtiyozlar jadvali va sonlar imlosi",
    ("Raqamdan so‘zga", "Murakkab sonning qismlari ajratib yoziladi. 63 soni oltmish uch deb yoziladi. Shunday son qatnashgan gapni ravish bilan kengaytiring.", 101, "sonlarni so‘zlar bilan"),
    ("So‘z ma’nosi", "Pand-nasihat o‘gitni, “pand berib ketdi” aldashni bildiradi. Ikkala birlik bilan gap yozing. “Qarisi bor uyning parisi bor” maqolini sharhlang.", 103, "pand berib ketibdi"),
    ("Ikki kunlik xizmat", "Namunada bir kun 80 000 so‘m, chegirma 15%. Ikki kunlik to‘lovni yozing.", ["Dastlab 160 000 so‘m chiqadi.","Chegirma 24 000 so‘mni ayiring."], "Erkin bobo ikki kun uchun jami 136 000 so‘m to‘laydi.", 102, "Mehmonxona 80 000"),
    [
        ("63 ni so‘z bilan yozing.", "oltmish uch", "Son qismlari ajratiladi.", 101, "sonlarni so‘zlar bilan"),
        ("Namunada bir kunlik to‘lov qancha?", ["80 000 so‘m","160 000 so‘m","24 000 so‘m"], "160 000 ikki kunlik narx.", 102, "Mehmonxona 80 000"),
        ("160 000 ning 15 foizi qancha?", ["24 000","15 000","8 000"], "O‘n foiz 16 000, besh foiz 8 000.", 102, "Mehmonxona 80 000"),
        ("“Pand berdi” iborasi qaysi ma’noda?", ["Aldadi","Maqtadi","Tingladi"], "Ibora matnda aldashni bildiradi.", 103, "pand berib ketibdi"),
        ("Pand-nasihatga mos izoh qaysi?", ["O‘git","Savol","Xabar"], "Pand-nasihat yaxshi yo‘l ko‘rsatishga qaratilgan.", 103, "pand berib ketibdi"),
    ])

sys.exit(finish())
