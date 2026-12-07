"""Matematika 3-sinf, 4-qism. 121–124-mavzular, PDF 35–46."""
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


start("math-uz-g3-p4", 4, "Narx, miqdor, qiymat", "grade3/g3p4-ch04-narx-miqdor-qiymat.json", first=11)
figures = pictures(
    (35, "iqtisodiyot", (511, 108, 844, 328)),
    (35, "tortta-xarid", (149, 389, 728, 741)),
    (36, "mevalar-massasi-sxemasi", (129, 482, 757, 651)),
    (36, "raqam-kataklari", (116, 737, 765, 843)),
    (36, "cost-va-price-kodlari", (120, 952, 733, 1142)),
    (37, "oyinchoq-narxlari-diagrammasi", (145, 185, 820, 527)),
)
photo, foods, mass, digits, cipher, chart = [f["id"] for f in figures]
missing = "Tushirib qoldirilgan raqamlarni toping."
cipher_quote = "nima uchun qiymat С harfi bilan, narx esa p harfi bilan belgilanishini bilib oling."
lesson("Narx, miqdor, qiymat", figures=figures,
       cards=[
           card("Narx", "Narx bitta buyum, bir kilogramm yoki bir metr uchun qancha to‘lashni ko‘rsatadi.",
                35, "Mahsulot narxi - bu mahsulot birligi uchun", figs=[photo, foods]),
           card("Qiymat", "Qiymat butun xarid uchun to‘lanadigan pul. Bir xil tovarlarning qiymatini topish uchun narxni miqdorga ko‘paytiring.",
                35, "pulning umumiy miqdori.", fig=chart),
       ],
       examples=[
           ex("Ikki quti choy", "3 quti choy 51 000 so‘m. 2 quti choy qanday narxda tushadi?",
              [r"Bir quti $51000\div3=17000$ so‘m.", r"Ikki quti $17000\times2=34000$ so‘m."],
              "34 000 so‘m", 36, "3 quti choy uchun 51 000 so‘m to‘landi."),
       ],
       qs=[
           num("Rasmda 8 kg kartoshka bor. Jami necha so‘m turadi?", 56000,
               r"Bir kilogramm 7 000 so‘m. $8\times7000=56000$.", 35, "Har bir xarid qancha turishini aniqlang.", fig=foods),
           num("Sxemadan uch guruhning jami massasini kilogrammda toping.", 1059,
               [r"Rezavor 223 kg. Ho‘l meva $223\times2=446$ kg. Sabzavot $223+167=390$ kg.",
                r"$223+446+390=1059$ kg."], 36, "Masalani sxema bo‘yicha yeching.", fig=mass),
           num("Chapdagi qo‘shishda birinchi qo‘shiluvchining birliklar xonasidagi bo‘sh katakka qaysi raqam tushadi?", 9,
               "Birliklar qo‘shilganda natija 3 bilan tugaydi. 4 ga 9 qo‘shilsa, 13 chiqadi.", 36, missing, fig=digits),
           num("O‘rtadagi ayirishda ayiruvchining o‘nliklar xonasidagi bo‘sh katakka qaysi raqam tushadi?", 2,
               r"Birliklarda 6 dan 0 ayiriladi va qarz olinmaydi. O‘nliklarda $7-2=5$.", 36, missing, fig=digits),
           ch("Birinchi ifodani hisoblang. Natijalarga mos harflardan qaysi so‘z chiqadi?",
              ["COST", "COTS", "CSOT"], "1 603 C, 84 959 O, 57 324 S va 27 635 T.",
              36, cipher_quote, fig=cipher),
           ch("Ikkinchi ifodada qavsdan boshlang. Natijalarga mos harflar qaysi so‘zni beradi?",
              ["PRICE", "PRIEC", "PIRCE"], "161 P, 289 R, 4 I, 1 156 C va 68 E.",
              36, cipher_quote, fig=cipher),
           num("Diagrammaga qarang. Ikki qo‘g‘irchoq va bir koptok necha so‘m turadi?", 64000,
               r"Qo‘g‘irchoq 26 000 so‘m, koptok 12 000 so‘m. $26000\times2+12000=64000$.",
               37, "U qancha pul to‘plashi kerak?", fig=chart),
           num("18 quti sharbat 135 000 so‘m turadi. Bir quti necha so‘m?", 7500,
               r"$135000\div18=7500$.", 37, "Bir quti sharbatning narxi qancha?"),
       ])

figures = pictures(
    (38, "pul-almashish", (473, 119, 804, 307)),
    (38, "goz-va-olma-sonli-nuri", (127, 506, 759, 640)),
    (38, "goz-narxi-jadvali", (119, 757, 757, 847)),
    (38, "qiymat-formulasi-sxemasi", (266, 992, 686, 1069)),
    (39, "qiymat-uchta-bosh-katak", (208, 168, 750, 300)),
    (39, "qadimgi-savdo-kodi", (129, 869, 828, 1143)),
    (40, "tanga-algoritmi", (128, 223, 791, 442)),
    (40, "oyin-tangalari", (139, 541, 728, 622)),
    (40, "barter-kodi", (126, 851, 788, 1006)),
)
photo, exchange, geese, scheme, table, old_trade, flow, coins, barter = [f["id"] for f in figures]
value_table = "Qiymat formulasidan foydalanib, noma‘lum kattaliklarni toping."
lesson("Qiymat formulasi va ayirboshlash", figures=figures,
       cards=[
           card("Miqdor va qiymat", r"Narx $p$, miqdor $n$, qiymat $C$. Qiymatni $C=p\times n$ deb toping.",
                38, "Qiymat formulasi: С = p ■ n", figs=[scheme, photo]),
           card("Tovar ayirboshlash", "Tovarni boshqa tovarga almashtirish mumkin. Bu misolda bitta g‘ozga beshta olma berilgan.",
                38, "Odamlar o‘z tovarlarini boshqa turdagi tovarlarga almashtirishgan.", fig=exchange),
       ],
       examples=[
           ex("Kiyim xaridi", "Mayka 90 000 so‘m. Ko‘ylak 20 000 so‘m qimmat. Paypoq 7 000 so‘m. Mayka, ko‘ylak va 3 juft paypoq qancha turadi?",
              [r"Ko‘ylak $90000+20000=110000$ so‘m.", r"$90000+110000+3\times7000=221000$."],
              "221 000 so‘m", 39, "Barcha xarid uchun qancha to‘langan?"),
       ],
       qs=[
           num("Bir g‘oz 300 000 so‘m. Jadvalda 4 ta g‘oz uchun qancha so‘m yoziladi?", 1200000,
               r"$300000\times4=1200000$.", 38, "g‘oz 300000 so‘m tursa", fig=geese),
           num("Jadvalda 8 metr uchun 160 000 so‘m to‘langan. Bir metr necha so‘m?", 20000,
               r"$160000\div8=20000$.", 39, value_table, fig=table),
           num("Jadvalning oxirgi qatorida necha kilogramm sotib olingan?", 6,
               r"$72000\div12000=6$ kg.", 39, value_table, fig=table),
           ch("Kakao donachalari yonidagi ifodani hisoblang. Natija qaysi mamlakatga mos?",
              ["Meksika", "Yaponiya", "Islandiya"], r"$734+(922+266)=1922$. Bu Meksikaga mos.",
              39, "Ilgari turli xil qimmatbaho buyumlar pul vazifasini bajargan.", fig=old_trade),
           ch("Har bir sonni sxema bo‘yicha hisoblang. Natijalarni kichigidan kattasiga qo‘ying. Qaysi so‘z chiqadi?",
              ["TANGA", "TAGNA", "TANAG"], "Kichigidan kattasiga 2 080 T, 2 360 A, 2 945 N, 3 430 G va 3 440 A.",
              40, "Amallarni algoritm bo‘yicha bajaring.", fig=flow),
           ch("Har bir tangadan bittadan bor. 29 tangalik stikerlarni qaysi tangalar bilan olasiz?",
              ["16, 8, 4, 1", "16, 8, 4, 2", "16, 8, 2, 1"], r"$16+8+4+1=29$.",
              40, "stikerlar - 29 tanga", fig=coins),
           ch("Hisoblang. Jadval tartibida harflardan qaysi so‘z chiqadi?",
              ["BARTER", "BARRET", "BARTRE"], "9 784 B, 9 480 A, 9 251 R, 9 854 T, 9 881 E, 9 251 R.",
              40, "Pul ishlatmasdan tovarni tovarga almashtirish qanday ataladi?", fig=barter),
       ])

figures = pictures(
    (41, "metall-tangalar", (525, 115, 859, 304)),
    (41, "oltin-va-kumush-sonli-nuri", (190, 418, 844, 542)),
    (41, "sigir-xaridi-sxemasi", (176, 712, 692, 820)),
    (41, "qilich-xaridi-sxemasi", (179, 877, 685, 961)),
    (41, "ton-xaridi-sxemasi", (224, 1020, 742, 1123)),
    (42, "dinor-va-dirham-kodi", (54, 392, 661, 649)),
    (42, "pirog-va-kulcha-sxemasi", (227, 758, 481, 840)),
    (42, "kiyimlar-va-kupyurlar", (20, 935, 707, 1120)),
    (43, "vaqtni-taqqoslash", (155, 150, 729, 216)),
    (43, "pallali-tarozi", (638, 640, 829, 716)),
    (43, "stol-va-stul-puli", (350, 999, 611, 1097)),
)
photo, line, cattle, swords, coats, cipher, pie, clothes, times, scale, furniture = [f["id"] for f in figures]
lesson("Tangalar bilan qiymat masalalari", figures=figures,
       cards=[
           card("Oltin va kumush", "Bu masalada bitta oltin tangaga 12 ta kumush tanga beriladi.",
                41, "Bitta oltin tangani 12ta kumush tangaga almashtirish mumkin.", figs=[line, photo]),
           card("Bir buyum narxi", "Jami qiymatni buyumlar soniga bo‘ling. Bir buyumning narxi chiqadi.",
                41, "Bitta qilichning narxi qancha bo‘lgan?", figs=[swords, clothes, times, furniture]),
       ],
       examples=[
           ex("Kulcha narxi", "Katta pirog va 4 ta kulcha uchun 152 000 so‘m to‘landi. Pirog 120 000 so‘m. Bitta kulcha necha so‘m?",
              [r"Kulchalar $152000-120000=32000$ so‘m.", r"Bittasi $32000\div4=8000$ so‘m."],
              "8 000 so‘m", 42, "bitta kulcha qancha turadi?", fig=pie),
       ],
       qs=[
           num("Bitta oltin tanga 12 ta kumush tangaga teng. 5 ta oltin tanga necha kumush tanga bo‘ladi?", 60,
               r"$5\times12=60$.", 41, "5ta oltin tanga uchun-chi?", fig=line),
           num("Sxemadagi 5 ta sigirning jami qiymati necha tanga?", 250,
               r"$50\times5=250$.", 41, "5ta sigirga qancha tanga berilishi kerak?", fig=cattle),
           num("Sxema bo‘yicha 180 tangaga nechta zarbof to‘n olasiz?", 30,
               r"$180\div6=30$.", 41, "nechta zarbof to‘n sotib olish mumkin?", fig=coats),
           ch("Hisoblab, jadvaldagi sonlar tartibida harflarni o‘qing. Qaysi tanga nomlari chiqadi?",
              ["DINOR va DIRHAM", "DIRHAM va DINOR", "DINOR va DIRMAH"],
              ["Birinchi qator 62 007 D, 62 120 I, 67 969 N, 59 865 O, 61 206 R.",
               "Ikkinchi qator 62 007 D, 62 120 I, 61 206 R, 58 154 H, 62 894 A, 63 155 M."],
              42, "tangalar qadimda qanday atalganini toping.", fig=cipher),
           num(r"$500\div(t-24)=25$. $t$ ni toping.", 44,
               [r"$t-24=500\div25=20$.", r"$t=20+24=44$."], 43, "Tenglamalardan birini tanlang va uni tekshirish bilan yeching."),
           num("Usta 12 ta qo‘g‘irchoqni 35 tangadan sotsa, necha tanga oladi?", 420,
               r"$12\times35=420$ tanga.", 43, "Agar u hamma qo‘g‘irchoqlami sotsa"),
           ch("100 g li tosh bilan pallali tarozida ketma-ket to‘rtta don uyumi tortiladi. Qaysi uyumlarni qo‘shsak 1 500 g chiqadi?",
              ["100, 200, 400 va 800 g", "100, 200, 300 va 400 g", "100, 200, 400 va 700 g"],
              ["Avval 100 g don torting. Tosh va shu donni bir pallaga qo‘yib 200 g torting.",
               "Tosh bilan tortilgan donlarni birga ishlatib, keyin 400 g, so‘ng 800 g torting. Jami 1 500 g."],
              43, "U 4 marta tortishda 1 500g donni torta oladimi?", fig=scale),
       ])

figures = pictures(
    (44, "uch-xil-banknot", (471, 108, 802, 327)),
    (44, "banknotlar-toplami", (119, 386, 750, 499)),
    (44, "narx-miqdor-qiymat-jadvali", (160, 772, 698, 904)),
    (44, "uch-ustunli-bosh-jadval", (282, 1046, 578, 1121)),
    (45, "suv-xaridi-jadvali", (205, 174, 753, 276)),
    (45, "grechka-va-guruch-jadvali", (166, 426, 783, 546)),
    (45, "oq-va-devzira-guruch", (573, 612, 826, 724)),
    (45, "ikki-guruch-narxi-jadvali", (153, 722, 795, 823)),
    (45, "yigindi-va-ayirma-kartalari", (127, 938, 822, 1122)),
    (46, "qaytim-uchun-banknotlar", (135, 233, 739, 326)),
    (46, "xitoy-kodi", (130, 876, 721, 973)),
)
photo, piles, table, empty, water, cereals, rice, rice_prices, cards, bills, china = [f["id"] for f in figures]
lesson("Jadvaldan xarid qiymatini topish", figures=figures,
       cards=[
           card("Jadvalni to‘ldiring", "Narx, miqdor va qiymatni alohida ustunlarga yozing. Yetishmagan sonni formula bilan toping.",
                44, "Qiymatga doir masalalarda shartni jadvallar yordamida yozish qulay.", figs=[empty, photo, cereals, rice]),
           card("Bir xil qiymat, turli narx", "Bir xil pulga turli miqdorda mahsulot olish mumkin. Bir kilogramm narxini topib, narxlarni taqqoslang.",
                45, "1 kg devzira guruch 1 kg oq guruchdan qancha qimmat?", fig=rice_prices),
       ],
       examples=[
           ex("Suv va qaytim", "Bir shisha suv 3 000 so‘m. 20 000 so‘mga eng ko‘pi bilan nechta shisha olish mumkin? Qaytim qancha?",
              [r"6 shisha $6\times3000=18000$ so‘m. 7 shisha uchun pul yetmaydi.", r"$20000-18000=2000$ so‘m qaytim."],
              "6 shisha, 2 000 so‘m qaytim", 45, "Qancha qaytim qaytadi?", fig=water),
       ],
       qs=[
           num("Birinchi to‘plamda 50 000 so‘mlikdan 70 ta bor. Jami necha so‘m?", 3500000,
               r"$50000\times70=3500000$.", 44, "Har bir to‘plamda qancha pul borligini hisoblang.", fig=piles),
           num("Jadvalda 12 dona buyum 720 000 so‘m turadi. Bitta buyumning narxi necha so‘m?", 60000,
               r"$720000\div12=60000$.", 44, value_table, fig=table),
           num("600 000 so‘mga 24 kg oq guruch yoki 10 kg devzira olinadi. 1 kg devzira necha so‘m qimmatroq?", 35000,
               [r"Kilogramm narxlari $600000\div24=25000$ va $600000\div10=60000$.", r"$60000-25000=35000$."],
               45, "1 kg devzira guruch 1 kg oq guruchdan qancha qimmat?", fig=rice_prices),
           num("Kartochkalarning chap yuqorisidagi yig‘indini toping. Dastlab 128 769 va 337 114 yig‘indisi 465 883 edi.", 465884,
               "Birinchi qo‘shiluvchi 1 ga oshgan. Yig‘indi ham 1 ga oshadi.",
               45, "128769 + 337114 = 465883 ekanini bilgan holda", fig=cards),
           num("Muqovalar 12 000 so‘m. 4 ta qalamning har biri 1 500 so‘m. 50 000 so‘mlik kupyuradan necha so‘m qaytim olinadi?", 32000,
               [r"Xarid $12000+4\times1500=18000$ so‘m.", r"$50000-18000=32000$ so‘m."],
               46, "har biridan qancha qaytim oladi?", fig=bills),
           ch("Ikkala ko‘paytuvchi ham 3 marta oshirilsa, ko‘paytma nima bo‘ladi?",
              ["9 marta ortadi", "6 marta ortadi", "3 marta ortadi"], r"$3\times3=9$ marta ortadi.",
              46, "har bir ko‘paytuvchi 3 marta orttirilsa"),
           ch("Avval qavsni hisoblang. Natijalarga mos harflardan qaysi davlat nomi chiqadi?",
              ["XITOY", "XIYOT", "XOTIY"], "64 X, 791 200 I, 1 350 T, 86 400 O va 704 800 Y.",
              46, "Pul tarixidagi eng katta banknot qaysi davlatda bo‘lgan?", fig=china),
       ])
raise SystemExit(finish())
