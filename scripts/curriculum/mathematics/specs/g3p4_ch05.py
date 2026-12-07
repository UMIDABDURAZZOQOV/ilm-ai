"""Matematika 3-sinf, 4-qism. 125–127-mavzular va yakuniy dars, PDF 47–57."""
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


start("math-uz-g3-p4", 5, "Unumdorlik va yakuniy dars", "grade3/g3p4-ch05-unumdorlik.json", first=15)
figures = pictures(
    (47, "yogoch-oymakorligi", (512, 119, 840, 338)),
    (47, "koza-va-choynak", (161, 393, 832, 535)),
    (47, "kosa-va-lagan", (227, 612, 751, 758)),
    (48, "naqshli-koza", (693, 623, 792, 742)),
    (48, "karton-quti", (630, 820, 786, 957)),
    (49, "geometrik-naqshli-likopcha", (649, 125, 827, 302)),
    (49, "qalam-kodi", (155, 837, 798, 1004)),
)
photo, pots, bowls, pitcher, box, plate, pencil = [f["id"] for f in figures]
lesson("Unumdorlik", figures=figures,
       cards=[
           card("Bir vaqtdagi ish", "Bir soatda yoki bir kunda qancha ish bajarilsa, shu miqdor unumdorlik bo‘ladi.",
                47, "Vaqt birligi ichida bajarilgan ish mehnat unumdorlig deb ataladi.", fig=photo),
           card("Unumdorlik birligi", "Unumdorlikda ish birligi va vaqt birligi birga yoziladi. Masalan, dona/soat.",
                47, "Unumdorlik tarkibli birliklar: dona/h, kg/min, m/s bilan belgilanadi.", figs=[pots, bowls]),
       ],
       examples=[
           ex("Bitta listdan qutilar", "Bir list kartondan 12 ta quti yasash mumkin. 48 ta quti uchun nechta list kerak?",
              [r"48 ta qutini 12 tadan guruhlang. $48\div12=4$."],
              "4 list", 48, "48ta quti yasash uchun necha list karton kerak bo‘ladi?", fig=box),
       ],
       qs=[
           num("Usta 7 soat davomida har soatda 3 tadan ko‘za yasadi. Jami nechta ko‘za?", 21, r"$7\times3=21$.",
               47, "Usta jami nechta buyum yasaganini aniqlang.", fig=pots),
           num("Usta 216 ta laganni 18 kunda yasadi. Kuniga nechta lagan yasagan?", 12, r"$216\div18=12$.",
               47, "Usta bir kunda jami nechta buyum yasaganini aniqlang.", fig=bowls),
           ch("Jasur 1 minutda 60 ta belgi yozadi. Uning unumdorligi qaysi birlikda o‘lchanadi?", ["Belgi/minut", "Metr/soat", "Idish/kun"],
              "U yozilgan belgilarni bir minutda sanaydi.", 48, "Jasur 1 minutda 60 ta belgi yozadi."),
           num("Usta oyiga 15 ta ko‘zaga naqsh chizadi. 12 oyda nechta ko‘zaga naqsh chizadi?", 180,
               r"$15\times12=180$.", 48, "Usta bir oyda 15ta ko‘zaga naqsh chiza oladi.", fig=pitcher),
           num("48 ta to‘plamga 6 tadan piyola kerak. Omborda 152 ta piyola bor. Yana nechta yasash kerak?", 136,
               [r"$48\times6=288$ ta piyola kerak.", r"$288-152=136$ ta."], 48, "yana nechta piyola yasash kerak?"),
           num("Likopchaning radiusi 15 cm. Uni sig‘diradigan kvadrat qutining ichki tomoni kamida necha santimetr bo‘lishi kerak?", 30,
               r"Tomon likopcha diametriga teng bo‘lishi mumkin. $15\times2=30$ cm.",
               49, "Agar likopchaning radiusi 15 cm bo‘lsa", fig=plate),
           ch("Ifodalarni hisoblang. Kalitdagi oxirgi son 75 008 o‘rniga 75 088 deb o‘qilsa, qaysi so‘z chiqadi?",
              ["QALAM", "QALMA", "QAALM"], "77 952 Q, 176 668 A, 26 000 L, 176 668 A va 75 088 M.",
              49, "Naqshlarni yasash uchun naqqosh qanday asbobdan foydalanadi?", fig=pencil),
       ])

figures = pictures(
    (50, "quvurlar-va-nasoslar", (474, 118, 806, 310)),
    (50, "suv-litrlari-sonli-nuri", (50, 397, 781, 518)),
    (50, "tomchi-suv-jadvali", (121, 653, 764, 752)),
    (50, "ish-hajmi-sxemasi", (273, 968, 692, 1048)),
    (51, "ish-hajmining-bosh-kataklari", (175, 178, 758, 312)),
    (51, "basseyn", (504, 677, 820, 837)),
    (51, "ikki-brigada-jadvali", (150, 1021, 764, 1123)),
    (52, "beshta-simmetriya-shakli", (95, 188, 792, 349)),
    (52, "katakli-yuzlar", (94, 477, 797, 673)),
)
pumps, line, faucet, scheme, table, pool, crews, symmetry, cells = [f["id"] for f in figures]
table_quote = "Ish hajmini hisoblash formulasidan foydalanib, noma‘lum kattaliklarni toping."
lesson("Ish hajmi, unumdorlik va vaqt", figures=figures,
       cards=[
           card("Ish hajmi", r"Unumdorlikni vaqtga ko‘paytiring. Ish hajmi $A=w\times t$ bo‘ladi.",
                50, "Ish hajmi formulasi: w = A : t t = A : w", figs=[scheme, pumps, pool]),
           card("Vaqtni hisoblash", "Ish hajmini unumdorlikka bo‘ling. Vaqt nechaga tengligini bilasiz.",
                50, "Ish hajmi formulasi: w = A : t t = A : w", fig=line),
       ],
       examples=[
           ex("Ikki brigada", "Brigadalar kuniga 270 m va 290 m quvur yotqizadi. 5 kunda ikkalasi jami necha metr yotqizadi?",
              [r"Bir kunda $270+290=560$ m.", r"$560\times5=2800$ m."],
              "2 800 m", 51, "ikki brigada birgalikda necha metr quvur yotqizadi?", fig=crews),
       ],
       qs=[
           num("Quvur bir minutda 6 litr suv beradi. 5 minutda necha litr suv beradi?", 30, r"$6\times5=30$.",
               50, "Quvurdan 1 minutda 6 litr suv oqib chiqadi.", fig=line),
           num("Jo‘mrakdan har soatda 10 litr suv tomadi. Jadvalda 6 soat ostiga necha litr yoziladi?", 60,
               r"$10\times6=60$.", 50, "Tomchilab turgan jo‘mrakdan 1 soatda 10 litr suv oqib chiqadi.", fig=faucet),
           num("Jadvaldagi 8 minutda 320 cm² ishga mos unumdorlik necha kvadrat santimetr/minut?", 40,
               r"$320\div8=40$.", 51, table_quote, fig=table),
           num("Printer 10 minutda 180 sahifa chiqardi. Bir minutda necha sahifa chiqargan?", 18,
               r"$180\div10=18$.", 51, "Printer 10 minutda 180sahifani chop etdi."),
           ch("Qaysi shaklda kamida ikkita simmetriya o‘qi bor?", ["Qizil yulduzda", "Yashil kapalakda", "Binafsha shaklda"],
              "Yulduzning uchlari orqali bir nechta simmetriya o‘qi o‘tkazish mumkin.",
              52, "Ulardan qaysilari bir nechta simmetriya o‘qiga ega?", fig=symmetry),
           num("Chapdagi katta bo‘yalgan shaklning yuzi nechta katak?", 60,
               r"Yuqorida $10\times2=20$, o‘rtada $2\times2=4$, pastda $12\times3=36$ katak. Jami 60.",
               52, "Ularning yuzini kataklar va kvadrat santimetrlarda toping.", fig=cells),
           num("630 litrli akvariumga quvur minutiga 9 litr suv quyadi. Akvarium necha minutda to‘ladi?", 70,
               r"$630\div9=70$ minut.", 52, "Har bir quvur alohida 630 litr hajmli akvariumni qancha vaqtda to‘ldiradi?"),
       ])

figures = pictures(
    (53, "yashil-toglar", (509, 117, 840, 337)),
    (53, "quvur-zanjiri", (123, 410, 833, 588)),
    (53, "unumdorlik-uch-qator", (197, 717, 774, 851)),
    (53, "bosh-unumdorlik-jadvali", (316, 1040, 612, 1114)),
    (54, "referat-jadvali", (153, 220, 721, 332)),
    (54, "tozalashning-ikki-bosqichi", (112, 516, 765, 618)),
    (54, "ikki-teshik-jadvali", (111, 775, 762, 873)),
    (54, "teskari-amallar", (110, 985, 745, 1129)),
    (55, "nilufar", (624, 299, 823, 452)),
    (55, "suvni-asrang-kodi", (146, 574, 753, 867)),
    (55, "daraxt-va-oynalar-jadvali", (149, 1031, 781, 1131)),
)
photo, chain, practice, template, report, clean, leak, inverse, lily, water_code, school = [f["id"] for f in figures]
lesson("Ish jadvali yordamida masalalar", figures=figures,
       cards=[
           card("Ishni jadvalga yozing", r"Unumdorlikni $w$, vaqtni $t$, ish hajmini $A$ ustuniga yozing.",
                53, "Unumdorlikka doir masalalarda shartni jadval yordamida yozish qulay.", figs=[template, practice, photo]),
           card("Ikki xil ish", "Har ishga alohida qator ajrating. Har qatorning ish hajmini hisoblang.",
                53, "ishning ikki bosqichini tavsiflagan hollarda qulaydir.", figs=[leak, school]),
       ],
       examples=[
           ex("Referatni terish", "Madina soatiga 6 sahifa teradi. 18:00 dan 22:00 gacha 30 sahifa terishga ulguradimi?",
              [r"$22-18=4$ soat bor.", r"$6\times4=24$ sahifa. 6 sahifa qoladi."],
              "Yana bir soat kerak", 54, "butun referatni terib tugatishga ulguradimi?", fig=report),
       ],
       qs=[
           num("Quvur zanjirini 18 dan boshlab yeching. Oxirida qaysi son chiqadi?", 16,
               ["Natijalar ketma-ket 33, 30, 150, 15, 8, 96, 100, 4, 56, 80 va 16."],
               53, "Zanjir bo‘ylab yeching 18", fig=chain),
           num("Jadvalning oxirgi qatorida 6 000 ta buyum yasalgan. Vaqt necha soat?", 300,
               r"$6000\div20=300$ soat.", 53, table_quote, fig=practice),
           num("Volontyorlar 20 soatda 2 400 m² tozaladilar. Shu unumdorlikda 840 m² uchun necha soat kerak?", 7,
               [r"Bir soatda $2400\div20=120$ m².", r"$840\div120=7$ soat."],
               54, "bunga qancha vaqt kerak bo‘ladi?", fig=clean),
           num("Ikki teshikdan bir sutkada jami necha litr suv oqadi?", 456,
               r"Bir soatda $7+12=19$ litr. Bir sutkada $19\times24=456$ litr.",
               54, "Bir sutkada necha litr suv isrof bo‘ladi?", fig=leak),
           ch("O‘rtadagi sxemada 36 qo‘shilgan. Orqaga qaytish uchun qaysi amal kerak?",
              ["36 ni ayirish", "36 ni qo‘shish", "36 ga bo‘lish"], r"$72+36=108$. Orqaga qaytish uchun $108-36=72$.",
              54, "Teskari amallarni tanlang va noma‘lum qiymatlarni toping.", fig=inverse),
           num("Nilufar qoplagan maydon har hafta ikki marta ortadi. 8 haftada butun ko‘l qoplanadi. Yarmi necha haftada qoplanadi?", 7,
               r"Butun ko‘l qoplanishidan bir hafta oldin uning yarmi qoplangan. $8-1=7$.",
               55, "Ko‘lning yarmi nilufar guli bilan qoplanishi uchun necha hafta kerak bo‘ladi?", fig=lily),
           ch("Misollarni yeching. Jadvaldagi sonlarga mos harflardan qaysi chaqiriq chiqadi?",
              ["SUVNI ASRANG!", "SUVNI SARANG!", "SUVNI ASRGAN!"],
              ["11 444 S, 50 603 U, 540 V, 3 088 N va 5 578 I.",
               "5 076 A, 11 444 S, 11 900 R, 5 076 A, 3 088 N, 12 271 G va 987 !."],
              55, "Bu yerda qanday chaqiriq yashiringan?", fig=water_code),
       ])

figures = pictures(
    (56, "belgilar-va-kattaliklar", (59, 309, 798, 662)),
    (56, "geologlar-yoli-jadvali", (113, 991, 767, 1121)),
    (57, "bloknot-va-ruchkalar-sxemasi", (209, 302, 714, 390)),
    (57, "tekshirilgan-ishlar-sonli-nuri", (161, 636, 797, 697)),
    (57, "katakli-shakl-yuzi", (125, 896, 825, 1113)),
)
symbols, travel, pens, papers, grid = [f["id"] for f in figures]
lesson("Yakuniy dars: formulalarni qo‘llash", figures=figures,
       cards=[
           card("Harf nimani bildiradi?", r"$v$ tezlikni, $t$ vaqtni, $s$ masofani bildiradi.",
                56, "Berilgan kattaliklar uchun harfiy belgilarni toping.", fig=symbols),
           card("Kataklarni guruhlang", "Shaklni to‘g‘ri to‘rtburchaklarga bo‘ling. Ularning yuzlarini qo‘shing.",
                57, "Ushbu shaklning yuzi va perimetrini toping.", fig=grid),
       ],
       examples=[
           ex("Bitta ruchka", "Bloknot va to‘rtta ruchka 27 000 so‘m turadi. Bloknot 15 000 so‘m. Bitta ruchka qancha turadi?",
              [r"Ruchkalarga $27000-15000=12000$ so‘m ketgan.", r"$12000\div4=3000$ so‘m."],
              "3 000 so‘m", 57, "Bitta ruchka qancha turadi?", fig=pens),
       ],
       qs=[
           ch("Narx uchun qaysi harf ishlatiladi?", ["$p$", "$n$", "$w$"], "Narx odatda p bilan belgilanadi.",
              56, "Berilgan kattaliklar uchun harfiy belgilarni toping.", fig=symbols),
           ch("Jadvalning qaysi ustuni vaqtni bildiradi?", ["$t$", "$s$", "$v$"],
              "Vaqtni t harfi bilan belgilaymiz.", 56, "Jadvalni to‘ldiring. Masalani bosqichlar bo‘yicha yeching.", fig=travel),
           num("Geologlar mashinada 4 soat, otda 2 soat, piyoda 4 soat yurdilar. Jami necha soat?", 10,
               r"$4+2+4=10$ soat.", 56, "Geologlar stansiyaga qancha vaqtda yetib kelishgan?", fig=travel),
           num("Geologlar 75 km/h tezlikda 4 soat, 7 km/h tezlikda 2 soat va 3 km/h tezlikda 4 soat yurishdi. Jami necha kilometr?", 326,
               r"$75\times4+7\times2+3\times4=300+14+12=326$ km.", 56, "Ular qanday masofani bosib o‘tishgan?", fig=travel),
           num("O‘qituvchi bir soatda 15 ta ishni tekshiradi. 4 soatda nechta ishni tekshiradi?", 60,
               r"$15\times4=60$.", 57, "O‘qituvchi bir soatda matematikaga doir 15ta ishni tekshirishi mumkin.", fig=papers),
           num("Bo‘yalgan shaklning yuzi nechta katak?", 180,
               r"Chapdan o‘ngga bo‘laklarning yuzlari $16+48+32+36+16+32=180$.", 57,
               "Ushbu shaklning yuzi va perimetrini toping.", fig=grid),
           num("Bo‘yalgan shaklning perimetri nechta katak tomoniga teng?", 84,
               ["Gorizontal qirralarning jami uzunligi 60 katak tomoni. Tik qirralarniki 24.",
                r"$60+24=84$."], 57, "Ushbu shaklning yuzi va perimetrini toping.", fig=grid),
       ])
raise SystemExit(finish())
