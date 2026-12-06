"""Matematika 4-sinf, 4-qism. 111–112-mavzular, PDF 11–16."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p4/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p4", 2, "Markaziy simmetriya va masalalar",
      "grade4/g4p4-ch02-markaziy-simmetriya.json", first=3)

flower = picture(11, "gul-simmetriyasi", (515, 108, 844, 330))
ornaments = picture(11, "naqsh-rapportlari", (126, 412, 805, 568))
sectors = picture(11, "sektorlar-yasash", (702, 616, 829, 850))
point = picture(11, "markaz-va-nuqtalar", (651, 935, 834, 1139))
hexagon = picture(12, "oltiburchak-markazi", (148, 315, 283, 453))
triangle = picture(12, "uchburchak-markazi", (495, 329, 652, 457))
shapes = picture(12, "markaziy-simmetriya-shakllari", (125, 700, 794, 839))
plate = picture(13, "naqshli-likopcha", (672, 377, 826, 529))
rapport_quote = "Har bir naqshda rapport necha marta takrorlangan?"
centre_quote = "bu shakl markaziy simmetriyaga ega bo‘ladi."
lesson(
    "Markaziy simmetriya",
    figures=[flower, ornaments, sectors, point, hexagon, triangle, shapes, plate],
    cards=[
        card("Takrorlanuvchi naqsh", "Naqshning takrorlanuvchi qismi rapport deyiladi. Doiradagi bir naqsh burilganda keyingisining o‘rniga tushishi mumkin.",
             11, "Ornamentdagi rasmning takrorlanuvchi qismi rapport deb ataladi.",
             figs=[flower["id"], sectors["id"], plate["id"]]),
        card("Markazning qarama-qarshi tomoni",
             "$A$ va $A_1$ bir chiziqda joylashadi. Markaz $O$ ularning o‘rtasida. Shaklning har bir nuqtasi uchun uning aksi ham shu shaklda bo‘lsa, markaziy simmetriya bor.",
             12, centre_quote, figs=[point["id"], hexagon["id"], triangle["id"]]),
    ],
    examples=[
        ex("Sektorning yuzi", "Doiraning 12 ta teng sektoridan bittasining yuzi 220 cm². Shu doira 5 ta teng sektorga bo‘linsa, bittasining yuzi qancha?",
           [r"Doira yuzi $12\times220=2640$ cm².", r"Yangi sektor yuzi $2640\div5=528$ cm²."],
           "528 cm²", 13, "Agar bu doira 5 ta teng sektorga bo‘linsa"),
    ],
    qs=[
        ch("Rasmdagi birinchi uch naqshning katta qismlarini sanang. Oxirgi naqshda aylana bo‘ylab tizilgan sariq dog‘larni sanang. Nechtadan chiqadi?",
           ["4, 3, 4, 24", "4, 4, 4, 24", "4, 3, 4, 20"],
           ["Birinchi naqshdagi keng yashil qismlar 4 ta. Ikkinchida to‘q sariq yaproqlar 3 ta.",
            "Uchinchida tashqi to‘q sariq romblar 4 ta. Oxirgida sariq dog‘lar 24 ta."],
           11, rapport_quote, fig=ornaments["id"]),
        ch("Qaysi shakl belgilangan markaziga nisbatan markaziy simmetriyaga ega emas?",
           ["Binafsha trapetsiya", "Ko‘k kvadrat", "Sariq parallelogramm"],
           ["Trapetsiyaning pastki asosi yuqoridagidan uzun. Markazdan qarama-qarshi o‘tganda pastki burchaklardan biri shakl tashqarisiga tushadi."],
           12, "Bu rasmdagi qaysi shakl markaziy simmetriyaga ega emas?", fig=shapes["id"]),
        ch("Chizmadagi $O$ nuqta $A$ va $A_1$ kesmasining qayerida joylashgan?",
           ["O‘rtasida", "$A$ ga yaqinroq", "$A_1$ ga yaqinroq"],
           ["Kesmadagi bir xil belgilar $AO$ va $OA_1$ uzunliklari teng ekanini ko‘rsatadi."],
           11, "simmetriya markaziga nisbatan A nuqtaga simmetrik nuqta deb ataladi.", fig=point["id"]),
        num(r"$800-(90x+173)=357$. $x$ ni toping.", "3",
            [r"$90x+173=800-357=443$.", r"$90x=270$, $x=270\div90=3$."], 13, "Tenglamalarni yeching."),
        num(r"$2400\div(y\div150)-80=520$. $y$ ni toping.", "600",
            [r"$2400\div(y\div150)=600$.", r"$y\div150=2400\div600=4$. $y=4\times150=600$."],
            13, "Tenglamalarni yeching."),
        num(r"$x$ eng katta to‘rt xonali son, $y$ eng kichik besh xonali son. $76990-x\div11+y\div(2419-2\times17\times71)$ ni hisoblang.",
            "78081", [r"$x=9999$, $y=10000$. $9999\div11=909$.",
                      r"$2\times17\times71=2414$. Qavs $2419-2414=5$. $10000\div5=2000$.",
                      "$76990-909+2000=78081$."],
            13, "ushbu ifodaning qiymatini toping"),
        num("5 ga 5 katakli kvadratning o‘rtasidagi bir katak qirqildi. Qolgan shakl yuzi teng ikki qismga bo‘lindi. Har qism nechta katak?", "12",
            [r"Qolgan shakl $5\times5-1=24$ katak. $24\div2=12$."],
            13, "Uning markazidagi katakcha qirqib olingan."),
        num("Likopchaning bir sektoriga naqsh o‘ylash uchun 4 soat 24 daqiqa ketdi. Boshqa har bir sektorga nusxa olish 25 daqiqa, har bir sektorni bo‘yash 45 daqiqa. Likopchaga jami necha daqiqa ketdi?",
            "589", [r"Naqshda 5 ta teng sektor bor. Dastlabki ish $4\times60+24=264$ daqiqa.",
                    r"4 nusxa uchun $4\times25=100$ daqiqa, bo‘yash uchun $5\times45=225$ daqiqa. Jami 589 daqiqa."],
            13, "Bitta sektorni bo‘yashga 45 min ketsa", fig=plate["id"]),
        num("Doira 12 ta teng sektorga bo‘lingan. Bitta sektorning yuzi 220 cm². Butun doiraning yuzi necha kvadrat santimetr?",
            "2640", [r"$12\times220=2640$ cm²."], 13, "Bitta sektorning yuzi 220 cm2."),
    ],
)

romanesco = picture(14, "tabiatdagi-fraktal", (485, 103, 810, 324))
spiral = picture(14, "spiral-naqsh", (531, 358, 797, 550))
fractal_code = picture(14, "fraktal-kodi", (120, 594, 738, 794))
rotations = picture(14, "burilgan-shakllar", (96, 927, 793, 1107))
sierpinski = picture(15, "serpinskiy-uchburchaklari", (133, 239, 827, 410))
table = picture(15, "uchburchaklar-jadvali", (133, 487, 829, 644))
four_patterns = picture(15, "tortta-naqsh", (125, 955, 821, 1122))
tree = picture(16, "pifagor-daraxti", (66, 884, 773, 1122))
lesson(
    "Masalalar yechish: ajoyib simmetriya",
    figures=[romanesco, spiral, fractal_code, rotations, sierpinski, table, four_patterns, tree],
    cards=[
        card("Takrorlanuvchi kichik shakllar",
             "Fraktalda kichik qismlar butun shaklga o‘xshaydi. Serpinskiy uchburchagida har qadamda bo‘yalgan uchburchakning o‘rtasi kesib olinadi.",
             15, "har bir bo‘yalgan uchburchakning markazidagi uchburchak kesib olinadi.",
             figs=[romanesco["id"], spiral["id"], sierpinski["id"]]),
        card("Shoxlanish", "Pifagor daraxtida har novda uchidan ikki yangi novda chiqadi. Keyingi novdalar oldingilaridan ikki marta qisqa.",
             16, "uzunligi 2 katak bo‘lgan 2 tadan novda chiqaring.", fig=tree["id"]),
    ],
    examples=[
        ex("Ochiq dars guruhlari", "Dastlab 6 ta guruhga 5 nafardan o‘quvchi bo‘linishi kerak edi. Ikki o‘quvchi kelmadi. Qolganlari 7 ta teng guruhga bo‘lindi. Har guruhda necha o‘quvchi bor?",
           [r"Dastlab $6\times5=30$ o‘quvchi edi. $30-2=28$ o‘quvchi keldi.",
            r"$28\div7=4$."], "4 o‘quvchi", 15, "har bir guruhda necha nafardan o‘quvchi bo‘lgan?"),
    ],
    qs=[
        ch("Kodni yeching. 61 785 ga mos harfni A deb o‘qing. Sonlar qatoriga mos harflar bilan qaysi so‘z chiqadi?",
           ["FRAKTAL", "FRATKAL", "FRAKTLA"],
           [r"$26901\div7=3843$ F, $229665-187354=42311$ R, $43556+18229=61785$ A.",
            r"$46020\div5=9204$ K, $342\times78=26676$ T, $45676+23099=68775$ L.",
            "Qatordagi 61 785 ikki marta uchraydi. So‘z FRAKTAL."],
           14, "naqsh yaratish usulining nomini toping.", fig=fractal_code["id"]),
        ch("Rasmdagi shakl bir xil yo‘nalishda burilib boryapti. To‘rtinchisining turtib chiqqan qismi qayerda bo‘ladi?",
           ["Chapda", "Yuqorida", "O‘ngda"],
           ["Birinchi shaklda tepada. Keyin o‘ngda, so‘ng pastda. Navbatdagi burilishda chapda bo‘ladi."],
           14, "Shakllardagi qonuniyatni aniqlab", fig=rotations["id"]),
        num("Jadvalga qarang. Oltinchi rasmda nechta bo‘yalgan uchburchak hosil bo‘ladi?", "243",
            [r"Har qadamda oldingi har bir uchburchakdan 3 ta kichik bo‘yalgan uchburchak qoladi.",
             r"$81\times3=243$."], 15, "Oltinchi rasmda nechta bo‘yalgan uchburchak hosil bo‘ladi?", fig=table["id"]),
        num("Birinchi naqsh ostidagi ifodaning qiymatini toping.", "390",
            [r"$554+226=780$. $780\div2=390$."], 15, "Uning tagidagi ifoda boshqa ifodalardan nimasi bilan farq qiladi?",
            fig=four_patterns["id"]),
        ch("Qaysi ifodada qavs ichidagi yig‘indi keyin ko‘paytiriladi?",
           ["To‘rtinchi naqsh ostidagi", "Birinchi naqsh ostidagi", "Ikkinchi naqsh ostidagi"],
           [r"To‘rtinchi ifoda $(82+182)\times2$. Qavs ichida yig‘indi, keyin ko‘paytirish."],
           15, "Uning tagidagi ifoda boshqa ifodalardan nimasi bilan farq qiladi?", fig=four_patterns["id"]),
        num(r"$a=48$ bo‘lsa, $120-a\div4$ ni toping.", "108",
            [r"Avval $48\div4=12$. Keyin $120-12=108$."], 16, "harfiy ifodaning qiymatini toping."),
        num("65 ta kartochka to‘rt xil rangda. Kamida nechta kartochka albatta bir xil rangda bo‘ladi?", "17",
            [r"Har rangdan 16 tadan bo‘lsa, jami $16\times4=64$ ta bo‘ladi.",
             "65-kartochka mavjud to‘rt rangdan biriga tegishli. Shu rangdan kamida 17 ta bo‘ladi."],
            16, "Nechta bir xil rangli"),
        ch(r"$18054\div6-24048\div8$, $3\times343\div(980\div4\div5)$ va $24650\div17\div50-17$ ifodalarning qiymatini tartib bilan toping.",
           ["3, 21, 12", "4, 21, 12", "3, 12, 21"],
           [r"$18054\div6-24048\div8=3009-3006=3$.",
            r"$3\times343\div(980\div4\div5)=1029\div49=21$.",
            r"$24650\div17\div50-17=1450\div50-17=12$."],
           16, "Olingan qiymatlar to‘plamini yozing."),
    ],
)

raise SystemExit(finish())
