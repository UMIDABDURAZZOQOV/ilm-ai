"""Matematika 3-sinf, 4-qism. 117–120-mavzular, PDF 23–34."""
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


start("math-uz-g3-p4", 3, "Harakatga doir masalalar", "grade3/g3p4-ch03-harakat.json", first=7)
figures = pictures(
    (23, "yogoch-kubiklar", (522, 118, 852, 335)),
    (23, "mashinalar-tezligi-diagrammasi", (170, 501, 786, 731)),
    (24, "yashil-avtobus", (92, 550, 277, 642)),
    (25, "samolyot-va-avtomobil", (263, 222, 739, 364)),
    (25, "yulduzchali-taqqoslash", (185, 468, 797, 531)),
)
blocks, car_chart, bus, vehicles, stars = [f["id"] for f in figures]
speed_rule = "Tezlik - bu vaqt birligida bosib o‘tilgan yo‘l."
lesson(
    "Harakat va tezlik", figures=figures,
    cards=[
        card("Tezlik", "Tezlik bir soat, bir minut yoki bir sekundda qancha yo‘l bosilganini ko‘rsatadi.",
             23, speed_rule, figs=[car_chart, blocks]),
        card("Tezlik birligi", "Bir soatda bosilgan kilometrni km/h bilan yozamiz. Bir minutda bosilgan metrni m/min bilan yozamiz.",
             23, "u yo‘l va vaqt birliklaridan iborat.", figs=[bus, vehicles]),
    ],
    examples=[
        ex("Traktor va ot", "Traktor 72 km yo‘lni 2 soatda bosdi. Otning tezligi uch marta kam. Ot soatiga necha kilometr yuradi?",
           [r"Traktor tezligi $72\div2=36$ km/h.", r"Ot tezligi $36\div3=12$ km/h."],
           "12 km/h", 24, "Ot qanday tezlikda yuradi?"),
    ],
    qs=[
        ch("Diagrammada qaysi mashina eng tez yurgan?", ["Yashil", "Sariq", "Binafsha"],
           "Yashil mashinaning tasmasi eng uzun. U 1 sekundda 10 metr yurgan.", 23,
           "Qanday mashina tezroq harakat qilganini ayta olasizmi?", fig=car_chart),
        num("Diagrammada binafsha mashina bir sekundda necha metr yurdi?", 8,
            "Binafsha tasma 8 metr belgisigacha yetgan.", 23, "qanday masofani bosib o‘tganini aniqlang.", fig=car_chart),
        ch("Qaysi yozuv tezlikni bildiradi?", ["80 km/h", "8:30", "2 soat"],
           "80 km/h bir soatda bosilgan masofani bildiradi.", 24,
           "Jasurning matnidan faqat obyektlarning harakat tezligini yozing."),
        num("Avtobus 6 soatda 240 km yurdi. Tezligi soatiga necha kilometr?", 40,
            r"$240\div6=40$ km/h.", 24, "avtobus 6 soatda 240 km masofani bosib o‘tsa"),
        num("Ninachi 5 minutda 3 000 m uchdi. Minutiga necha metr uchgan?", 600,
            r"$3000\div5=600$ metr.", 24, "ninachi 5 minutda 3000 m masofani uchib o‘tsa"),
        ch("Yulduzchalar istalgan raqam bo‘lishi mumkin. 5** va 7** orasiga qaysi belgi tushadi?",
           ["$<$", "$>$", "$=$"], "5 bilan boshlangan uch xonali son 7 bilan boshlanganidan kichik.",
           25, "Qaysi hollarda taqqoslash belgisini aniq qo‘yish mumkin?", fig=stars),
        num("Mashina necha minut yursa, shuncha kilometr masofani bosadi. Soatiga necha kilometr yuradi?", 60,
            "Bir minutda 1 km yuradi. Bir soatda 60 minut bor.", 25, "shuncha kilometr masofani bosib o‘tgan."),
        num("Madina velosipedda 1 km 250 m yo‘lni 5 minutda bosdi. Minutiga necha metr yurgan?", 250,
            r"$1250\div5=250$.", 25, "1 km 250m masofani 5 minutda bosib o‘tdi."),
    ],
)

figures = pictures(
    (26, "qogoz-origami", (458, 120, 782, 336)),
    (26, "qayiqcha-sonli-nuri", (110, 618, 720, 738)),
    (26, "motorli-qayiq-jadvali", (84, 1028, 747, 1116)),
    (27, "yol-vaqt-tezlik-sxemasi", (289, 252, 702, 332)),
    (27, "ikkita-harakat-jadvali", (163, 555, 798, 687)),
    (28, "origami-sonlari-sxemasi", (115, 239, 779, 456)),
)
origami, line, boat, scheme, tables, animals = [f["id"] for f in figures]
travel_table = "Yo‘l formulasidan foydalanib, noma‘lum kattaliklarni toping."
lesson("Masofa, vaqt, tezlik", figures=figures,
       cards=[
           card("Masofani topish", r"Tezlikni vaqtga ko‘paytiring. $s=v\times t$.",
                27, "tezlikni vaqtga ko‘paytirish kerak.", figs=[scheme, origami]),
           card("Vaqtni topish", r"Masofani tezlikka bo‘ling. $t=s\div v$.",
                27, "Yo‘l formulasi: s = v ■ t v = s : t t = s : v", fig=line),
       ],
       examples=[
           ex("Qog‘oz samolyot", "Samolyot 4 sekundda 1 m 20 cm uchdi. Bir sekundda necha santimetr uchdi?",
              [r"1 m 20 cm = 120 cm.", r"$120\div4=30$ cm."],
              "30 cm/s", 27, "4 sekundda 1m 20 cm masofani uchib o‘tadi."),
       ],
       qs=[
           ch("Ari 6 m/s tezlikda uchadi. Bu nimani bildiradi?",
              ["Bir sekundda 6 metr", "Bir minutda 6 metr", "6 metrga 6 sekund"],
              "m/s sekundiga necha metr uchishini bildiradi.", 26, "Ari 6m/s tezlikda uchadi."),
           num("Qayiqcha minutiga 20 m suzadi. U 120 m ga necha minutda yetadi?", 6,
               r"$120\div20=6$ minut.", 26, "Akmal oqizgan joyidan 120m uzoqlikda qayiqchasini ushlab oldi.", fig=line),
           num("Motorli qayiqning tezligi 45 km/h. Jadvaldagi 7 soat uchun masofani yozing. Necha kilometr?", 315,
               r"$45\times7=315$ km.", 26, "Haqiqiy motorli qayiq ko‘lda 45km/h tezlikda suzishi mumkin.", fig=boat),
           num("Chap jadvalda 5 sekundda 200 metr bosilgan. Tezlik sekundiga necha metr?", 40,
               r"$200\div5=40$ m/s.", 27, travel_table, fig=tables),
           num("O‘ng jadvaldagi oxirgi qatorning vaqtini toping. Necha minut?", 50,
               r"$1500\div30=50$ minut.", 27, travel_table, fig=tables),
           num("Sxemadagi uch turdagi shaklni qo‘shing. Har o‘quvchi ikkitadan shakl yasagan. Necha o‘quvchi bor?", 31,
               [r"Itlar 22 ta, mushuklar $22\div2=11$ ta, jirafalar $22+7=29$ ta.", r"$(22+11+29)\div2=31$."],
               28, "bu to‘garakda jami necha nafar o‘quvchi qatnashgan?", fig=animals),
           num("Akmalning samolyoti 3 sekundda 15 m, Jasurniki 4 sekundda 12 m uchdi. Akmalniki sekundiga necha metr tezroq?", 2,
               [r"Tezliklar $15\div3=5$ va $12\div4=3$ m/s.", r"$5-3=2$."],
               28, "Qaysi samolyotning tezligi katta va qancha katta?"),
       ])

figures = pictures(
    (29, "temiryoldagi-poyezd", (519, 115, 839, 301)),
    (29, "poyezd-sonli-nuri", (104, 454, 826, 535)),
    (29, "tezyurar-poyezd-sxemasi", (167, 717, 766, 797)),
    (29, "yolovchi-poyezdi-sxemasi", (169, 871, 755, 952)),
    (29, "parovoz-sxemasi", (170, 1038, 825, 1121)),
    (30, "shlagbaum-kodi", (138, 398, 762, 492)),
    (30, "spidometrlar", (85, 629, 809, 794)),
    (30, "vaqt-taqqoslash-kataklari", (140, 886, 721, 953)),
    (31, "uch-gildirak", (159, 190, 785, 355)),
    (31, "viaduk", (527, 715, 826, 925)),
    (31, "viaduk-kodi", (149, 774, 487, 923)),
)
train, line, express_train, commuter, steam, barrier, gauges, compare, wheels, bridge, code = [f["id"] for f in figures]
lesson("Poyezdning masofasi, tezligi va vaqti", figures=figures,
       cards=[
           card("Sonli nurda masofa", "Poyezd 48 km/h tezlikda yursa, har soatda masofa 48 kilometrga ortadi.",
                29, "Poyezd bekatdan 48km/h tezlikda jo‘nab ketdi.", figs=[line, train]),
           card("Sxemadan foydalaning", "Butun masofa va bir soatlik masofani toping. Butun masofani bir soatlik masofaga bo‘lsangiz, vaqt chiqadi.",
                29, "U qancha vaqt yo‘lda bo‘lgan?", figs=[steam, express_train, bridge, compare]),
       ],
       examples=[
           ex("Parovozning yo‘l vaqti", "Parovoz 210 km yo‘lni 42 km/h tezlikda bosdi. Necha soat yurgan?",
              [r"Har soatda 42 km yurgan. $210\div42=5$ soat."],
              "5 soat", 29, "Parovoz 210km yo‘lni 42km/h tezlikda bosib o‘tdi.", fig=steam),
       ],
       qs=[
           num("Poyezd soatiga 48 km yurdi. 5 soatdan keyin bekatdan necha kilometr uzoqda bo‘ladi?", 240,
               r"$48\times5=240$ km.", 29, "3 soatdan keyin-chi? 5 soatdan keyin-chi?", fig=line),
           num("Poyezd 3 soatda 195 km yurdi. Tezligi soatiga necha kilometr?", 65, r"$195\div3=65$.",
               29, "Poyezd 3 soatda 195km yo‘lni bosib o‘tdi.", fig=commuter),
           ch("Qavslarning ichidan chapdan o‘ngga boshlang. Keyin boshqa amallarni bajaring. Natijalar qaysi so‘zni beradi?",
              ["SHLAGBAUM", "SHLABGAUM", "SHLAGBUAM"],
              ["Qavslarda 2 083 SH, 5 093 L, 7 176 A va 8 G.", "Keyin 13 909 B, 184 A, 21 085 U va 20 901 M."],
              30, "Bu yerda qanday so‘z yashiringan?", fig=barrier),
           num("Chap spidometr soatiga necha mil tezlikni ko‘rsatadi?", 20,
               "Chapdagi qizil ko‘rsatkich 20 belgisiga qaragan.", 30, "Spidometrlarning ko‘rsatkichlari bo‘yicha", fig=gauges),
           ch("Qaysi g‘ildirakning diametri katta?", ["Poyezdniki", "Avtomobilniki", "Velosipedniki"],
              ["Diametrlar 950 mm, 626 mm va 600 mm.", "950 mm eng katta."],
              31, "Qanday g‘ildirak eng katta?", fig=wheels),
           num("6 vagonda 54 tadan, 4 vagonda 36 tadan joy bor. Poyezdda 287 yo‘lovchi bor. Nechta bo‘sh joy qolgan?", 181,
               [r"$6\times54+4\times36=468$.", r"$468-287=181$."], 31, "unda nechta bo‘sh joy bor?"),
           ch("Avval qavs ichidagi amallarni hisoblang. Natijalarga mos harflardan ko‘prik nomini toping.",
              ["VIADUK", "VIAKUD", "VIDAUK"], "151 V, 160 I, 657 A, 4 D, 661 U, 547 K.",
              31, "temiryo‘l o‘tadigan ko‘prik qanday ataladi?", fig=code),
       ])

figures = pictures(
    (32, "yuk-mashinalari", (468, 113, 801, 334)),
    (32, "transport-sonli-ketma-ketliklar", (102, 441, 750, 715)),
    (32, "yol-jadvali-olti-qator", (112, 807, 774, 942)),
    (32, "bosh-harakat-jadvali", (322, 1069, 617, 1140)),
    (33, "bekatgacha-jadval", (221, 205, 722, 306)),
    (33, "ikki-qismli-yol-jadvali", (146, 440, 800, 539)),
    (33, "velosipedchilar-jadvali", (134, 731, 810, 832)),
    (33, "tenglamali-sonli-nurlar", (129, 925, 834, 1126)),
    (34, "transport-tezligi-tenglamalari", (105, 206, 731, 389)),
    (34, "serpantin-yoli", (572, 588, 790, 856)),
    (34, "serpantin-amallari", (104, 663, 555, 807)),
    (34, "serpantin-sonlari", (72, 858, 789, 909)),
)
photo, patterns, tables, sample, station, stages, bicycles, equations, vehicles, road, key, numbers = [f["id"] for f in figures]
lesson("Jadval yordamida harakat masalalari", figures=figures,
       cards=[
           card("Jadval ustunlari", r"Tezlikni $v$ ustuniga, vaqtni $t$ ustuniga, masofani $s$ ustuniga yozing.",
                32, "Harakatga doir masalalarda shartni jadval yordamida yozish qulay.", figs=[sample, tables, photo]),
           card("Ikki bosqichli yo‘l", "Har bir yo‘l qismini alohida qatorga yozing. Bo‘laklar masofasini hisoblab, ularni qo‘shing.",
                32, "harakatning ikki bosqichini tasvirlaydigan holatlarda qulaydir.", figs=[stages, road]),
       ],
       examples=[
           ex("Bekatgacha vaqt", "Bekatgacha 1 500 metr. Sayyoh minutiga 75 metr yuradi. Poyezd 30 minutdan keyin ketadi. Sayyoh ulguradimi?",
              [r"$1500\div75=20$ minut yo‘l yuradi.", r"$20<30$. U 10 minut oldin keladi."],
              "Ha, ulguradi", 33, "sayyoh poyezdga ulguradimi?", fig=station),
       ],
       qs=[
           ch("Poyezdlar qatorining keyingi ikki sonini toping.", ["563, 699", "563, 690", "573, 709"],
              r"Har safar 136 qo‘shiladi. $427+136=563$ va $563+136=699$.",
              32, "Bu qatorlardagi yana navbatdagi ikkita sonni ayting.", fig=patterns),
           num("Chap jadvalning oxirgi qatorida vaqt necha minut?", 20, r"$240\div12=20$ minut.",
               32, "Yo‘l formulasidan foydalanib, noma‘lum kattalikni toping.", fig=tables),
           num("Avtomobil jadvalidagi ikki yo‘l qismining masofasini qo‘shing. Jami necha kilometr?", 415,
               r"$55\times4+65\times3=220+195=415$ km.", 33, "Avtomobil jami qanday masofani bosib o‘tgan?", fig=stages),
           num("Ikki velosipedchi uchun yo‘l vaqtini toping. Birinchisi ikkinchisidan necha soat kech keladi?", 4,
               [r"$286\div11=26$ soat. $286\div13=22$ soat.", r"$26-22=4$ soat."],
               33, "necha soat keyin keladi?", fig=bicycles),
           num(r"Yuqori chap sonli nurdagi $n$ ni toping.", 271068, r"$938302-667234=271068$.",
               33, "Sxemalar bo‘yicha tenglamalar yozing va ularni yeching.", fig=equations),
           ch("Tenglamalarni yeching. Qaysi transport uchun natija 490 km/h chiqadi?", ["Chana", "Mototsikl", "Avtomobil"],
              r"Chana ostida $y\div7=70$. Demak, $y=490$. Chana uchun bu tezlik juda katta.",
              34, "Qaysi holatda xatoga yo‘1 qo‘yilgan?", fig=vehicles),
           num("Kodda R harfiga mos ifodani hisoblang.", 37929, r"$94507-56578=37929$.",
               34, "Tog‘lardagi ilonizi yo‘llar qanday ataladi?", fig=key),
           ch(r"$45603+39648$ A, $80000-45225$ E, $571\times22$ I, $36092\div14$ N, $17299+54224$ P, $94507-56578$ R, $445\times105$ S, $16734\div6$ T. Jadvaldagi sonlardan qaysi so‘z chiqadi?",
              ["SERPANTIN", "SERPANTNI", "SEPRANTIN"],
              "46 725 S, 34 775 E, 37 929 R, 71 523 P, 85 251 A, 2 578 N, 2 789 T, 12 562 I, 2 578 N.",
              34, "Tog‘lardagi ilonizi yo‘llar qanday ataladi?", fig=numbers),
       ])
raise SystemExit(finish())
