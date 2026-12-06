"""Matematika 4-sinf, 3-qism. 91–93-mavzular, PDF 64–72."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 10, "Aralash kasrlarni qo‘shish va ayirish",
      "grade4/g4p3-ch10-aralash-kasrlarni-qoshish-va-ayirish.json", first=21)

stethoscope = picture(64, "stetoskop", (487, 103, 811, 287))
pills = picture(64, "dori-ulushlari", (128, 393, 740, 558))
tile_operations = picture(64, "shakllar-bilan-amallar", (93, 688, 784, 1138))
mixed_quote = "Aralash kasrlarni qo‘shish uchun ularning butun qismini alohida"
tiles_quote = "Shakllar ustidagi amallarni ko‘rib chiqing"
eq_quote = "Tenglamalarni yeching."
lesson(
    "Aralash kasrlarni qo‘shish va ayirish",
    figures=[stethoscope, pills, tile_operations],
    cards=[
        card("Butun va kasr qismlar",
             "Aralash kasrlarni qo‘shishda avval butun qismlarni qo‘shing. Keyin bir xil maxrajli kasr qismlarni qo‘shing.",
             65, mixed_quote, fig=tile_operations["id"]),
        card("Aralash kasrlarni ayirish",
             r"Butun qismlarni ayiring. Kasr qismlarni ham ayiring. Masalan, $6\frac59-2\frac39=4\frac29$.",
             64, tiles_quote, fig=stethoscope["id"]),
    ],
    examples=[
        ex("Tez yordam yo‘li",
           "Mashina avval 2 600 m yo‘lni 1 300 m/min tezlikda yurdi. Tezligini 200 m/min ga oshirib, yana 13 500 m yurdi. Yo‘l necha daqiqa davom etdi?",
           [r"Avval $2600\div1300=2$ daqiqa yurdi.", r"Keyingi tezlik $1300+200=1500$ m/min.",
            r"Keyin $13500\div1500=9$ daqiqa yurdi. Jami $2+9=11$ daqiqa."],
           "11 daqiqa", 66, "Tez yordam mashinasi chaqiruv bo‘yicha ketyapti."),
    ],
    qs=[
        num("Rasmda tabletkaning har bir bo‘lagi uning choragi. Ikki guruhdagi butun tabletkalar va bo‘laklarni qo‘shing. Nechta tabletka chiqadi?",
            "9 3/4", ["Chapda 4 ta butun va 2 ta chorak bor. O‘ngda 5 ta butun va 1 ta chorak bor.",
                      r"$4\frac24+5\frac14=9\frac34$."], 64,
            "Rasmda necha dona dori borligini sanang", fig=pills["id"]),
        ch(r"$3\frac27+1\frac37$ yig‘indisini tanlang.",
           [r"$4\frac57$", r"$4\frac5{14}$", r"$3\frac57$"],
           [r"Butun qismlar $3+1=4$.", r"Kasr qismlar $\frac27+\frac37=\frac57$. Yig‘indi $4\frac57$."],
           65, "Hisoblang. q + A"),
        num(r"$6\frac28+\frac58=?$", "6 7/8",
            [r"Butun qism 6. Kasr qismlarni qo‘shing.", r"$6+\frac{2+5}{8}=6\frac78$."],
            65, "Hisoblang. q + A"),
        num(r"$5\frac9{12}-\frac5{12}=?$", "5 4/12",
            [r"Butun qism 5. Kasr qismlarni ayiring.", r"$5+\frac{9-5}{12}=5\frac4{12}$."],
            65, "4. Hisoblang."),
        num(r"$6\frac7{16}-1\frac4{16}=?$", "5 3/16",
            [r"Butun qismlar $6-1=5$.", r"Kasr qismlar $\frac{7-4}{16}=\frac3{16}$. Natija $5\frac3{16}$."],
            65, "4. Hisoblang."),
        num(r"$(x+2\frac25)-4\frac15=1\frac35$. $x$ ni toping.", "3 2/5",
            [r"$x+2\frac25=1\frac35+4\frac15=5\frac45$.", r"$x=5\frac45-2\frac25=3\frac25$."],
            65, eq_quote),
        num(r"$7\frac8{15}-(y-1\frac3{15})=5\frac7{15}$. $y$ ni toping.", "3 4/15",
            [r"$y-1\frac3{15}=7\frac8{15}-5\frac7{15}=2\frac1{15}$.",
             r"$y=2\frac1{15}+1\frac3{15}=3\frac4{15}$."], 65, eq_quote),
        ch("Har palataga 3 kishidan joylashsa, 5 kishi ortib qoladi. Har palataga 4 kishidan joylashsa, 2 palata bo‘sh qoladi. Nechta palata va bemor bor?",
           ["13 palata va 44 bemor", "11 palata va 38 bemor", "7 palata va 26 bemor"],
           [r"Palatalar soni $p$ bo‘lsin. Bemorlar soni $3p+5$ yoki $4(p-2)$.",
            r"$3p+5=4p-8$, demak $p=13$. Bemorlar $3\times13+5=44$ ta."],
           66, "Shifoxonada nechta palata va nechta bemor bor?"),
        num(r"$(5\frac1{18}+3\frac9{18}-4\frac7{18})+(9\frac8{18}-6\frac3{18})=?$", "7 8/18",
            [r"Birinchi qavs $4\frac3{18}$, ikkinchisi $3\frac5{18}$.",
             r"$4\frac3{18}+3\frac5{18}=7\frac8{18}$."], 66, "9. Hisoblang."),
    ],
)

library = picture(67, "kutubxona", (495, 102, 820, 285))
paper = picture(67, "qogoz-uyumlari", (480, 343, 797, 524))
carry_tiles = picture(67, "butun-ajratish", (147, 661, 803, 973))
reading = picture(69, "kitob-sanalari", (160, 192, 787, 415))
date_quote = "Berilgan sana Topshirilgan sana"
lesson(
    "Aralash kasrlarni qo‘shish: kutubxonachi",
    figures=[library, paper, carry_tiles, reading],
    cards=[
        card("Noto‘g‘ri kasrdan butun ajrating",
             r"$\frac56+\frac36=\frac86$. Oltita oltidan bir ulush bitta butun bo‘ladi. Natija $1\frac26$.",
             67, "Agar ikkita oddiy kasrni qo‘shishda noto‘g‘ri kasr hosil bo‘lsa", fig=carry_tiles["id"]),
        card("Butunni yig‘indiga qo‘shing",
             r"$\frac{11}{7}$ dan $1\frac47$ ni hosil qiling. Ajralgan 1 ni butun qismlar yig‘indisiga qo‘shing.",
             68, "uning butun qismini ajratib, butun qismlar yig‘indisiga qo‘shib qoyiladi.", fig=library["id"]),
    ],
    examples=[
        ex("Kutubxona xonasining perimetri",
           r"Xonaning uzunligi $5\frac5{10}$ m, eni $7\frac4{10}$ m. Xonaning perimetri qancha?",
           [r"Bir uzun tomon va bir enning yig‘indisi $12\frac9{10}$ m.",
            r"Ikki juft tomon $12\frac9{10}+12\frac9{10}=24+\frac{18}{10}=25\frac8{10}$ m."],
           r"$25\frac8{10}$ m", 68, "xonaning perimetrini toping."),
    ],
    qs=[
        ch("Rasmda chapda bir butun qog‘oz uyumi bor. O‘ngdagi ikki uyumning har biri butunning to‘rtdan uchiga teng. Qaysi tomonda ko‘p qog‘oz bor?",
           ["O‘ngda", "Chapda", "Ikkalasida teng"],
           [r"O‘ngda $\frac34+\frac34=\frac64$ uyum.", r"$\frac64$ bir butundan katta."],
           67, "Qaysi holatda qog‘oz ko‘proq bo‘ladi", fig=paper["id"]),
        num(r"$\frac9{13}+\frac7{13}=?$", "1 3/13",
            [r"Suratlarni qo‘shing. $\frac{9+7}{13}=\frac{16}{13}$.",
             r"$\frac{16}{13}=\frac{13}{13}+\frac3{13}=1\frac3{13}$."], 68, "3. Hisoblang."),
        num(r"$3\frac34+1\frac14=?$", "5",
            [r"Butun qismlar $3+1=4$. Kasr qismlar $\frac34+\frac14=1$.", "$4+1=5$."], 68, "3. Hisoblang."),
        num(r"$6\frac{12}{15}+1\frac9{15}=?$", "8 6/15",
            [r"Butun qismlar $6+1=7$. Kasr qismlar $\frac{21}{15}=1\frac6{15}$.",
             r"$7+1\frac6{15}=8\frac6{15}$."], 68, "3. Hisoblang."),
        num(r"Ertak kitobi $\frac8{10}$ kg. Ensiklopediya undan $\frac1{10}$ kg yengil. Ikkala kitob birga necha kilogramm?",
            "1 5/10", [r"Ensiklopediya $\frac{8-1}{10}=\frac7{10}$ kg.",
                       r"Jami $\frac8{10}+\frac7{10}=\frac{15}{10}=1\frac5{10}$ kg."],
            68, "Bu ikki kitobning birgalikdagi massasi qanday?"),
        ch("Jadvalga qarang. Kim kitobni eng ko‘p vaqt o‘qidi? Kim eng tez tugatdi?",
           ["Sardor va Aziza", "Madina va Jasur", "Aziza va Sardor"],
           ["Jasur 11 kun, Madina 13 kun, Aziza 7 kun va Sardor 28 kun o‘qigan.",
            "Eng uzoq vaqt Sardorniki. Eng qisqa vaqt Azizaga tegishli."], 69, date_quote, fig=reading["id"]),
        ch("Jasur birinchi kuni kitobning yarmini o‘qidi. Ikkinchi kuni qolgan betlarning uchdan birini, uchinchi kuni ilk ikki kunda o‘qiganining yarmini o‘qidi. Kitobni tugatdimi?",
           ["Ha, butun kitobni tugatdi.", "Yo‘q, kitobning oltidan biri qoldi.", "Yo‘q, kitobning uchdan biri qoldi."],
           [r"Ikkinchi kuni $\frac12\div3=\frac16$. Ikki kunda $\frac12+\frac16=\frac23$.",
            r"Uchinchi kuni $\frac23\div2=\frac13$. Hammasi $\frac23+\frac13=1$."],
           69, "Jasur kitobni 3 kunda o‘qib chiqishi kerak."),
        num("Sardor bir soatda 18 betdan 2 bet kam o‘qiydi. 144 betni necha soatda o‘qiydi?", "9",
            [r"Bir soatda $18-2=16$ bet o‘qiydi.", r"$144\div16=9$ soat."],
            69, "Jasur bir soatda 18 bet, Sardor esa undan 2 bet kam o‘qiydi."),
    ],
)

farmer = picture(70, "fermer", (488, 101, 809, 282))
farm_chains = picture(70, "aralash-kasr-zanjirlari", (121, 384, 781, 541))
farm_word = picture(70, "fermer-kodi", (147, 925, 650, 1077))
cubes = picture(71, "kub-korinishlari", (123, 901, 789, 1090))
fences = picture(72, "maydon-bolinishlari", (153, 484, 705, 623))
bird = picture(72, "qush-uyasi-kodi", (183, 775, 408, 961))
harvester = picture(72, "kombaynchi-kodi", (465, 775, 691, 962))
farm_cipher_quote = "Sonlarni kamayish tartibida yozing."
table_cipher_quote = "Mos harflarni ko‘chirib yozing. Qanday so‘zlar hosil bo‘ldi?"
lesson(
    "Aralash kasrlarni qo‘shish: fermer",
    figures=[farmer, farm_chains, farm_word, cubes, fences, bird, harvester],
    cards=[
        card("Zanjir bo‘ylab hisoblang", "Chapdan boshlang. Har safar topgan yig‘indingizga keyingi kasrni qo‘shing.",
             70, "Zanjir bo‘ylab hisoblang.", fig=farm_chains["id"]),
        card("Bir xil miqdorni qo‘shish", "Kombaynchi har soatda bir xil yuzni haydaydi. Besh soat uchun bir soatlik yuzni besh marta qo‘shing.",
             71, "Ko‘p martalik qo‘shish yordamida yig‘indini toping.", figs=[farmer["id"], cubes["id"]]),
    ],
    examples=[
        ex("Sigirlar bergan sut",
           r"Birinchi sigir $13\frac6{10}$ litr sut berdi. Ikkinchisi undan $2\frac8{10}$ litr ko‘p berdi. Hammasi necha litr?",
           [r"Ikkinchisi $13\frac6{10}+2\frac8{10}=16\frac4{10}$ litr berdi.",
            r"Jami $13\frac6{10}+16\frac4{10}=29+\frac{10}{10}=30$ litr."],
           "30 litr", 71, "Bu ikki sigir jami qancha sut bergan?"),
    ],
    qs=[
        num("Yuqoridagi zanjirni boshidan oxirigacha hisoblang.", "3 3/12",
            [r"Butun qism 1. Suratlar yig‘indisi $3+7+2+4+6+5=27$.",
             r"$1+\frac{27}{12}=1+2\frac3{12}=3\frac3{12}$."],
            70, "Zanjir bo‘ylab hisoblang.", fig=farm_chains["id"]),
        num("Pastdagi zanjirda birinchi oltita doiradagi sonlarni qo‘shing.", "8 1/2",
            [r"Uchinchi doiradagi $1\frac52$ soni $3\frac12$ ga teng.",
             r"$1+\frac12+3\frac12+\frac12+2\frac12+\frac12=8\frac12$."],
            70, "Zanjir bo‘ylab hisoblang.", fig=farm_chains["id"]),
        ch(r"$3\frac18$ ning 8 maxrajli noto‘g‘ri kasrini tanlang.",
           [r"$\frac{25}{8}$", r"$\frac48$", r"$\frac{24}{8}$"],
           [r"3 butun $\frac{24}{8}$ ga teng.", r"$\frac{24}{8}+\frac18=\frac{25}{8}$."],
           70, "sonlarni 8 maxrajli noto‘g‘ri kasrlar ko‘rinishida yozing."),
        ch("Hisoblang. Yig‘indilarni kattasidan kichigiga tartiblang. Mos harflardan qaysi so‘z chiqadi?",
           ["FERMER", "FEMRER", "FERREM"],
           [r"Kamayish tartibi: $39\frac27$ F, $32\frac67$ E, $30\frac17$ R.",
            r"Keyin $18\frac47$ M, $12\frac67$ E, $5$ R. So‘z FERMER."],
           70, farm_cipher_quote, fig=farm_word["id"]),
        num(r"Sigir bir kunda $19\frac3{10}$ kg pichan yeydi. Unga uch kunda necha kilogramm pichan kerak?",
            "57 9/10", [r"Butun qismlar $19+19+19=57$.", r"Kasr qismlar $\frac3{10}+\frac3{10}+\frac3{10}=\frac9{10}$."],
            71, "Bu sigirga uch kunga qancha pichan kerak bo‘ladi?"),
        num("Kichik kubning tomoni 2 cm. Bitta kubning hajmi necha kub santimetr?",
            "8", [r"Hajmni topish uchun uch o‘lchamni ko‘paytiring.", r"$2\times2\times2=8$ cm³."],
            71, "Agar bitta kubning tomoni 2 cm bo‘lsa, uning hajmini toping.", fig=cubes["id"]),
        ch("Maydonning gorizontal tomoni 129 m, tik tomoni 80 m. Qaysi variantda to‘rtta bo‘lakning ichki devorlari eng qisqa?",
           ["III", "II", "I"],
           [r"I uchun $3\times129=387$ m. II uchun $3\times80=240$ m.",
            "III uchun $129+80=209$ m. Bu eng qisqa uzunlik."],
           72, "devori eng arzonga tushadigan maydonchani tanlang", fig=fences["id"]),
        ch("Yettidan ulushlar berilgan jadvalda harflar o‘rnidagi yig‘indilarni toping. Ularni kamayish tartibida yozing. Qaysi so‘zlar chiqadi?",
           ["QUSH UYASI", "QUSH ASUYI", "UYASI QUSH"],
           [r"$5\frac27$ Q, $3\frac67$ U, $3\frac57$ SH, $3\frac17$ U.",
            r"$2\frac57$ Y, $2$ A, $1\frac47$ S, $\frac37$ I. QUSH UYASI."],
           72, table_cipher_quote, fig=bird["id"]),
        ch("To‘qqizdan ulushlar berilgan jadvalni to‘ldiring. Harflarga mos qiymatlarni kamayish tartibida yozing. Qaysi so‘z chiqadi?",
           ["KOMBAYNCHI", "KOMBYANCHI", "KOMBAYCHIN"],
           [r"Satr boshi I $\frac89$, ustun boshi CH $1\frac39$.",
            r"Kamayish tartibi: $7$ K, $6\frac19$ O, $5\frac39$ M, $4\frac59$ B, $2\frac89$ A.",
            r"Keyin $2\frac29$ Y, $1\frac49$ N, $1\frac39$ CH, $\frac89$ I. KOMBAYNCHI."],
           72, table_cipher_quote, fig=harvester["id"]),
        num(r"Qopda 48 kg don bor. Avval donning $\frac3{16}$ qismini, keyin dastlabki donning $\frac58$ qismini olishdi. Necha kilogramm don qoldi?",
            "9", [r"Avval $48\div16\times3=9$ kg olindi. Keyin $48\div8\times5=30$ kg olindi.",
                  "$48-9-30=9$ kg qoldi."], 72, "Qopda necha kilogramm"),
    ],
)

raise SystemExit(finish())
