"""4-sinf, 3-qism. Otlarni takrorlash va sifatning otga bog‘lanishi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p3", 2, "Otlarni takrorlash va sifatning otga bog‘lanishi",
      "grade4/g4p3-ch02-takrorlash-sifat-va-ot.json", first=3)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, source in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], *source))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


A = (7, "berilgan jadvalni otlar")
B = (8, "Qanday otlarni bosh harf bilan yozasiz")
K = (9, "Qaysi gapda kelishik qo‘shimchasi otni otga")
practice(
    "Ikkinchi chorak takrori. Otlarning ma’nosi va shakli",
    ("Uch guruh", "Ot shaxs, narsa yoki joyni nomlaydi. Shifokor shaxs, dori narsa, dorixona joy. Kishilarning ismi va shaharning maxsus nomini bosh harf bilan boshlaymiz.", *A),
    ("Bog‘lanishni tekshiring", "«Latofatning singlisi» birikmasida -ning ikki otni bog‘lagan. «Singlisini chaqirdi» birikmasida -ni otni fe’lga bog‘lagan.", *K),
    ("Sayohat jadvali", "«Malika Buxorodan kitob oldi» gapidagi otlarni jadvalga ajrating.",
     ["Kim? Malika. Nima? Kitob.", "Qayerdan? Buxorodan. Joy nomini bosh shaklga qaytaraman."],
     "Shaxs — Malika, narsa — kitob, joy — Buxoro.", *A),
    [
        ("Qaysi qatorda faqat joy nomlari bor?", ["vodiy, qishloq", "daryo, baliqchi", "qalam, shahar"], "Vodiy ham, qishloq ham joyni bildiradi.", A),
        ("Shahar nomi qaysi gapda to‘g‘ri yozilgan?", ["Anvar Samarqandga ketdi.", "Anvar samarqandga ketdi.", "Anvar SamarQandga ketdi."], "Shahar nomi bosh harf bilan boshlanadi.", B),
        ("«Latofatning singlisi» birikmasida otlarni nima bog‘lagan?", ["-ning", "-ni", "-dan"], "Kimning singlisi? Latofatning.", K),
        ("«Bilolga xat yozdim» gapida Bilolga so‘zining so‘rog‘i nima?", ["Kimga?", "Kimni?", "Kimda?"], "Xat atalgan kishining ismiga -ga qo‘shilgan.", (9, "Bilolga xat, Latofatning singlisi")),
        ("«Ustani ko‘rdim» gapida ustani qaysi so‘zga bog‘langan?", "ko‘rdim", "Kimni ko‘rdim? Ustani.", K),
    ])

S = (11, "Shaxs-narsa belgisini bildirgan so‘z sifat deyiladi")
O = (12, "Berilgan otlarga mos sifatlar topib")
practice(
    "Sifat so‘z turkumi. Belgini so‘roq bilan topamiz",
    ("Belgi bildiruvchi so‘z", "Sifat shaxs yoki narsaning belgisini bildiradi. Sifatni topish uchun otdan qanday? yoki qanaqa? deb so‘raymiz. Qanday suv? Zilol suv.", *S),
    ("Manzarani tasvirlang", "Sharshara, suv, qoya so‘zlarining har biriga mos sifat tanlang. So‘ng shu birikmalardan foydalanib ikki gap yozing.", 10, "Viktoriya sharsharasi eng katta"),
    ("Qorli kun", "«Daraxtlar oq libosga burkandi» gapidan belgi bildirgan so‘zni toping.",
     ["Avval libos so‘ziga e’tibor beramiz.", "Qanday libos? Oq libos."],
     "Oq so‘zi rang belgisini bildirgan sifat.", 11, "Daraxtlar oq libosga burkangan"),
    [
        ("«Zilol suv oqdi» gapidan sifatni yozing.", "zilol", "Qanday suv? Zilol suv.", S),
        ("Sifatga beriladigan so‘roqni tanlang.", ["Qanaqa?", "Qachon?", "Kim?"], "Qanaqa? so‘rog‘i belgini aniqlaydi.", S),
        ("«Nordon olma» birikmasida nordon nimani bildiradi?", ["Mazani", "Miqdorni", "Harakatni"], "Olmaning ta’mi uning belgisidir.", O),
        ("Qaysi juftlik sifat va otdan tuzilgan?", ["ko‘m-ko‘k dala", "dala ko‘kardi", "dalaga bordi"], "Ko‘m-ko‘k sifat, dala ot.", O),
        ("«Sersuv daryo» birikmasidan belgisi aytilgan otni yozing.", "daryo", "Sersuv sifati daryoning belgisini bildiradi.", O),
    ])

M = (13, "Yaxshi so‘z - jon ozig‘i")
T = (14, "Topishmoqlarning javobini toping")
practice(
    "Sifatning otga bog‘lanishi. Maqol va topishmoq",
    ("Juftlikni ajrating", "Sifatni o‘zi belgisini bildirgan ot bilan birga o‘qing. «Yaxshi so‘z» birikmasida qanday so‘z? deb so‘raymiz. Yaxshi sifati so‘z otiga bog‘langan.", *M),
    ("Topishmoqning kaliti", "Buyumning nomini aytmay, shakli, rangi yoki mazasini ayting. Tinglovchi javob topgach, unga qaysi sifatlar yordam berganini so‘rang.", *T),
    ("Maqoldan ikki juftlik", "«Achchiq savol berib, shirin javob kutma» maqolidagi sifatlar qaysi otga bog‘langan?",
     ["Qanday savol? Achchiq savol.", "Qanday javob? Shirin javob."],
     "Achchiq sifati savolga, shirin sifati javobga bog‘langan.", 13, "Achchiq savol berib, Shirin javob kutma"),
    [
        ("«Odobli bola elga manzur» maqolida odobli qaysi otga bog‘langan? Otni yozing.", "bola", "Qanday bola? Odobli bola.", (13, "Odobli bola elga manzur")),
        ("«Rejali ish» birikmasidan sifatni yozing.", "rejali", "Ishning belgisi rejali so‘zi bilan ifodalangan.", (13, "Rejali ish - tejamli ish")),
        ("«Kichkina qozonning oshi totli» topishmog‘ida kichkina qaysi narsaning belgisi?", ["qozonning", "oshning", "olovning"], "Qanday qozon? Kichkina qozon.", T),
        ("«Dumaloq, sariq, nordon meva» ta’rifiga nima mos?", ["limon", "bodring", "yong‘oq"], "Uch belgini birga olsak, limon mos keladi.", T),
        ("Shaklni bildirgan sifatni tanlang.", ["dumaloq", "sariq", "nordon"], "Sariq rangni, nordon mazani bildiradi.", T),
    ])

V = (16, "Sevimli Vatan, go‘zal Vatan")
F = (17, "Ikkala meva ham ishtirok etgan bitta gap tuzing")
practice(
    "Sifat va ot birikmasidan gapga",
    ("Bir otga turli sifat", "Bitta otga bir necha belgi mos keladi. «Sevimli Vatan» va «go‘zal Vatan» birikmalarida ot bir xil, sifatlar turli belgini bildiradi.", *V),
    ("Ikki meva", "Olma va nokni tanlang. Har birining rangi va mazasini alohida gaplarda tasvirlang. Keyin ikkala meva ishtirok etgan bitta gap tuzing. Har bir sifatning tagiga chizing.", *F),
    ("Birikmalarni birlashtirish", "«Qizil olma» va «sariq nok» birikmalarini bir gapga kiriting.",
     ["Har bir rangni tegishli meva nomi bilan birga saqlayman.", "Ikkala mevaga mos harakat tanlayman."],
     "Savatga qizil olma va sariq nok soldim.", *F),
    [
        ("«Katta ko‘z» birikmasida qanday? so‘rog‘iga javobni yozing.", "katta", "Katta so‘zi ko‘zning hajmini bildiradi.", (15, "old qismiga katta ko‘z")),
        ("«Sevimli Vatan, go‘zal Vatan» birikmalarida qaysi ot takrorlangan?", "Vatan", "Har ikkala sifat ham Vatan so‘ziga bog‘langan.", V),
        ("«Shirin nok va nordon olma» birikmasida nordon qaysi otga bog‘langan? Otni yozing.", "olma", "Nordonlik olmaning belgisi.", F),
        ("Qaysi gapda ikkala mevaning ham belgisi aytilgan?", ["Shirin nok va qizil olma oldik.", "Nok va olma oldik.", "Sariq nok oldik."], "Shirin nokning, qizil olmaning belgisini bildiradi.", F),
        ("«Katta yashil olma» birikmasida nechta sifat bor?", ["Ikkita", "Bitta", "Uchta"], "Katta hajmni, yashil rangni bildiradi.", F),
    ])

P = (18, "Tuzgan gapingizni so‘z turkumlari bo‘yicha tahlil qiling")
D = (19, "dengiz hayvonlar qanday sifatlarga ega")
practice(
    "Ijodkorlik soati. Chiziqdan tasvir, tasvirdan hikoya",
    ("Tasvirdan gapga", "Chizgan narsangizni ot bilan nomlang, ko‘rinishini sifat bilan tasvirlang, nima qilayotganini fe’l bilan ayting. «Kichik baliq suzdi» gapida uchala turkum ham bor.", *P),
    ("Dengiz manzarasi", "Qog‘ozga yoy chizing. Uni baliq yoki delfin shakliga aylantiring. Rang va hajmni bildiruvchi so‘zlar bilan ikki gap yozing. Sifatlarni chizib, qaysi otga bog‘langanini ko‘rsating.", *D),
    ("Shaklga jon beramiz", "Yoydan delfin chizdingiz. Uning rangini va harakatini ayting.",
     ["Kulrang so‘zi rangni bildiradi. Delfin hayvon nomi.", "Sakradi fe’li delfinning harakatini bildiradi."],
     "Kulrang delfin sakradi.", *P),
    [
        ("«Kichik baliq suzdi» gapidan otni yozing.", "baliq", "Nima suzdi? Baliq.", P),
        ("«Kulrang delfin sakradi» gapidan sifatni yozing.", "kulrang", "Qanday delfin? Kulrang.", D),
        ("«Ulkan kit suzdi» gapida harakat bildirgan so‘zni yozing.", "suzdi", "Nima qildi? Suzdi.", P),
        ("Qaysi birikmada dengiz hayvonining hajmi aytilgan?", ["ulkan kit", "ko‘k dengiz", "oq bulut"], "Ulkan so‘zi kitning kattaligini bildiradi.", D),
        ("«Sariq baliq» birikmasiga fe’l qo‘shib gap tuzing.", ["Sariq baliq suzdi.", "Sariq va kichik baliq.", "Ikkita sariq baliq."], "Suzdi fe’li harakatni bildirdi.", P),
    ])

sys.exit(finish())
