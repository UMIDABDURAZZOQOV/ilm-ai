"""Matematika 4-sinf, 3-qism. 88–90-mavzular, PDF 55–63."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


def ids(*figures):
    return [figure["id"] for figure in figures]


start("math-uz-g4-p3", 9, "Kasrlarni qo‘shish va ayirish",
      "grade4/g4p3-ch09-kasrlarni-qoshish-va-ayirish.json", first=18)

cake_photo = picture(55, "tort-bezash", (500, 112, 815, 289))
cake = picture(55, "tort-ulushlari", (593, 339, 782, 527))
add_line = picture(56, "qoshish-nuri", (94, 203, 748, 272))
subtract_line = picture(56, "ayirish-nuri", (95, 472, 750, 539))
add_quote = "Bir xil maxrajli kasrlarni qo‘shish uchun bu kasrlarning suratlarini qo‘shish"
subtract_quote = "Bir xil maxrajli kasrlarni ayirish uchun birinchi kasrning suratidan"
cake_quote = "Tortning qanday qismi qoldi?"
contest_quote = "Tortlarning qanday qismi yong‘oqlar bilan bezatilgan?"
lesson(
    "Kasrlarni qo‘shish va ayirish: qandolatchi",
    figures=[cake_photo, cake, add_line, subtract_line],
    cards=[
        card("Suratlarni qo‘shing", "Maxrajlar bir xil bo‘lsa, suratlarni qo‘shing. Maxrajni o‘zgartirmang.",
             55, add_quote, fig=cake_photo["id"]),
        card("Suratlarni ayiring", "Maxrajlar bir xil bo‘lsa, birinchi suratdan ikkinchisini ayiring. Maxrajni o‘zgartirmang.",
             55, subtract_quote, figs=ids(add_line, subtract_line)),
    ],
    examples=[
        ex("Olchaning qolgan qismi",
           r"3 400 g olchaning $\frac{2}{17}$ qismi tortga, $\frac{4}{17}$ qismi pishiriqqa ketdi. Necha gramm olcha qoldi?",
           [r"Qolgan qism $\frac{17-2-4}{17}=\frac{11}{17}$.",
            r"Bir ulush $3400\div17=200$ g. Qolgan olcha $200\times11=2200$ g."],
           "2 200 g", 57, "Tort pishirish uchun hamma olchaning"),
    ],
    qs=[
        num(r"Qizlar tortning $\frac38$ qismini, o‘g‘il bolalar $\frac28$ qismini oldi. Ular jami qanday qismini oldi?",
            "5/8", [r"Suratlarni qo‘shing va maxrajni saqlang.", r"$\frac{3+2}{8}=\frac58$."],
            55, cake_quote, fig=cake["id"]),
        num(r"Tortning $\frac58$ qismi olindi. Tortning qanday qismi qoldi?",
            "3/8", [r"Butun tort $\frac88$.", r"$\frac88-\frac58=\frac38$."], 55, cake_quote, fig=cake["id"]),
        num(r"Sonli nurda $\frac{2}{12}$ dan boshlab o‘ngga 4 qadam yuring. Qaysi kasrga keldingiz?",
            "6/12", [r"Har qadam $\frac{1}{12}$ ga teng.", r"$\frac{2+4}{12}=\frac{6}{12}$."],
            56, "Qo‘shishni sonli nur yordamida bajaring.", fig=add_line["id"]),
        num(r"Sonli nurda $\frac78$ dan chapga 1 qadam yuring. Qaysi kasrga keldingiz?",
            "6/8", [r"Chapga yurganda $\frac18$ ni ayiring.", r"$\frac78-\frac18=\frac68$."],
            56, "Ayirishni sonli nur yordamida bajaring.", fig=subtract_line["id"]),
        num(r"Tortlarning $\frac{5}{18}$ qismi shokoladli, $\frac{9}{18}$ qismi mevali. Qolganlari yong‘oqli. Yong‘oqli tortlar qanday qismni tashkil etadi?",
            "4/18", [r"Shokoladli va mevali tortlar $\frac{5+9}{18}=\frac{14}{18}$.",
                     r"Yong‘oqli tortlar $\frac{18-14}{18}=\frac4{18}$."], 56, contest_quote),
        num(r"Tanlovdagi 90 ta tortning $\frac{9}{18}$ qismi mevali. Mevali tortlar nechta?",
            "45", [r"Bir ulush $90\div18=5$ ta.", r"To‘qqiz ulush $5\times9=45$ ta."],
            56, "nechtasi mevalar bilan bezatilgan"),
        num(r"$x+\frac3{81}=\frac{28}{81}$. $x$ ni toping.",
            "25/81", [r"Noma’lum qo‘shiluvchini topish uchun yig‘indidan ma’lum qo‘shiluvchini ayiring.",
                      r"$x=\frac{28-3}{81}=\frac{25}{81}$."], 57, "Tenglamalarni yeching."),
        ch(r"$\frac19$, $\frac3{10}$, $\frac5{11}$, $\frac7{12}$. Keyingi ikki kasrni tanlang.",
           [r"$\frac9{13}$ va $\frac{11}{14}$", r"$\frac8{13}$ va $\frac9{14}$", r"$\frac9{12}$ va $\frac{11}{12}$"],
           ["Surat 2 taga, maxraj 1 taga ortadi.", r"Keyingi kasrlar $\frac9{13}$ va $\frac{11}{14}$."],
           57, "Qonuniyatni aniqlang va navbatdagi ikkita kasrni yozing."),
    ],
)

cook = picture(58, "oshpaz", (473, 101, 791, 281))
shapes = picture(58, "boyalgan-shakllar", (222, 399, 625, 577))
fritur = picture(59, "fritur-kaliti", (145, 751, 754, 853))
qayla = picture(59, "qayla-kaliti", (145, 974, 759, 1080))
venn = picture(60, "toplamlar", (561, 418, 801, 566))
shape_quote = "shaklning qanday qismi bo‘yalganini toping"
cipher_quote = "Ifodalarni hisoblab, pazandalikka oid atamalarni toping"
lesson(
    "Kasrlarni qo‘shish va ayirish: oshpaz",
    figures=[cook, shapes, fritur, qayla, venn],
    cards=[
        card("Bo‘yalgan qismlar", "Avval shakldagi barcha teng bo‘laklarni sanang. Keyin bo‘yalgan bo‘laklarni sanang.",
             58, shape_quote, fig=shapes["id"]),
        card("Vaqtning bir qismi", "Oshpazga 1 soat 30 daqiqa, ya’ni 90 daqiqa berildi. Vaqtning oltidan bir qismi 15 daqiqa.",
             59, "Oshpazga uch xil taom tayyorlash uchun 1 h 30 min berildi.", fig=cook["id"]),
    ],
    examples=[
        ex("Ikkinchi taomga piyoz",
           r"24 kg piyozning $\frac16$ qismi sho‘rvaga, $\frac38$ qismi salatga ketdi. Ikkinchi taomlarga necha kilogramm qoldi?",
           [r"Sho‘rvaga $24\div6=4$ kg.", r"Salatga $24\div8\times3=9$ kg.", "$24-4-9=11$ kg qoldi."],
           "11 kg", 59, "Oshxonada tushlik tayyorlash uchun 24 kg piyoz archildi."),
    ],
    qs=[
        num("Rasmdagi doiraning qanday qismi yashil?",
            "4/6", [r"Doirada 6 ta teng bo‘lak bor.", r"Ulardan 4 tasi yashil. Kasr $\frac46$."],
            58, shape_quote, fig=shapes["id"]),
        num("Rasmdagi uchburchaklar qatorining qanday qismi binafsha?",
            "6/11", [r"Qatorda 11 ta teng uchburchak bor.", r"Ulardan 6 tasi binafsha. Kasr $\frac6{11}$."],
            58, shape_quote, fig=shapes["id"]),
        num(r"Suratlari 42, 47, 63, 51, 124, 108 va 7 bo‘lgan kasrlarning maxraji 150. Eng katta va eng kichik kasrlarning ayirmasini toping.",
            "117/150", [r"Eng katta surat 124, eng kichigi 7.", r"$\frac{124-7}{150}=\frac{117}{150}$."],
            58, "eng katta va eng kichik qiymatlar orasidagi ayirmani toping."),
        num(r"$y+\frac{41}{215}=\frac{17}{215}+\frac{85}{215}$. $y$ ni toping.",
            "61/215", [r"O‘ng tomon $\frac{17+85}{215}=\frac{102}{215}$.",
                       r"$y=\frac{102-41}{215}=\frac{61}{215}$."], 58, "Tenglamalarni yeching."),
        num(r"Oshpazning 90 daqiqasi bor. Birinchi taomga vaqtning $\frac16$ qismini, ikkinchisiga $\frac26$ qismini sarfladi. Uchinchi taomga necha daqiqa qoldi?",
            "45", [r"Qolgan vaqt $\frac{6-1-2}{6}=\frac36$.", r"$90\div6\times3=45$ daqiqa."],
            59, "Uning uchinchi taomni tayyorlashga qancha vaqti qoldi?"),
        ch("Kodni yeching. Avval birinchi qavsni, keyin ikkinchi qavsni hisoblang. Har amal natijasiga mos harfni tanlang. Qaysi so‘z chiqadi?",
           ["FRITUR", "FITRUR", "FRITYR"],
           [r"$16250\div130=125$ → F, $125-75=50$ → R.",
            r"$28\times42=1176$ → I, $1176-824=352$ → T.",
            r"$50\times352=17600$ → U, $70+17600=17670$ → R. So‘z FRITUR."],
           59, cipher_quote, fig=fritur["id"]),
        ch("Ikkinchi kodni yeching. Har amalning natijasiga mos harfni oling. Qaysi so‘z chiqadi?",
           ["QAYLA", "QALYA", "AQLAY"],
           [r"$76\times507=38532$ → Q, $68400\div450=152$ → A.",
            r"$38532+152=38684$ → Y, $38684\div38=1018$ → L.",
            "$57527-1018=56509$ → A. So‘z QAYLA."], 59, cipher_quote, fig=qayla["id"]),
        ch("A da 9 ga karrali ikki xonali sonlar bor. B da 5 ga karrali ikki xonali sonlar bor. Ikkalasiga ham qaysi sonlar kiradi?",
           ["45 va 90", "15 va 90", "45 va 95"],
           ["Ikkala shartni ham tekshiring.", "45 va 90 sonlari ham 9 ga, ham 5 ga bo‘linadi."],
           60, "qaysi sonlar yotadi", fig=venn["id"]),
        num("Ketma-ket kelgan 6 ta juft sonning eng kattasi eng kichigidan ikki marta katta. Eng kichik sonni toping.",
            "10", ["6 ta juft son orasida 2 tadan 5 ta qadam bor. Eng kattasi eng kichigidan 10 taga katta.",
                   "Eng katta son eng kichigining ikki baravari bo‘lsa, eng kichigi 10. Qator 10, 12, 14, 16, 18, 20."],
            60, "Shunday 6 ta juft sonni ketma-ket yozingki"),
        num(r"120 kg palovning $\frac56$ qismi tarqatildi. Bir kosa 200 g bo‘lsa, necha kosa palov qoldi?",
            "100", [r"Palovning $\frac16$ qismi, ya’ni $120\div6=20$ kg qoldi.",
                    r"20 kg 20 000 g. $20000\div200=100$ kosa."],
            60, "necha kosa palov qolgan?"),
    ],
)

tailor = picture(61, "tikuvchi", (502, 126, 818, 304))
clothes = picture(61, "kiyimlar", (639, 359, 769, 497))
chains = picture(61, "kasr-zanjirlari", (135, 599, 792, 771))
segments = picture(62, "kesmalar", (146, 201, 776, 242))
grid = picture(62, "katakli-shakl", (522, 869, 783, 1051))
scarf = picture(63, "romolcha", (604, 306, 783, 446))
table1 = picture(63, "qoshish-jadvali-19", (101, 565, 394, 816))
table2 = picture(63, "qoshish-jadvali-27", (435, 565, 726, 817))
table_quote = "Jadvallarni ko‘chirib chizing va ularni to‘ldiring"
chain_quote = "90. Kasrlarni qo‘shish va ayirish"
segments_quote = "Bu kesmalar bir-birining qanday ulushini tashkil qiladi?"
lesson(
    "Kasrlarni qo‘shish va ayirish: tikuvchi",
    figures=[tailor, clothes, chains, segments, grid, scarf, table1, table2],
    cards=[
        card("Bir xil maxraj", "Zanjirning har bir amalida suratlarni qo‘shing yoki ayiring. Maxraj shu holicha qoladi.",
             61, chain_quote, figs=ids(tailor, chains)),
        card("Jadvaldagi yig‘indi", "Katakdagi yig‘indini topish uchun shu satr va ustun boshidagi kasrlarni qo‘shing.",
             63, table_quote, figs=ids(table1, table2)),
    ],
    examples=[
        ex("Ro‘molchalar", "Tikuvchi 3 m² matodan tomoni 25 cm bo‘lgan kvadrat ro‘molchalar tikadi. Yuzi bo‘yicha mato nechta ro‘molchaga yetadi?",
           [r"Bitta ro‘molchaning yuzi $25\times25=625$ cm².", "3 m² mato 30 000 cm² ga teng.",
            r"$30000\div625=48$."], "48 ta", 63, "Tikuvchi tomoni 25 cm bo‘lgan kvadrat", fig=scarf["id"]),
    ],
    qs=[
        ch(r"Kiyimlar yonida $\frac16$, $\frac29$, $\frac34$, $\frac78$ va $\frac{10}{10}$ berilgan. Ulardan qaysi biri $1$ butunga teng?",
           [r"$\frac{10}{10}$", r"$\frac78$", r"$\frac34$"],
           [r"Butun uzunlik uchun barcha ulushlarni olamiz.", r"$\frac{10}{10}=1$."],
           61, "Bu kiyimlar qanday kasrlar bilan bog‘liq?", fig=clothes["id"]),
        num("Birinchi zanjirni chapdan o‘ngga hisoblang. Oxirgi natijani yozing.", "8/15",
            [r"Maxraj 15. Suratlarni ketma-ket hisoblang.", "$1+3-2+9-7+8-4=8$.", r"Natija $\frac8{15}$."],
            61, chain_quote, fig=chains["id"]),
        num("Ikkinchi zanjirni chapdan o‘ngga hisoblang. Oxirgi natijani yozing.", "26/29",
            [r"Maxraj 29. Suratlarni ketma-ket hisoblang.", "$26-13+4-7+20-5+1=26$.", r"Natija $\frac{26}{29}$."],
            61, chain_quote, fig=chains["id"]),
        num(r"Ko‘ylakning har bir yengiga $\frac7{20}$ m, yoqasiga $\frac9{20}$ m tasma kerak. Hammasiga necha metr tasma kerak?",
            "23/20", [r"Ikki yengga $\frac{7+7}{20}=\frac{14}{20}$ m.",
                      r"Yoqa uchun ham qo‘shing. $\frac{14+9}{20}=\frac{23}{20}$ m."],
            61, "Ko‘ylakning har bir yengi uchun"),
        ch("Kesmalarni belgilar bo‘yicha solishtiring. $AC$ va $AD$ kesmalari $AB$ dan, $AE$ va $AF$ kesmalari $AD$ dan necha marta uzun?",
           ["2, 3, 2, 5", "2, 3, 3, 5", "2, 3, 2, 6"],
           ["$AC$ 2 oraliq, $AB$ 1 oraliq. $AE$ 6 oraliq, $AD$ 3 oraliq.",
            r"$AF$ 15 oraliq. $2\div1=2$, $3\div1=3$, $6\div3=2$, $15\div3=5$."],
           62, segments_quote, fig=segments["id"]),
        ch(r"Bo‘sh joylarni to‘ldiring. $AB=\square\,AE$, $AC=\square\,AF$, $AB=\square\,AF$, $AE=\square\,AF$.",
           [r"$\frac16$, $\frac2{15}$, $\frac1{15}$, $\frac6{15}$",
            r"$\frac16$, $\frac3{15}$, $\frac1{15}$, $\frac6{15}$",
            r"$\frac15$, $\frac2{15}$, $\frac1{15}$, $\frac5{15}$"],
           ["Oraliqlarni sanang. $AB$ da 1, $AC$ da 2, $AE$ da 6 va $AF$ da 15 oraliq bor.",
            r"Javoblar tartib bilan $\frac16$, $\frac2{15}$, $\frac1{15}$ va $\frac6{15}$."],
           62, segments_quote, fig=segments["id"]),
        ch("Katak chiziqlari bo‘ylab shu shaklga teng yuzli kvadrat chizish mumkinmi?",
           ["Ha, tomoni 6 katak bo‘ladi.", "Yo‘q, yuzi 36 katak emas.", "Ha, tomoni 5 katak bo‘ladi."],
           ["Shakl uch qavatdan tuzilgan. Yuzlari 4, 12 va 20 katak.",
            "$4+12+20=36$. Shu yuzga ega kvadratning tomoni 6 katak."],
           62, "Bu to‘g‘ri to‘rtburchak kvadrat bolishi mumkinmi?", fig=grid["id"]),
        ch("19 maxrajli jadvalda bo‘sh sarlavhalarni toping. Avval bo‘sh satr boshini, keyin bo‘sh ustun boshini tanlang.",
           [r"$\frac9{19}$ va $\frac7{19}$", r"$\frac{11}{19}$ va $\frac7{19}$", r"$\frac9{19}$ va $\frac8{19}$"],
           [r"Satr boshidagi kasr $\frac{15}{19}-\frac6{19}=\frac9{19}$.",
            r"Ustun boshidagi kasr $\frac{18}{19}-\frac{11}{19}=\frac7{19}$."],
           63, table_quote, fig=table1["id"]),
        ch("27 maxrajli jadvalda bo‘sh sarlavhalarni toping. Avval bo‘sh satr boshini, keyin bo‘sh ustun boshini tanlang.",
           [r"$\frac7{27}$ va $\frac{13}{27}$", r"$\frac7{27}$ va $\frac{16}{27}$", r"$\frac8{27}$ va $\frac{13}{27}$"],
           [r"Satr boshidagi kasr $\frac{27}{27}-\frac{20}{27}=\frac7{27}$.",
            r"Ustun boshidagi kasr $\frac{18}{27}-\frac5{27}=\frac{13}{27}$."],
           63, table_quote, fig=table2["id"]),
        num(r"Ipning $\frac27$ qismi pardaga, $\frac37$ qismi choyshabga ishlatildi. Ipning qanday qismi qoldi?",
            "2/7", [r"Butun ip $\frac77$.", r"$\frac{7-2-3}{7}=\frac27$."],
            63, "ipning qanday qismi qoldi?"),
    ],
)

raise SystemExit(finish())
