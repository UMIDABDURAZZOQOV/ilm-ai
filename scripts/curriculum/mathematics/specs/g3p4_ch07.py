"""Matematika 3-sinf, 4-qism. 132–135-mavzular, PDF 70–81."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def pictures(*regions):
    result = []
    for page, name, pixels in regions:
        box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
        result.append(pic(f"matematika-3-p4/p{page:03d}-{name}.webp", page, box, raw=True))
    return result


start("math-uz-g3-p4", 7, "Qismto‘plam, kesishma va birlashma", "grade3/g3p4-ch07-toplam-amallari.json", first=23)
figures = pictures(
    (70, "ikki-qismtoplam", (129, 983, 765, 1123)),
    (71, "qismtoplamlar-juftligi", (130, 189, 819, 465)),
    (71, "sinf-oquvchilari-diagrammasi", (620, 917, 827, 1128)),
)
sets, pairs, class_chart = [f["id"] for f in figures]
subset = "Qaysi to‘plam boshqasining qismto‘plami bo‘ladi?"
lesson("Qismto‘plam", figures=figures,
       cards=[
           card("Kichik guruh", "Kichik guruhning hamma elementi katta guruhda bo‘lsa, u qismto‘plam bo‘ladi.",
                70, "to‘plamning qismto‘plami deb ataladi.", fig=sets),
           card("Ichki chegara", "Ichki shakl qismto‘plamni ko‘rsatadi. Undagi sonlar tashqi to‘plamga ham kiradi.",
                70, "to‘plamni o‘z ichiga oladi", fig=sets),
       ],
       examples=[
           ex("Sinfdagi yulduzchalar", "Diagrammada 16 o‘g‘il va 15 qiz bor. O‘g‘illar 3 tadan, qizlar 4 tadan yulduzcha oldi. Jami nechta?",
              [r"O‘g‘illar $16\times3=48$ ta oldi.", r"Qizlar $15\times4=60$ ta oldi. Jami $48+60=108$."],
              "108 ta", 71, "Sinfimiz o‘quvchilari jami nechta yulduzcha olishdi?", fig=class_chart),
       ],
       qs=[
           num("Bir qatorda 6 nafar bola turibdi. Ulardan 3 nafari qiz. O‘g‘il bolalar qismto‘plamida nechta bola bor?", 3,
               r"$6-3=3$. Qolgan 3 nafari o‘g‘il bola.", 70, "Barcha qizlar to‘plamini sanab o‘ting."),
           ch("Chapdagi ichki C to‘plamida qaysi sonlar bor?", ["10, 20, 30", "5, 15, 25", "20, 25, 30"],
              "C chegarasi ichida 10, 20 va 30 bor.", 70, subset, fig=sets),
           num("O‘ngdagi D qismto‘plamiga nechta son kirgan?", 4,
               "100, 200, 300 va 400 ichki chegarada.", 70, subset, fig=sets),
           ch("2, 4, 8 va 16 sonlari qaysi to‘plamga kiradi?", ["32 ning bo‘luvchilari", "9 ga karrali sonlar", "Uch xonali yaxlit sonlar"],
              "32 soni 2, 4, 8 va 16 ning har biriga qoldiqsiz bo‘linadi.",
              71, "har bir qismto‘plam uchun o‘ng tomonda uning o‘z to‘plamini tanlang.", fig=pairs),
           num("Tomonlari butun santimetrda bo‘lgan to‘g‘ri to‘rtburchakning perimetri 8 cm. Eng katta yuzi necha kvadrat santimetr?", 4,
               [r"Qo‘shni tomonlar yig‘indisi 4 cm. Ular 1 va 3 yoki 2 va 2.", r"$1\times3=3$, $2\times2=4$."],
               72, "Qaysi to‘g‘ri to‘rtburchakning yuzi eng katta?"),
           num("Sinfda 1 nafardan ko‘p, 50 nafardan kam o‘quvchi bor. Ular 1, 2, 3 va hokazo uzunlikdagi qatorlarga ham, kvadratga ham to‘liq joylashadi. Nechta o‘quvchi bor?", 36,
               ["Bir necha qatorning yig‘indilari 3, 6, 10, 15, 21, 28, 36 va 45.",
                r"Shulardan faqat $36=6\times6$ kvadrat bo‘ladi."],
               72, "sinfda necha nafar o‘quvchi bor?"),
           num("15 dan 49 gacha nechta yaxlit o‘nlik bor?", 3, "20, 30 va 40. Jami 3 ta.",
               72, "yaxlit sonlar qismto‘plamini"),
       ])

figures = pictures(
    (73, "jamoaviy-oyin", (509, 112, 837, 301)),
    (73, "ikki-rang-kesishmasi", (537, 330, 828, 476)),
    (73, "yashil-shakllar-kesishmasi", (325, 642, 672, 787)),
    (74, "uch-kesishma-chizmasi", (46, 182, 751, 401)),
    (74, "ikki-ifoda-toplami", (75, 651, 772, 858)),
    (74, "besh-sport-topi", (47, 967, 765, 1124)),
    (75, "sakson-tort-kmh-jadvali", (113, 484, 819, 570)),
)
photo, colors, shapes, diagrams, expressions, balls, travel = [f["id"] for f in figures]
lesson("To‘plamlar kesishmasi", figures=figures,
       cards=[
           card("Umumiy qism", "Ikkala to‘plamga tegishli elementlar kesishmada turadi. Kesishma ∩ belgisi bilan yoziladi.",
                73, "To‘plamlarning umumiy qismi to‘plamlar kesishmasi deb ataladi.", figs=[colors, shapes, photo]),
           card("Bo‘sh kesishma", "To‘plamlarda umumiy element bo‘lmasa, kesishma bo‘sh bo‘ladi.",
                74, "ularning kesishmasi bo‘sh to‘plam boladi.", fig=diagrams),
       ],
       examples=[
           ex("Tomoshabinlar farqi", "Basketbolga 2 894 kishi keldi. Futbolga bundan 7 856 kishi ko‘p, voleybolga esa 1 708 kishi kam keldi. Futbolga voleyboldan nechta ko‘p kishi keldi?",
              [r"Futbolga $2894+7856=10750$ kishi.", r"Voleybolga $2894-1708=1186$ kishi. Farq $10750-1186=9564$."],
              "9 564 kishi", 75, "Futbol musobaqasiga voleybol musobaqasiga qaraganda qancha ko‘p tomoshabin yig‘ilgan?"),
       ],
       qs=[
           ch("Aziza qizil, Madina sariq bo‘r ishlatdi. Ikki rang ustma-ust tushgan joyda qanday rang hosil bo‘ldi?",
              ["Zarg‘aldoq", "Qizil", "Sariq"],
              "Qizil va sariq bo‘r ustma-ust tushgan qism zarg‘aldoq bo‘ldi.",
              73, "Rasmlarning umumiy sohasida qanday rang hosil bo‘ladi?"),
           num("Basketbol, golf, kyorling, yakkalik tennis, futbol va xokkey orasida ham jamoada, ham to‘p bilan o‘ynaladigan o‘yinlar nechta?",
               2, "Basketbol va futbol ikkala shartga ham mos.",
               73, "basketbol, golf, kyorling, yakkalik tennis, futbol, xokkey."),
           ch("Qaysi yaxlit ikki xonali sonlar 6 ga ham qoldiqsiz bo‘linadi?",
              ["30, 60, 90", "20, 40, 60", "12, 18, 24"], "30, 60 va 90 ham 10 ga, ham 6 ga bo‘linadi.",
              73, "Ularning kesishmasini yozing."),
           ch("Ikki to‘plamdagi ifodalarni hisoblang. Ikkalasida ham uchraydigan sonlar qaysilar?",
              ["56 va 375", "265 va 272", "489 va 482"],
              ["A ning qiymatlari 375, 489, 265, 56 va 1 800.", "B ning qiymatlari 375, 482, 272, 56 va 2 720."],
              74, "Ushbu ifodalarning qiymatlaridan A va В to‘plamlarni tuzing.", fig=expressions),
           ch("To‘plar ostidagi aralash harflarni tartibga keltiring. Chapdan o‘ngga qaysi sport nomlari chiqadi?",
              ["Voleybol, bouling, tennis, basketbol, futbol",
               "Voleybol, tennis, bouling, basketbol, futbol",
               "Basketbol, bouling, tennis, voleybol, futbol"],
              ["YOVLEBLO — VOLEYBOL, NGIBULO — BOULING, NISTEN — TENNIS.",
               "KASBOLTEB — BASKETBOL, ULOTBF — FUTBOL."],
              74, "YOVLEBLO 260 <...< 280 NGIBULO", fig=balls),
           num("Jadvaldagi tezlik va vaqtga qarang. Masofa necha kilometr?", 420,
               r"$84\times5=420$ km.", 75, "Masalani jadval yordamida yeching.", fig=travel),
           num("12 ta quyi sinfdan 7 nafardan, ikki baravar ko‘p yuqori sinfdan 5 nafardan o‘quvchi keldi. Jami nechta?",
               204, r"$12\times7+24\times5=84+120=204$.", 75, "bu musobaqalarda necha nafar o‘quvchi ishtirok etgan?"),
           ch("A to‘plamda 12, 15, 23, 24, 28, 44, 48, 52, 58, 60, 62 bor. B da 1, 3, 4, 12, 15, 20, 24, 40, 48, 60, 75 bor. Umumiy sonlarni tanlang.",
              ["12, 15, 24, 48, 60", "12, 15, 20, 48, 60", "12, 15, 23, 24, 60"],
              "Faqat ikkala ro‘yxatda ham uchragan sonlarni oling.",
              75, "С = A n В to‘plamni yozing."),
       ])

figures = pictures(
    (76, "musobaqa-starti", (480, 114, 816, 306)),
    (76, "shakllar-birlashmasi", (295, 797, 643, 945)),
    (77, "uch-birlashma-diagrammasi", (152, 358, 807, 544)),
    (78, "tengliklardagi-kataklar", (127, 220, 763, 314)),
    (78, "bronza-kumush-oltin", (147, 391, 785, 663)),
    (78, "sovrin-kodi", (126, 880, 728, 975)),
)
photo, shapes, diagrams, equations, medals, prize = [f["id"] for f in figures]
lesson("To‘plamlar birlashmasi", figures=figures,
       cards=[
           card("Ikkala to‘plamni birlashtiring", "Ikkala to‘plamdagi barcha elementlarni oling. Umumiy elementni bir marta yozing.",
                76, "to‘plamlar birlashmasini hosil qiladi.", figs=[shapes, diagrams, photo]),
           card("Umumiy qatnashchilar", "Har ikki tanlovdagi odamlarni qo‘shing. Ikkalasiga qatnashganlarni bir marta ayiring.",
                77, "8 kishi bir vaqtda ikkita musobaqada ishtirok etishi"),
       ],
       examples=[
           ex("Ikki tanlov", "Musiqa tanlovida 10, kitobxonlikda 17 kishi bor. Ularning 8 nafari ikkala tanlovda. Zalda jami necha kishi?",
              [r"$10+17=27$ deb qo‘shilganda, 8 kishi ikki marta sanaladi.", r"$27-8=19$."],
              "19 kishi", 77, "majlislar zalida necha kishi yig‘ilgan?"),
       ],
       qs=[
           num("Faqat birinchi to‘plamda 1 qiz, ikkala to‘plamda 2 qiz, faqat ikkinchi to‘plamda 3 qiz bor. Jami nechta qiz bor?", 6,
               r"Har qizni bir marta sanang: $1+2+3=6$.", 76, "Rasmda nechta qiz tasvirlangan?"),
           num("A da 2, 4, 6, 8, 10, 12 bor. B da 3, 6, 9, 12, 15 bor. Birlashmada nechta son bor?", 9,
               r"Umumiy sonlar 6 va 12. $6+5-2=9$.", 77, "ularning birlashmasi va kesishmasini toping."),
           num("Yuqori chap tenglikdagi bo‘sh katakka qaysi son tushadi?", 37,
               r"$25+37=37+25$.", 78, "katakchalar o‘rnida qanday sonlar bo‘lishi kerak?", fig=equations),
           num("Sxemaga qarang. Jami nechta medal olingan?", 45,
               [r"12 ta kumush, $12\times2=24$ ta bronza. $36\div4=9$ ta oltin.", r"$12+24+9=45$."],
               78, "Ishtirokchilar xalqaro musobaqada ushbu medallarni qo‘lga kiritishdi", fig=medals),
           num("A da 5 ta, B da 7 ta, umumiy qismda 3 ta element bor. Birlashmada nechta element bor?", 9,
               r"$5+7-3=9$.", 78, "to‘plam nechta elementni o‘z ichiga oladi?"),
           ch("Avval ikkala qavs ichini hisoblang. Natijalarga mos harflardan qaysi so‘z chiqadi?",
              ["SOVRIN", "SORVIN", "SOVNIR"], "418 S, 50 O, 3 344 V, 20 R, 3 324 I, 3 152 N.",
              78, "Bu yerda qanday so‘z yashiringan?", fig=prize),
           num("Kubik masalasini 18 kishi, robot masalasini 16 kishi yechdi. 8 kishi ikkalasini yechdi. Har qatnashchi kamida bittasini yechgan. Jami nechta qatnashchi?", 26,
               r"$18+16-8=26$.", 78, "Tanlovda necha nafar ishtirokchi qatnashgan?"),
       ])

figures = pictures(
    (79, "tishlar", (506, 111, 823, 302)),
    (79, "mevalar-va-shirinliklar-toplami", (169, 415, 775, 615)),
    (79, "ikki-va-uch-toplam-chizmalari", (155, 725, 814, 915)),
    (80, "ichma-ich-son-toplamlari", (90, 443, 454, 585)),
    (80, "tish-chotkasi-va-pasta", (642, 975, 820, 1112)),
)
photo, foods, diagrams, nested, toothpaste = [f["id"] for f in figures]
lesson("Kesishma va birlashmaga doir masalalar", figures=figures,
       cards=[
           card("Ichma-ich to‘plamlar", "Bir to‘plam ikkinchisining ichida bo‘lsa, kesishma ichkaridagi to‘plamdir. Birlashma tashqaridagi katta to‘plamdir.",
                80, "birlashmasi esa A to‘plamning o‘zi bo‘ladi.", figs=[nested, diagrams]),
           card("Ustma-ust kelgan joy", "Diagrammada ikkala chegara ichida bo‘lgan narsalarni toping. Ular kesishmaga tegishli.",
                79, "A n 6 to‘plamning elementlari-chi?", fig=foods),
       ],
       examples=[
           ex("Tyubik necha kunga yetadi?", "Masalada bir kishi har safar 2 g, kuniga ikki marta pasta ishlatadi. Tyubikda 120 g. Necha kunga yetadi?",
              [r"Bir kunda $2\times2=4$ g.", r"$120\div4=30$ kun."],
              "30 kun", 80, "Bir tyubik tish pastasi bitta odamga necha kunga yetadi?", fig=toothpaste),
       ],
       qs=[
           num("Diagrammaning ikkala chegarasi ichida nechta meva bor?", 5,
               "Ikkala chegara ichida nok, banan, uzum va yana ikkita meva bor. Jami 5 ta.", 79, "A n 6 to‘plamning elementlari-chi?", fig=foods),
           ch("A da 12, 23, 34, 45, 56, 67, 78 bor. B da 10, 12, 24, 78, 96 bor. Ikkalasiga ham qaysi sonlar kiradi?",
              ["12 va 78", "12 va 24", "23 va 34"], "12 va 78 ikki ro‘yxatda ham bor.",
              79, "Bu to‘plamlar kesishmasi С = A n В ni yozing."),
           num("Shu to‘plamlarning birida 7 ta, ikkinchisida 5 ta son, kesishmada esa 2 ta son bor. Birlashmada nechta son bor?", 10,
               r"$7+5-2=10$.", 79, "Bu to‘plamlar birlashmasi D = А и В ni yozing."),
           num("42 minut necha sekund?", 2520, r"$42\times60=2520$ sekund.", 81,
               "7 minutda, 42 minutda, 2 soatda necha sekund borligini"),
           num("Masalada kishi tishlarini kuniga ikki marta 3 minutdan yuvadi. 365 kunda necha minut ketadi?", 2190,
               r"Bir kunda $2\times3=6$ minut. $365\times6=2190$.", 81, "Bir kishi bir yil (365 kun)da", fig=photo),
           num("2, 3 va 4 raqamlari bilan, raqamlarni takrorlamay, nechta uch xonali son yozish mumkin?", 6,
               "234, 243, 324, 342, 423 va 432. Jami 6 ta.",
               81, "2, 3, 4 raqamlaridan tashkil topgan uch xonali sonlar to‘plamini yozing"),
           ch("32 o‘quvchidan 20 nafari pastani, 16 nafari kukunni yoqtiradi. Bu qanday bo‘lishi mumkin?",
              ["Ayrim o‘quvchilar ikkalasini yoqtiradi", "Ikkala guruhning hech biri kesishmaydi", "Hamma 32 o‘quvchi kukunni yoqtiradi"],
              "Ikki guruhda bir xil o‘quvchi sanalishi mumkin. Shuning uchun yig‘indi 32 dan oshadi.",
              81, "Sinfda 32 kishi bor. Bu qanday bo‘lishi mumkin?"),
       ])
raise SystemExit(finish())
