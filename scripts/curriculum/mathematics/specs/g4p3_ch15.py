"""Matematika 4-sinf, 3-qism. 100-mavzu va yakuniy dars, PDF 91–95."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, mathsrc, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


def meeting_diagram():
    import pictures
    from PIL import ImageDraw
    from pymupdf import Rect

    source = "matematika-4-p3/p091-uchrashuv-sonli-nuri.webp"
    box = Rect(*(value * 72 / 150 for value in (87, 948, 801, 1108)))
    if not (pictures.MEDIA / source).exists():
        book = mathsrc.book("math-uz-g4-p3")
        pdf = mathsrc.sources_dir() / book["file_name"]
        crop = pictures.render_clean(str(pdf), 91, box)
        # The last line of the exercise runs beside the left-hand car.
        ImageDraw.Draw(crop).rectangle((86, 0, 450, 13), fill=crop.getpixel((450, 14)))
        pictures._save(crop, source)
    return pic(source, 91, str(box))


start("math-uz-g4-p3", 15, "Masalalar yechish va yakuniy dars",
      "grade4/g4p3-ch15-masalalar-va-yakuniy-dars.json", first=30)

truck = picture(91, "yuk-mashinasi", (495, 104, 819, 289))
conversions = picture(91, "olchov-kataklari", (141, 597, 767, 724))
approach = meeting_diagram()
fuel = picture(92, "gaz-kodi", (142, 195, 702, 314))
estimate = picture(92, "chamalash-kesmasi", (187, 633, 720, 655))
shapes = picture(93, "ustma-ust-shakllar", (89, 233, 816, 487))
conversion_quote = "Katakchalar o‘rnida qaysi"
lesson(
    "Masalalar yechish: haydovchilar",
    figures=[truck, conversions, approach, fuel, estimate, shapes],
    cards=[
        card("Bir xil birlikda yozing", r"1 cm 10 mm ga teng. Shuning uchun 3 mm 1 cm ning $\frac3{10}$ qismi.",
             91, "3 mm 1 cm ning qanday qismini tashkil qiladi?", figs=[truck["id"], conversions["id"]]),
        card("Masofa va tezlik", "Tezlikni topish uchun masofani vaqtga bo‘ling. 325 km yo‘l 5 soat davom etsa, tezlik 65 km/h.",
             92, "Avtomobil 5 soatda 325 km yo‘l bosgan bo‘lsa", fig=estimate["id"]),
    ],
    examples=[
        ex("Mashinalar uchrashuvi",
           r"Ikki mashina 300 km masofadan bir-biriga qarab yo‘lga chiqdi. Birinchisining tezligi 60 km/h, ikkinchisiniki shuning $\frac23$ qismi. Necha soatda uchrashadi?",
           [r"Ikkinchi tezlik $60\div3\times2=40$ km/h.", "Masofa har soatda $60+40=100$ km ga qisqaradi.",
            r"$300\div100=3$ soat."], "3 soat", 91, "avtomobillar orasidagi masofa 300 km", fig=approach["id"]),
    ],
    qs=[
        num("2 cm 3 mm 1 dm ning qanday qismini tashkil qiladi?",
            "23/100", [r"2 cm 3 mm = 23 mm. 1 dm = 100 mm.", r"Kasr $\frac{23}{100}$."],
            91, "2 cm 3 mm 1 dm ning qanday qismini tashkil qiladi?"),
        ch("Chap ustundagi vaqt kataklarini yuqoridan pastga to‘ldiring.",
           ["30 daqiqa, 8 soat, 42 soniya", "30 daqiqa, 8 soat, 7 soniya", "30 daqiqa, 12 soat, 42 soniya"],
           [r"$60\div2=30$ daqiqa. $24\div3=8$ soat. $60\div10\times7=42$ soniya."],
           91, conversion_quote, fig=conversions["id"]),
        ch("O‘ng ustundagi massa kataklarini yuqoridan pastga to‘ldiring.",
           ["200 kg, 63 kg, 300 g", "500 kg, 63 kg, 300 g", "200 kg, 630 kg, 30 g"],
           [r"$1000\div5=200$ kg, $100\div100\times63=63$ kg, $1000\div10\times3=300$ g."],
           91, conversion_quote, fig=conversions["id"]),
        ch("Faqat 1 dan katta natijalarni tanlang. Ularni o‘sish tartibida qo‘ying. Harflar qanday tartibda chiqadi?",
           ["Z, G, A", "G, A, Z", "A, G, Z"],
           [r"N $\frac23$, O $\frac5{15}$, R $\frac4{10}$. Bular 1 dan kichik.",
            r"Z $1\frac1{17}$, G $1\frac15$, A $1\frac37$. O‘sish tartibi Z, G, A.",
            "Bu uch harfdan avtomobil yoqilg‘isi nomi GAZ tuziladi."],
           92, "Faqat qiymati 1 dan katta bolgan ifodalarni tanlang.", fig=fuel["id"]),
        num(r"Avtomobil shahardan tashqarida 80 km/h tezlikda yurdi. Shaharda tezligi shuning $\frac34$ qismiga teng bo‘ldi. Shahardagi tezlik necha km/h?",
            "60", [r"$80\div4\times3=60$ km/h."],
            92, "Avtomobil shaharda qanday tezlikda yurgan?"),
        num(r"Ikki mashina qarama-qarshi yo‘nalishda ketdi. Birinchisi 50 km/h, ikkinchisi uning $\frac45$ qismi tezligida yurdi. Bir soatdan keyin ular orasida necha kilometr bo‘ladi?",
            "90", [r"Ikkinchi tezlik $50\div5\times4=40$ km/h.", "Bir soatda oradagi masofa $50+40=90$ km."],
            92, "Bir soatdan keyin ular orasidagi masofa qanday bo‘ladi?"),
        ch("Oq shakllarni chapdan o‘ngga sanang. Qaysi biri burilganda yashil shaklga mos keladi? Bir xil harflar ustma-ust tushishi kerak.",
           ["Uchinchi oq shakl", "Birinchi oq shakl", "Ikkinchi oq shakl"],
           ["Yashil shaklda $A$, $B$, $C$, $D$, $M$ uchlari bir yo‘nalishda keladi.",
            "Uchinchi oq shakl burilganda shu tartib saqlanadi va uchlar mos tushadi."],
           93, "Oq shakllardan qaysi biri yashil shakl bilan to‘liq ustma-ust tushadi?", fig=shapes["id"]),
        num("Avtomobil 10 daqiqada 12 km yuradi. Shu tezlikda 648 km yo‘lni necha soatda bosib o‘tadi?",
            "9", [r"$648\div12=54$ ta o‘n daqiqalik vaqt kerak.",
                  r"$54\times10=540$ daqiqa. $540\div60=9$ soat."],
            93, "648 kilometr masofani qancha vaqtda bosib o‘tadi?"),
        ch(r"Haydovchi $1\frac56$ soat yurdi, $\frac26$ soat dam oldi, keyin $2\frac26$ soat yurdi. U 4 soatda yetib keldimi?",
           ["Yo‘q, 30 daqiqa kechikdi.", "Ha, roppa-rosa 4 soatda yetdi.", "Yo‘q, 10 daqiqa kechikdi."],
           [r"$1\frac56+\frac26+2\frac26=3+\frac96=4\frac12$ soat.",
            "Yarim soat 30 daqiqa."], 93, "U manzilga mo‘ljallangan vaqtda yetib bora oldimi?"),
    ],
)

fruit = picture(94, "meva-yashiklari", (123, 282, 807, 451))
fields = picture(94, "ikki-dala", (108, 886, 819, 1099))
review_approach = picture(95, "600-km-uchrashuv", (110, 544, 822, 709))
fruit_quote = "Meva solingan har bir yashikning massasini toping."
area_quote = "Bu ikki dalaning yuzini kvadrat metrlarda toping."
lesson(
    "Yakuniy dars: kasrlar bilan amallar",
    figures=[fruit, fields, review_approach],
    cards=[
        card("Avval qavsni hisoblang", "Qavs ichidagi kasrlarni qo‘shing yoki ayiring. Keyin qavsdan tashqaridagi amalni bajaring.",
             94, fruit_quote, fig=fruit["id"]),
        card("Kasrni natural songa ko‘paytiring", r"$\frac12$ ni 7 ga ko‘paytirishda faqat surat o‘zgaradi. $\frac12\times7=\frac72=3\frac12$.",
             94, "Ifodalar tuzing va ularni hisoblang.", fig=fields["id"]),
    ],
    examples=[
        ex("Loyiha vaqti",
           r"O‘quvchi 100 daqiqaning $\frac25$ qismini ma’ruzaga, qolganini maketga ajratdi. Ma’ruzaga 20 daqiqa ortiq, maketga 10 daqiqa kam vaqt ketdi. Qaysi ishga qancha ko‘p vaqt ketdi?",
           [r"Rejada ma’ruzaga $100\div5\times2=40$ daqiqa va maketga $100-40=60$ daqiqa ajratilgan.",
            "Amalda ma’ruza $40+20=60$ daqiqa, maket $60-10=50$ daqiqa davom etdi.",
            "$60-50=10$ daqiqa."], "Ma’ruzaga 10 daqiqa ko‘p", 95, "Qaysi ishga ko‘proq vaqt ketgan?"),
    ],
    qs=[
        num("Chapdagi sariq mevalar yashigining massasini hisoblang.", "14 3/7",
            [r"$12\frac17-4\frac47=7\frac47$.", r"$7\frac47+6\frac67=14\frac37$."],
            94, fruit_quote, fig=fruit["id"]),
        num("O‘rtadagi mevalar yashigining massasini hisoblang.", "16 4/5",
            [r"$3\frac25+7\frac45=11\frac15$.", r"$11\frac15+5\frac35=16\frac45$."],
            94, fruit_quote, fig=fruit["id"]),
        num("O‘ngdagi yashikning massasini toping.", "17 1/3",
            [r"Ifodada $2\frac23$ qo‘shiladi va ayiriladi. Shu amallar bir-birini bekor qiladi.",
             r"$17\frac13$ qoladi."], 94, fruit_quote, fig=fruit["id"]),
        num("Uchala meva yashigining jami massasini toping. Yashiklar ostidagi ifodalarni hisoblang.",
            "48 59/105", [r"Yashiklar massasi $14\frac37$, $16\frac45$ va $17\frac13$.",
                          r"Butun qismlar $14+16+17=47$.",
                          r"Kasr qismlar $\frac{45+84+35}{105}=1\frac{59}{105}$. Jami $48\frac{59}{105}$."],
            94, "mevalarning umumiy massasini toping.", fig=fruit["id"]),
        ch(r"$\frac5{8}\times100$ ning qiymatini tanlang.",
           [r"$62\frac12$", r"$12\frac12$", r"$62\frac18$"],
           [r"$\frac{5\times100}{8}=\frac{500}{8}=62\frac48=62\frac12$."],
           94, "Ifodalar tuzing va ularni hisoblang."),
        num("Chizmadagi ikkita dala yuzining farqini kvadrat metrda toping.", "1106",
            [r"Birinchi dala $40\times\frac{141}{2}=2820$ m².", r"Ikkinchisi $78\times\frac{151}{3}=3926$ m².",
             "$3926-2820=1106$ m²."], 94, area_quote, fig=fields["id"]),
        num("Sxemaga qarang. Mashinalar bir-biriga qarab yurmoqda. Ular necha soatda uchrashadi?",
            "4", [r"Ikkinchi tezlik $80\div8\times7=70$ km/h.",
                  r"Yaqinlashish tezligi $80+70=150$ km/h. $600\div150=4$ soat."],
            95, "Sxema bo‘yicha masala tuzing va uni yeching.", fig=review_approach["id"]),
        num(r"$(7\frac59+x)-2\frac29=6\frac89$. $x$ ni toping.", "1 5/9",
            [r"$7\frac59+x=6\frac89+2\frac29=9\frac19$.",
             r"$x=9\frac19-7\frac59=1\frac59$."], 95, "Tenglamalarni yeching."),
        ch("Kitobdagi qaysi tenglik xato?",
           [r"$\frac{76}{9}=4\frac89$", r"$4\frac15=\frac{21}{5}$", r"$\frac{48}{3}=16$"],
           [r"$76=9\times8+4$. Demak, $\frac{76}{9}=8\frac49$."],
           95, "Tengliklar to‘g‘rimi? Tekshirib ko‘ring."),
    ],
)

raise SystemExit(finish())
