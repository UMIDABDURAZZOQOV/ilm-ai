"""2-sinf, 1-qism. Suhbatda tovush va harflar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g2-p1", 3, "Suhbatda tovush va harflar",
      "grade2/g2p1-ch03-suhbat-tovush.json", first=6)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "O‘zbekistonni xaritadan topamiz",
    ("Ayting va yozing", "Nutq tovushlarini aytamiz va eshitamiz. Harflarni yozamiz va o‘qiymiz. O‘zbekiston so‘zining boshida o‘ tovushi eshitiladi.", 9, "nutq tovushlari deyiladi"),
    ("Xarita yonida", "Yurtingiz nomini ayting. Davlat haqida ikkita gap yozing. Birinchi so‘zdagi unli tovushni talaffuz qiling.", 6, "dunyo xaritasiga"),
    ("Birinchi tovush", "«Davlat» so‘zi qanday boshlanadi?", ["So‘zni sekin ayting.","Birinchi tovushga quloq soling."], "D tovushi bilan.", 6, "Davlatning o‘z aholisi"),
    [
        ("Matnda nima kuzatilgan?", ["xarita","soat","deraza"], "Xaritada davlatlar ko‘rsatiladi.", 6, "dunyo xaritasiga"),
        ("«Aholi» qaysi unli bilan boshlanadi?", "a", "Avval a aytiladi.", 6, "Davlatning o‘z aholisi"),
        ("O‘zbekiston so‘zidagi birinchi harfni tanlang.", ["O‘","O","U"], "O‘ bilan yozamiz.", 9, "nutq tovushlari deyiladi"),
        ("Nimani eshitamiz?", ["tovushni","harfni","satrni"], "Tovush quloqqa eshitiladi.", 9, "nutq tovushlari deyiladi"),
        ("Matnga ko‘ra davlatda kimlar yashaydi?", ["odamlar","faqat qushlar","faqat baliqlar"], "Aholi odamlar degani.", 6, "Davlatning o‘z aholisi")
    ])

practice(
    "Mehmon kutamiz",
    ("Ovoz va unli", "Unli tovush aytilganda havo erkin o‘tadi. Mehmon so‘zida e va o unlilari bor.", 20, "oltita unli tovush bor"),
    ("Suhbat", "Mehmonni kutib oling. Uni choyga taklif eting. Javobida rahmat eshiting. Taklifdagi unlilarni sanang.", 17, "Har bir mehmon"),
    ("Choy", "Choy so‘zida qaysi unli bor?", ["Ch va y ni ajrating.","O qoladi."], "Bitta unli bor. U o.", 17, "menga choy uzatdilar"),
    [
        ("Mehmonga nima uzatildi?", "choy", "Matnda choy aytilgan.", 17, "menga choy uzatdilar"),
        ("Taklifga mos so‘z qaysi?", ["marhamat","kecha","salomlashdi"], "Marhamat bilan taklif qilamiz.", 17, "Har bir mehmon"),
        ("Mehmon so‘zida nechta unli bor?", "2", "E va o.", 20, "oltita unli tovush bor"),
        ("O‘zbek tilida nechta unli tovush bor? Raqam yozing.", "6", "A, e, i, o, u, o‘.", 20, "oltita unli tovush bor"),
        ("Choy so‘zidagi unlini yozing.", "o", "Ch va y undosh.", 17, "menga choy uzatdilar")
    ])

practice(
    "Samarqandga sayohat",
    ("Undosh tovush", "Undosh aytganda havo to‘siqqa uchraydi. Samarqand so‘zini ayting. Boshidagi s undosh.", 34, "Kichik tajriba o‘tkazing"),
    ("Sayohat savoli", "Samarqand haqida bir savol bering. Javobda qadimiy va go‘zal so‘zlarini ishlating. Ikkala so‘zning bosh undoshini ayting.", 31, "Samarqand qanday joy"),
    ("Shahar belgilari", "«Go‘zal shahar»dagi so‘zlar qaysi undoshlardan boshlanadi?", ["Go‘zalni sekin ayting.","Shahar boshidagi ikki harfni birga o‘qing."], "G va sh.", 31, "go‘zal va qadimiy"),
    [
        ("Matndagi shahar nomini yozing.", "Samarqand", "Hikoyada shu shahar tasvirlangan.", 31, "go‘zal va qadimiy"),
        ("Samarqandning birinchi undoshini yozing.", "s", "So‘z s bilan boshlanadi.", 34, "Kichik tajriba o‘tkazing"),
        ("Qadimiy so‘zining birinchi harfi qaysi?", ["q","k","g"], "Qadimiy q bilan yoziladi.", 31, "go‘zal va qadimiy"),
        ("Qaysi gap savol?", ["Samarqand qanday joy?","Shahar go‘zal.","Biz bordik."], "Qanday deb so‘ralgan.", 31, "Samarqand qanday joy"),
        ("Undosh talaffuzida nima bo‘ladi?", ["havo to‘siqqa uchraydi","faqat ovoz eshitiladi","havo erkin chiqadi"], "Undoshda to‘siq bor.", 34, "Kichik tajriba o‘tkazing")
    ])

practice(
    "Allomalar nomida jarangli va jarangsiz undoshlar",
    ("Ovozga quloq tuting", "B aytilganda ovoz ham, shovqin ham eshitiladi. P aytilganda faqat shovqin eshitiladi. B jarangli, p jarangsiz.", 50, "jarangli va jarangsiz"),
    ("Olimlar yurti", "Matndan ikki olim ismini yozing. Ular haqida nimani bilishni istashingizni savol shaklida ayting. Sino va Beruniy boshidagi tovushlarni qiyoslang.", 48, "Ibn Sino, Al-Xorazmiy"),
    ("B va s", "Beruniy va Sino boshidagi undoshlar qanday?", ["B ni ayting. Ovoz bor.","S ni ayting. Shovqin eshitiladi."], "B jarangli, s jarangsiz.", 48, "Abu Rayhon Beruniy"),
    [
        ("Beruniy qaysi undosh bilan boshlanadi?", "b", "Avval b keladi.", 48, "Abu Rayhon Beruniy"),
        ("Sino boshidagi tovush qanday?", ["jarangsiz","jarangli","unli"], "S jarangsiz.", 48, "Ibn Sino, Al-Xorazmiy"),
        ("B ning jarangsiz juftini yozing.", "p", "B va p juft.", 50, "jarangli va jarangsiz"),
        ("Qaysi undoshda ovoz ham bor?", ["d","t","k"], "D jarangli.", 50, "jarangli va jarangsiz"),
        ("Olim nomini tanlang.", ["Ibn Sino","Samarqand","mahalla"], "Ibn Sino alloma.", 48, "Ibn Sino, Al-Xorazmiy")
    ])

practice(
    "Dasturxon odobi va so‘z imlosi",
    ("Talaffuz va yozuv", "Jo‘ja va jurnal boshidagi tovushni tinglang. Biroz farqli eshitilsa ham, ikkalasi j harfi bilan yoziladi. Hurmat h bilan, xushmuomala x bilan boshlanadi.", 64, "J harfi ikki xil"),
    ("Odob haqida gapiring", "Ovqat payti qanday odoblarga amal qilasiz? Javobingizga hurmat so‘zini qo‘shing. Keyin kattalarga bitta muloyim savol yozing.", 61, "Ovqatlanishda ham odob"),
    ("So‘zni tekshirish", "«Bobojon» so‘zidagi j ni toping.", ["Bobo va jon qismlarini ayting.","Jonning boshiga qarang."], "J harfi jon qismida.", 61, "ovqatni shoshmasdan"),
    [
        ("Bobo qanday ovqatlanishni aytgan?", ["shoshmasdan","yugurib","shoshilib"], "Odob bilan yeyish aytilgan.", 61, "ovqatni shoshmasdan"),
        ("Jurnal boshidagi harfni yozing.", "j", "J bilan yoziladi.", 64, "J harfi ikki xil"),
        ("Qaysi so‘z h bilan boshlanadi?", ["hurmat","xat","xabar"], "Hurmatning bosh harfi h.", 64, "J harfi ikki xil"),
        ("«...ushmuomala»ga nima qo‘shiladi?", ["x","h","j"], "Xushmuomala x bilan yoziladi.", 64, "J harfi ikki xil"),
        ("Savol oxiridagi belgi qaysi?", ["so‘roq","nuqta","vergul"], "Javob kutiladi.", 61, "Ovqatlanishda ham odob")
    ])

practice(
    "Mahallamdagi qo‘shnilar",
    ("Ikki harfni birga o‘qing", "Sh, ch va ng ikki harf orqali bir tovushni bildirishi mumkin. Qo‘shni so‘zida sh birga o‘qiladi.", 79, "Harf birikmalari va bo‘g‘inlarni"),
    ("Mahalla haqida", "Qo‘shningiz bilan salomlashishni mashq qiling. Ko‘cha, qo‘shni va tong so‘zlari bilan kichik hikoya tuzing.", 77, "Mening mahallam"),
    ("So‘zlarni qiyoslang", "Qo‘shni va ko‘cha ichidagi birikmalarni toping.", ["Qo‘sh-ni deb ayting.","Ko‘-cha deb ayting."], "Qo‘shni ichida sh, ko‘cha ichida ch.", 77, "faqat yon qo‘shnimiz"),
    [
        ("Qo‘shni so‘zidagi harf birikmasini yozing.", "sh", "Sh birga o‘qiladi.", 77, "faqat yon qo‘shnimiz"),
        ("Ko‘cha ichidagi birikma qaysi?", ["ch","sh","ng"], "Ko‘-cha.", 77, "Mening mahallam"),
        ("Tong oxiridagi birikmani yozing.", "ng", "Ng bitta tovush.", 79, "Harf birikmalari va bo‘g‘inlarni"),
        ("Sh nechta harfdan tuzilgan?", "2", "S va h.", 79, "Harf birikmalari va bo‘g‘inlarni"),
        ("Katta qo‘shniga qaysi gap mos?", ["Assalomu alaykum!","Tez yur!","Bu kim?"], "Salom hurmatni bildiradi.", 77, "faqat yon qo‘shnimiz")
    ])

sys.exit(finish())
