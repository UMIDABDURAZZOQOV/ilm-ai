"""Matematika 4-sinf, 4-qism. 118–120-mavzular, PDF 32–40."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p4", 6, "Ko‘pburchaklar va piramidalar",
      "grade4/g4p4-ch06-piramidalar.json", first=10)

lab = picture(32, "moddalar", (486, 108, 818, 330))
solids = picture(32, "hajmli-shakllar-va-izlar", (139, 483, 766, 640))
objects = picture(32, "piramidaga-oxshash-buyumlar", (117, 759, 769, 892))
pyramid_code = picture(32, "piramida-kodi", (109, 911, 795, 1132))
pyramid = picture(33, "piramidaning-uchi-va-asosi", (151, 149, 310, 315))
parts = picture(33, "piramidaning-boyalgan-qismlari", (116, 518, 814, 655))
shape_grid = picture(33, "yassi-va-hajmli-shakllar", (130, 746, 815, 898))
types = picture(34, "piramida-turlari", (132, 167, 714, 330))
tetra_code = picture(34, "tetraedr-kodi", (121, 470, 800, 634))
tetra = picture(34, "tetraedr", (649, 450, 759, 582))
face_shapes = picture(34, "piramida-yoqlari-shakllari", (130, 876, 739, 975))
pyramid_quote = "Asosi ixtiyoriy ko‘pburchak, yon yoqlari esa umumiy uchga ega bo‘lgan uchburchaklardan iborat"
lesson(
    "Uchburchak va piramida",
    figures=[lab, solids, objects, pyramid_code, pyramid, parts, shape_grid, types, tetra_code, tetra, face_shapes],
    cards=[
        card("Piramidaning asosi va uchi",
             "Piramidaning asosi ko‘pburchak. Yon yoqlari uchburchak bo‘lib, barchasi bitta umumiy uchda tutashadi.",
             33, pyramid_quote, figs=[lab["id"], pyramid["id"]]),
        card("Piramidani asosidan taning", "Asosi uchburchak bo‘lsa, uchburchakli piramida deyiladi. Asosi to‘rtburchak bo‘lsa, to‘rtburchakli piramida deyiladi.",
             34, "Piramidaning nomi uning asosida yotgan shaklga bogliq.", figs=[types["id"], objects["id"], tetra["id"]]),
    ],
    examples=[
        ex("Piramidaning hajmi", "Kubning qirrasi 12 cm. Piramidaning hajmi shu kubnikidan uch marta kichik. Piramidaning hajmi qancha?",
           [r"Kubning hajmi $12\times12\times12=1728$ cm³.", r"$1728\div3=576$ cm³."],
           "576 cm³", 33, "Piramidaning hajmi kubning hajmidan 3 marta kichik."),
    ],
    qs=[
        ch("Faqat kvadrat iz beradigan, kubdan boshqa faqat to‘g‘ri to‘rtburchak iz beradigan va faqat uchburchak iz beradigan shakllarni shu tartibda tanlang.",
           ["a, e, b", "a, d, f", "e, a, f"],
           ["a — kub, e — to‘g‘ri burchakli parallelepiped, b ning barcha yoqlari uchburchak."],
           32, "Qaysi shaklning barcha izlari", fig=solids["id"]),
        ch("Kodni hisoblang. Pastdagi qatordagi sonlarga mos harflardan qanday so‘z hosil bo‘ladi?",
           ["PIRAMIDA", "PIRALIDA", "PIRADIMA"],
           ["48 560 P, 14 780 I, 50 045 R, 90 243 A, 62 452 M, 14 780 I, 22 635 D, 90 243 A."],
           32, "Bu so‘zning ma‘nosi nima?", fig=pyramid_code["id"]),
        ch("Qizil rangda belgilangan qismlarni chapdan o‘ngga aniqlang.",
           ["Yon yoq, qirra, uch, asos", "Asos, uch, qirra, yon yoq", "Yon yoq, uch, qirra, asos"],
           ["Birinchida yon uchburchak, ikkinchida chiziq, uchinchida bitta nuqta va to‘rtinchida pastki yuz belgilangan."],
           33, "Qaysi rasmda piramidaning", fig=parts["id"]),
        ch("Katakli rasmdagi shakllarni chapdan o‘ngga sanang. Hajmli shakllar qaysilar?",
           ["Birinchi va uchinchi", "Birinchi va ikkinchi", "Ikkinchi va to‘rtinchi"],
           ["Birinchisi piramida, uchinchisi kub. Ikkinchisi va to‘rtinchisi yassi shakllar."],
           33, "faqat hajmli shakllarni ko‘chirib chizing", fig=shape_grid["id"]),
        num("12 cm qirrali kub hajmi piramida hajmidan 3 marta katta. Kubning hajmi necha kub santimetr?",
            "1728", [r"$12\times12\times12=1728$ cm³."], 33, "Akmalda tomoni 12 cm bo‘lgan kub va piramida bor."),
        num(r"Koddagi $x\div5+140=180$ tenglamada $x$ ni toping.", "200",
            [r"$x\div5=40$. $x=40\times5=200$."], 34, "Tenglamalarning ildizini toping.", fig=tetra_code["id"]),
        ch("Tenglamalarni yeching. Pastki qatordagi sonlarga mos harflarni qo‘ying. Shakl nomi qanday?",
           ["TETRAEDR", "TETRADER", "TETRAERD"],
           ["Ildizlar 200 A, 152 D, 32 E, 8 R, 80 T, 20 E.", "Qator 80, 32, 80, 8, 200, 20, 152, 8. So‘z TETRAEDR."],
           34, "Barcha qirralari teng", fig=tetra_code["id"]),
        num("Bir xil 6 ta cho‘pni tetraedrning qirralari qilib tutashtiring. Nechta teng tomonli uchburchak yoq hosil bo‘ladi?",
            "4", ["Tetraedrda bitta uchburchak asos va uchta uchburchak yon yoq bor."],
            34, "to‘rtta teng tomonli uchburchak yasash mumkinmi?"),
        num("20 ta yog‘och piramida 9 kg 200 g. Plastmassa piramida bitta yog‘och piramidadan 5 marta yengil. Uning massasi necha gramm?",
            "92", [r"Bitta yog‘och piramida $9200\div20=460$ g.", r"$460\div5=92$ g."],
            34, "Plastmassa piramidaning massasini toping."),
    ],
)

construction = picture(35, "qurilish-materiallari", (493, 96, 825, 285))
buildings = picture(35, "besh-inshoot", (112, 381, 795, 561))
sequences = picture(35, "yulduz-va-piramida-qatori", (112, 673, 798, 772))
earthmovers = picture(36, "buldozerlar-jadvali", (126, 287, 779, 387))
tipi = picture(36, "tipi-rasmi", (584, 648, 792, 791))
wigwam = picture(36, "vigvam-rasmi", (584, 790, 792, 930))
tipi_key = picture(36, "tipi-kodi", (119, 667, 567, 756))
wigwam_key = picture(36, "vigvam-kodi", (119, 807, 555, 929))
units = picture(36, "massa-kataklari", (95, 1043, 791, 1112))
digits = picture(37, "ustun-amallari-kataklari", (165, 169, 794, 261))
colouring = picture(37, "qatlamli-piramida", (690, 540, 828, 735))
cutouts = picture(37, "piramidaning-qogoz-detallari", (579, 959, 802, 1119))
cipher_quote = "Misollarni yeching. Yashiringan so‘zlarni toping."
digit_quote = "Tushirib qoldirilgan raqamlarni toping."
unit_quote = "Berilgan o‘lchov birliklarida ifodalang."
lesson(
    "Ko‘pburchak va piramida",
    figures=[construction, buildings, sequences, earthmovers, tipi, wigwam, tipi_key, wigwam_key, units, digits, colouring, cutouts],
    cards=[
        card("Piramidaning belgisi", "Piramidaning yon yoqlari bitta uchda tutashadi. Asosi uchburchak yoki ko‘proq tomoni bor shakl bo‘lishi mumkin.",
             35, "Ushbu obyektlar orasidan piramidani toping.", figs=[construction["id"], buildings["id"], tipi["id"], wigwam["id"]]),
        card("Piramida yoqlarining yuzi", "To‘rtburchakli piramidada bitta to‘rtburchak asos va to‘rtta uchburchak yon yoq bor.",
             37, "to‘rtta bir xil", fig=cutouts["id"]),
    ],
    examples=[
        ex("Qolgan qum",
           "Qurilishga birinchi mashina 2 785 kg, ikkinchisi 120 kg kam qum keltirdi. 7 kun davomida har kuni 280 kg ishlatildi. Qancha qum qoldi?",
           [r"Jami $2785+(2785-120)=5450$ kg.", r"Sarflangan qum $7\times280=1960$ kg.",
            "$5450-1960=3490$ kg."], "3 490 kg", 35, "Keyingi haftaning dushanbasigacha qancha qum qoladi?"),
        ex("Piramida detallarining yuzi", "Chizmadan foydalanib kvadrat asos va bitta uchburchak yon yoqning yuzini toping.",
           [r"Kvadrat $8\times8=64$ cm².", r"Uchburchak $8\times11\div2=44$ cm²."],
           "64 cm² va 44 cm²", 37, "detaining yuzini toping", fig=cutouts["id"]),
    ],
    qs=[
        ch("Rasmdagi qaysi inshoot piramida?", ["Eng o‘ngdagi sarg‘ish inshoot", "Chapdan ikkinchi qora inshoot",
                                               "O‘ngdan ikkinchi minora"],
           ["Eng o‘ngdagi inshootning uchburchak yon tomonlari bitta uchga tutashgan."],
           35, "Ushbu obyektlar orasidan piramidani toping.", fig=buildings["id"]),
        num("Rasmning o‘ng qatoridagi piramidalarni kuzating. Keyingi piramida asosida nechta tomon bo‘ladi?",
            "7", ["Asos tomonlari 3, 4, 5, 6 bo‘lib ortib boryapti. Keyingisida 7 ta tomon bo‘ladi."],
            35, "Shakllar ketma-ketligida keyin keladigan shaklning rasmini chizing.", fig=sequences["id"]),
        num("Birinchi buldozer soatiga 78 m² tekislaydi. Ikkinchisi 13 m² kam tekislaydi. Ikkalasi 4 soatda necha kvadrat metrni tekislaydi?",
            "572", [r"Ikkinchisi $78-13=65$ m²/h. 4 soatda birinchisi 312 m², ikkinchisi 260 m².",
                    "$312+260=572$ m²."], 36, "Bu ikki buldozer 4 soatda necha kvadrat metr yerni tekislaydi?", fig=earthmovers["id"]),
        ch("Birinchi koddagi har bir amal natijasiga mos harfni oling. Chodirning nomi qanday?",
           ["TIPI", "TIVI", "PITI"],
           [r"$27175\div25=1087$ T, $1087\times40=43480$ I. $4070\times6=24420$ P.",
            "$43480-24420=19060$ I."], 36, cipher_quote, fig=tipi_key["id"]),
        ch("Ikkinchi kodni yeching. Natijalarga mos harflar qaysi nomni beradi?",
           ["VIGVAM", "VIVGAM", "VIGVOM"],
           [r"$645\div15=43$ V. $43\times180=7740$ I. $7740-7319=421$ G.",
            r"$8\times421=3368$ V. $3368\div4=842$ A. $842+224=1066$ M."],
           36, cipher_quote, fig=wigwam_key["id"]),
        num("Massa jadvalidagi 1 900 sentner necha tonna bo‘ladi?", "190",
            [r"1 tonna 10 sentner. $1900\div10=190$ t."], 36, unit_quote, fig=units["id"]),
        ch("Ustundagi uch amalni tiklang. Chapdan o‘ngga ularning natijalarini tanlang.",
           ["736 823, 531 811, 293 600", "737 823, 532 811, 293 600", "736 823, 531 819, 297 600"],
           [r"$157898+578925=736823$. $800540-268729=531811$.", r"$3670\times80=293600$."],
           37, digit_quote, fig=digits["id"]),
        num(r"Mineral namunalari: birinchisi $\frac35$ kg, ikkinchisi undan $\frac1{20}$ kg kam. Uchinchisi birinchi ikkitasi massasining yig‘indisiga teng. Uchalasi necha kilogramm?",
            "2,3", [r"Birinchisi $\frac{12}{20}$ kg, ikkinchisi $\frac{11}{20}$ kg, uchinchisi $\frac{23}{20}$ kg.",
                    r"Jami $\frac{12+11+23}{20}=\frac{46}{20}=2{,}3$ kg."],
            37, "Bu uchta namunaning umumiy massasini toping."),
        ch("To‘rtta qatlam va to‘rtta rang bor. Yonma-yon qatlamlar bir xil rangda bo‘lmasin. 30 o‘quvchi har xil usulda bo‘yay oladimi?",
           ["Ha, 108 ta usul bor.", "Yo‘q, faqat 24 ta usul bor.", "Yo‘q, faqat 16 ta usul bor."],
           [r"Birinchi qatlamga 4 tanlov bor. Qolgan har bir qatlamga 3 tanlov bor.",
            r"$4\times3\times3\times3=108$ usul. Bu 30 dan ko‘p."],
           37, "birorta piramida boshqasiga o‘xshamaydigan qilib bajara oladilarmi?", fig=colouring["id"]),
        num("Ketma-ketlikning chap guruhida yulduz uchlari bittadan kamayadi. Keyingi shaklning nechta uchi bo‘ladi?",
            "3", ["Ko‘rinadigan uchlar 7, 6, 5 va 4 ta. Navbatdagisi 3 ta."],
            35, "Qonuniyatni aniqlang.", fig=sequences["id"]),
    ],
)

giza_photo = picture(38, "qadimgi-piramidalar", (479, 111, 807, 300))
face_matching = picture(38, "piramida-yoqlarini-moslash", (141, 377, 734, 558))
grid_net = picture(38, "katakli-piramida-yoyilmasi", (548, 610, 797, 861))
coloured_nets = picture(38, "rangli-piramida-yoyilmalari", (120, 943, 645, 1127))
khufu = picture(39, "xeops-piramidasi", (599, 340, 825, 480))
khufu_key = picture(39, "xeops-kodi", (153, 344, 580, 468))
giza_key = picture(39, "giza-kodi", (162, 602, 795, 691))
world = picture(39, "misr-va-meksika-kaliti", (118, 834, 794, 1104))
flow = picture(40, "kemet-algoritmi", (94, 206, 776, 425))
maya = picture(40, "maya-kodi", (128, 760, 657, 864))
net_quote = "Piramidaning yoyilmasi - bu piramida barcha tomonlarining tekislikdagi tasviri."
lesson(
    "Piramida va uning yoyilmasi",
    figures=[giza_photo, face_matching, grid_net, coloured_nets, khufu, khufu_key, giza_key, world, flow, maya],
    cards=[
        card("Asos va yon yoqlar", "Piramida yoyilmasida bitta ko‘pburchak asos bor. Asosning har tomoniga bittadan uchburchak yon yoq mos keladi.",
             38, net_quote, figs=[giza_photo["id"], coloured_nets["id"]]),
        card("Yoyilmaning yuzini hisoblang", "Asos yuziga barcha yon yoqlarning yuzlarini qo‘shing. Natija piramida to‘la sirtining yuziga teng.",
             39, "Yoyilmaning to‘la yuzini toping.", figs=[grid_net["id"], khufu["id"]]),
    ],
    examples=[
        ex("Oltiburchakli piramida", "Asos 276 cm². Har bir yon yoq undan 4 marta kichik. Yoyilmaning yuzi qancha?",
           [r"Bir yon yoq $276\div4=69$ cm². Oltita yon yoqning yuzi $6\times69=414$ cm².",
            "$276+414=690$ cm²."], "690 cm²", 39, "Akmal oltiburchakli piramidaning yoyilmasini yasadi."),
    ],
    qs=[
        ch("Rasmdagi asosi kvadrat bo‘lgan piramida qaysi yassi shakllardan tuzilgan?",
           ["Bitta kvadrat va to‘rtta uchburchak", "Ikkita kvadrat va to‘rtta uchburchak",
            "Bitta kvadrat va to‘rtta to‘g‘ri to‘rtburchak"],
           ["Kvadrat asosning to‘rtta tomoni bor. Har tomonga bittadan uchburchak yon yoq tutashadi."],
           38, "Har bir piramida uchun uning yoqlari bo‘lishi mumkin bo‘lgan ko‘pburchaklarni tanlang.",
           fig=face_matching["id"]),
        num("Katakli chizmadagi yoyilmaning umumiy yuzi nechta katak?", "48",
            [r"Asos kvadratining yuzi $4\times4=16$ katak.",
             r"Bir yon uchburchak $4\times4\div2=8$ katak. Jami $16+4\times8=48$."],
            38, "Siz bu yoyilmaning yuzini topa olasizmi?", fig=grid_net["id"]),
        ch("Koddagi har bir amalni hisoblang. Natijalarga mos harflardan qaysi hukmdorning nomi chiqadi?",
           ["XEOPS", "XEOPL", "EXOPS"],
           [r"$79\times806=63674$ X, $362700\div900=403$ E, $63674+403=64077$ O.",
            r"$64077\div53=1209$ P, $8003-1209=6794$ S."],
           39, "eng katta piramida qaysi hukmdor uchun qurilganini toping", fig=khufu_key["id"]),
        ch("Jadvaldagi yuzlarni cm² ga o‘tkazing. O‘sish tartibida mos harflarni o‘qing. Qaysi joy nomi chiqadi?",
           ["GIZA", "GAZI", "GZIA"],
           ["Harflar bilan 42 G, 402 I, 420 Z va 600 A chiqadi."],
           39, "Misrdagi eng katta piramida qayerda joylashganini toping.", fig=giza_key["id"]),
        ch("Piramidalar ostidagi tenglamalarni yeching. Chap va o‘ng rasmlar uchun jadvaldan mamlakatlarni toping.",
           ["Misr va Meksika", "Meksika va Misr", "Misr va Peru"],
           [r"$x=(8638-2261)\div7=911$. Bu Misr.", r"$y+7=1638\div78=21$ va $y=14$. Bu Meksika."],
           39, "bu qadimiy piramidalar qaysi mamlakatlarda joylashganini toping.", fig=world["id"]),
        num("Algoritm jadvalida $x=32$. $y$ ni toping.", "1004",
            [r"$32\times18=576$. 576 soni 650 dan kichik. $576+428=1004$."],
            40, "Amallarni algoritm bo‘yicha bajaring.", fig=flow["id"]),
        ch("Jadvaldagi har bir $x$ uchun algoritmni bajaring. Natijalarni kichigidan kattasiga tartiblang. Qaysi so‘z chiqadi?",
           ["KEMET", "KEMTE", "KEMETI"],
           ["Jadval tartibida 261 E, 1 004 T, 716 E, 117 K, 441 M.",
            "O‘sish tartibida 117 K, 261 E, 441 M, 716 E, 1 004 T."],
           40, "Qadimgi misrliklar o‘z yurtini qanday ataganlar?", fig=flow["id"]),
        num("Akmalning piramidasida 5 ta yon yoq bor. Madinaniki undan 2 marta ko‘p. Madinaning piramidasi asosida nechta tomon bor?",
            "10", [r"Madinaning piramidasida $5\times2=10$ yon yoq.", "Har yon yoqqa asosning bittadan tomoni mos keladi."],
            40, "Madina yasagan piramida asosidagi ko‘pburchakning nechta tomoni bor?"),
        ch("Besh xonali natijalarni kichigidan kattasiga yozing. Oxirgi harfni A deb o‘qing. Qaysi xalq nomi chiqadi?",
           ["MAYA", "MAYY", "MYAA"],
           ["Besh xonali natijalar 10 180 M, 10 614 A, 20 784 Y va 47 354 Y.",
            "Oxirgi bosma Y o‘rniga A o‘qilsa, MAYA hosil bo‘ladi."],
           40, "Besh xonali sonlarni o‘sish tartibida joylashtiring.", fig=maya["id"]),
        num("Kichik maketga 175 g, o‘rtanchasiga bundan 78 g ko‘p plastilin ketdi. Kattasiga kichiknikidan 3 marta ko‘p ketdi. Jami necha gramm?",
            "953", [r"O‘rtanchasi $175+78=253$ g. Kattasi $175\times3=525$ g.",
                    "$175+253+525=953$ g."], 40, "Bu uchta piramidaning birgalikdagi massasi necha gramm?"),
    ],
)

raise SystemExit(finish())
