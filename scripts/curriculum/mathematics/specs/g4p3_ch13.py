"""Matematika 4-sinf, 3-qism. 97–98-mavzular, PDF 82–87."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 13, "Kasrlarni birlikdan o‘tib ayirish",
      "grade4/g4p3-ch13-kasrlarni-birlikdan-otib-ayirish.json", first=27)

jeweller = picture(82, "zargar", (486, 128, 807, 309))
tiles = picture(82, "birlikdan-otish-shakllari", (140, 569, 757, 825))
blue = picture(83, "moviy-tosh", (207, 629, 343, 725))
red = picture(83, "qizil-tosh", (581, 622, 691, 722))
gem_key = picture(83, "toshlar-kaliti", (108, 786, 795, 874))
sets = picture(84, "taqinchoq-komplektlari", (96, 168, 727, 312))
tiara = picture(84, "diadema", (550, 401, 793, 486))
tiara_key = picture(84, "diadema-kaliti", (146, 487, 758, 580))
rule_quote = "Agar kamayuvchining kasr qismi ayriluvchining kasr qismidan kichik bo‘lsa"
gem_quote = "Tenglamalarni yeching."
lesson(
    "Kasrlarni birlikdan o‘tib ayirish: zargar",
    figures=[jeweller, tiles, blue, red, gem_key, sets, tiara, tiara_key],
    cards=[
        card("Bir butunni maydalang",
             r"Kasr qismi kichik bo‘lsa, kamayuvchidan bir butunni ajrating. Masalan, $3\frac14$ ni $2\frac54$ deb yozing.",
             82, rule_quote, figs=[tiles["id"], blue["id"], red["id"]]),
        card("Butun va kasr qismlarni ayiring",
             r"$5\frac17$ ni $4\frac87$ ga aylantiring. Endi $4\frac87-2\frac47=2\frac47$.",
             82, "ayriluvchi kasr qismining bo‘laklariga teng bo‘laklarga bo‘lib olish mumkin.",
             figs=[jeweller["id"], tiara["id"]]),
    ],
    examples=[
        ex("Oltin massasi", r"Qotishma $3\frac15$ g. Undagi kumush $1\frac45$ g. Oltin necha gramm?",
           [r"$3\frac15=2\frac65$.", r"$2\frac65-1\frac45=1\frac25$ g."],
           r"$1\frac25$ g", 82, "Qotishmada oltin miqdori qancha?"),
    ],
    qs=[
        num(r"$12\frac48-1\frac68=?$", "10 6/8",
            [r"$12\frac48=11\frac{12}{8}$.", r"$11\frac{12}{8}-1\frac68=10\frac68$."], 83, "3. Hisoblang."),
        num(r"$7\frac2{19}-6\frac7{19}=?$", "14/19",
            [r"$7\frac2{19}=6\frac{21}{19}$.", r"$6\frac{21}{19}-6\frac7{19}=\frac{14}{19}$."], 83, "3. Hisoblang."),
        ch(r"Moviy tosh uchun $(x+2\frac34)-4\frac24=1\frac34$. Tenglamani yeching va jadvaldan tosh nomini toping.",
           ["Topaz", "Zumrad", "Olmos"],
           [r"$x+2\frac34=1\frac34+4\frac24=6\frac14$.",
            r"$x=6\frac14-2\frac34=3\frac24$. Jadvalda bu topaz."],
           83, gem_quote, fig=gem_key["id"]),
        ch(r"Qizil tosh uchun $7\frac16-(x+2\frac56)=1\frac46$. Tenglamani yeching va jadvaldan tosh nomini toping.",
           ["La’l", "Yoqut", "Aleksandrit"],
           [r"$x+2\frac56=7\frac16-1\frac46=5\frac36$.",
            r"$x=5\frac36-2\frac56=2\frac46$. Jadvalda bu la’l."],
           83, gem_quote, fig=gem_key["id"]),
        ch(r"75 ta uzukning $\frac25$ qismi birinchi kuni tayyorlandi. Bu ikkinchi kundagidan 15 ta ko‘p. Uchinchi kuni birinchi kundagicha tayyorlandi. Kunlar bo‘yicha uzuklar sonini tanlang.",
           ["30, 15, 30", "30, 20, 25", "15, 30, 30"],
           [r"Birinchi kuni $75\div5\times2=30$ ta.", "Ikkinchi kuni $30-15=15$ ta, uchinchi kuni 30 ta."],
           83, "zargar har kuni nechtadan uzuk yasagan?"),
        num("Chizmaga ko‘ra, ikki taqinchoq komplektining jami massalari orasidagi farq necha gramm?", "0",
            [r"I komplekt $4\frac8{12}+3\frac5{12}=8\frac1{12}$ g.",
             r"II komplekt $5\frac6{12}+2\frac7{12}=8\frac1{12}$ g. Farq 0 g."],
            84, "Masalani sxema bo‘yicha yeching.", fig=sets["id"]),
        ch("Koddagi ifodani amallar tartibida hisoblang. Har bir natijaga mos harfni oling. Taqinchoq qanday ataladi?",
           ["Diadema", "Diameda", "Diedama"],
           [r"$415\times50=20750$ → D, $20750+12220=32970$ → I, $32970\div15=2198$ → A.",
            r"$801000\div900=890$ → D, $20780-2198=18582$ → E.",
            "$18582+890=19472$ → M, $19472-1208=18264$ → A. So‘z DIADEMA."],
           84, "Rasmdagi taqinchoqning nomini toping.", fig=tiara_key["id"]),
        num("Sirg‘a va zanjir birga 12 g. Zanjir va bilaguzuk 14 g. Bilaguzuk va sirg‘a 16 g. Sirg‘a necha gramm?",
            "7", [r"$12+14+16=42$ g. Har buyum ikki marta sanalgan. Uchovining jami 21 g.",
                  "Zanjir va bilaguzuk 14 g, shuning uchun sirg‘a $21-14=7$ g."],
            84, "Har bir taqinchoqning massasi qanday?"),
        num(r"Zargarning 24 soati bor. U qolipga $9\frac6{10}$ soat, quyishga $6\frac4{10}$ soat va jilolashga $4\frac7{10}$ soat sarfladi. Necha soat qoldi?",
            "3 3/10", [r"Qolip va quyishga $9\frac6{10}+6\frac4{10}=16$ soat.",
                       r"Jami $20\frac7{10}$ soat ketdi. $24-20\frac7{10}=3\frac3{10}$ soat."],
            84, "Zargar uzukni 24 soatda yasashga va‘da berdi."),
    ],
)
helmet = picture(85, "ishchi-kaskasi", (507, 109, 827, 290))
fasteners = picture(85, "mahkamlagichlar", (153, 376, 485, 587))
fastener_key = picture(85, "mahkamlagichlar-kaliti", (578, 361, 776, 587))
gears = picture(85, "shesterna-qutisi", (576, 864, 809, 1013))
production = picture(86, "dastgohlar-jadvali", (106, 870, 785, 1107))
grids = picture(87, "boyalgan-kataklar", (129, 371, 795, 577))
factory_quote = "Jadvalni to‘ldirib, masalani yeching."
fastener_quote = "Har bir noto‘g‘ri kasrga mos aralash kasrni toping."
lesson(
    "Kasrlarni birlikdan o‘tib ayirish: ishchi",
    figures=[helmet, fasteners, fastener_key, gears, production, grids],
    cards=[
        card("Noto‘g‘ri kasrni aralash kasrga aylantiring", r"Suratni maxrajga bo‘ling. Masalan, $21=5\times4+1$, demak $\frac{21}{5}=4\frac15$.",
             85, fastener_quote, figs=[helmet["id"], fastener_key["id"]]),
        card("Avval qavs ichini hisoblang", r"Bu ifodada avval $4\frac57-2\frac67$ ni toping. Keyin $2\frac37$ ni qo‘shing.",
             85, "Amallar tartibiga rioya qilgan holda hisoblang.", fig=gears["id"]),
    ],
    examples=[
        ex("Shesterna qutilari",
           r"12 quti shesterna keldi. $4\frac34$ quti qaytarildi. Keyin $2\frac24$ quti boshqa bo‘limga jo‘natildi. Yig‘uv bo‘limida qancha qoldi?",
           [r"$12-4\frac34=11\frac44-4\frac34=7\frac14$ quti.",
            r"$7\frac14-2\frac24=6\frac54-2\frac24=4\frac34$ quti."],
           r"$4\frac34$ quti", 85, "Yig‘uv bo‘limiga shesterna solingan", fig=gears["id"]),
    ],
    qs=[
        ch(r"Rasmdagi kasrlarni aralash kasrga aylantiring. Kalit: $5\frac15$ — bolt, $6\frac25$ — vint, $4\frac15$ — mix, $3\frac45$ — burama mix, $4\frac35$ — shurup. Chapdan o‘ngga nomlarni tanlang.",
           ["Mix, bolt, shurup, burama mix, vint", "Mix, shurup, bolt, burama mix, vint", "Bolt, mix, shurup, vint, burama mix"],
           [r"Chapdan o‘ngga aralash kasrlar $4\frac15$, $5\frac15$, $4\frac35$, $3\frac45$, $6\frac25$.",
            "Ular mix, bolt, shurup, burama mix va vintga mos keladi."],
           85, fastener_quote, fig=fasteners["id"]),
        num(r"$(4\frac57-2\frac67)+2\frac37=?$", "4 2/7",
            [r"$4\frac57=3\frac{12}{7}$. Qavs ichida $1\frac67$ qoladi.",
             r"$1\frac67+2\frac37=3+\frac97=4\frac27$."],
            85, "Amallar tartibiga rioya qilgan holda hisoblang."),
        num(r"$4\frac34$ quti shesterna qoldi. Yig‘ishga $1\frac34$ quti ketdi. Necha quti qoldi?",
            "3", [r"$4\frac34-1\frac34=3$."], 85, "quti buyum yig‘ishga ishlatildi."),
        num("Bitta detalga 40 daqiqa ketadi. 6 soatda nechta detalga ishlov beriladi?",
            "9", [r"6 soat $6\times60=360$ daqiqa.", r"$360\div40=9$."],
            86, "nechta detalga ishlov berish mumkin?"),
        ch("Birinchi dastgoh 8 soatda 4 480 ta, ikkinchisi undan 160 ta ko‘p buyum tayyorladi. Jadvaldagi dastlabki ish uchun ularning soatlik unumdorligini toping.",
           ["560 va 580", "560 va 540", "580 va 600"],
           [r"Birinchisi $4480\div8=560$.", r"Ikkinchisi $(4480+160)\div8=580$ buyum/soat."],
           86, factory_quote, fig=production["id"]),
        num("Birinchi dastgoh soatiga 560 ta, ikkinchisi 580 ta buyum tayyorlaydi. Birinchisi 08:00 dan 12:00 gacha, ikkinchisi 13:00 dan 18:00 gacha ishladi. Jami nechta buyum tayyorlandi?",
            "5140", [r"Birinchisi 4 soat ishladi. $560\times4=2240$.",
                     r"Ikkinchisi 5 soat ishladi. $580\times5=2900$.", "$2240+2900=5140$."],
            86, factory_quote, fig=production["id"]),
        ch("Rasmdagi binafsha kataklarni sanang. Chapdan o‘ngga bo‘yalgan qismlarni tanlang.",
           [r"$\frac{13}{20}$, $\frac{14}{20}$, $\frac{13}{20}$",
            r"$\frac{14}{20}$, $\frac{13}{20}$, $\frac{13}{20}$",
            r"$\frac{13}{20}$, $\frac{14}{20}$, $\frac{12}{20}$"],
           ["Har shaklda 20 ta katak bor. Binafsha kataklar mos ravishda 13 ta, 14 ta va 13 ta."],
           87, "Rasmlardagi kasrlarni yozing.", fig=grids["id"]),
        num("Qutilar 1 dan 1 000 gacha raqamlandi. 1 raqami jami necha marta yozildi?",
            "301", ["999 gacha 1 raqami birlik, o‘nlik va yuzlik xonalarining har birida 100 martadan yoziladi.",
                    "1 000 da yana bitta 1 bor. $100+100+100+1=301$."],
            87, "Bu konveyer 1 raqamini necha marta muhrlaydi?"),
        num("Qutilar 1 dan 1 000 gacha raqamlandi. 0 raqami jami necha marta yozildi?",
            "192", ["1 dan 999 gacha birlikda 99 ta nol bor. O‘nlikda 90 ta nol bor. Yuzlikda nol yozilmaydi.",
                    "1 000 da yana 3 ta nol bor. $99+90+3=192$."], 87, "0 raqamini-chi?"),
        num("Birinchi dastgoh soatiga 17 ta detalga ishlov beradi. Ikkinchisi undan 3 ta ko‘p. Ular 12 soatda jami nechta detalga ishlov beradi?",
            "444", [r"Ikkinchisi $17+3=20$ ta. Ikkalasi bir soatda $17+20=37$ ta.",
                    r"$37\times12=444$ ta."], 87, "Ular birgalikda 12 soatda nechta detalga ishlov beradi?"),
    ],
)

raise SystemExit(finish())
