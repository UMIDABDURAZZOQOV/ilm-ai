"""Grade 10 charts redrawn from the book's own numbers (page in the comment)."""
from charts import *
G = "geografiya-10/"
# p6
bars(G + "c-davlat-maydoni.webp", [("5 mln dan katta", 6), ("1–5 mln", 23), ("500 ming – 1 mln", 22), ("100–500 ming", 56), ("50–100 ming", 19), ("1–50 ming", 44), ("1 mingdan kichik", 24)],
     " ta", hi="100–500 ming", title="Maydoni (kv. km) bo‘yicha davlatlar soni")
# p7
bars(G + "c-eng-yirik.webp", [("Rossiya", 17.1), ("Kanada", 10.0), ("Xitoy", 9.6), ("AQSH", 9.5), ("Braziliya", 8.5), ("Avstraliya", 7.7), ("Hindiston", 3.3), ("Argentina", 2.8), ("Qozog‘iston", 2.7), ("Jazoir", 2.4)],
     hi="Rossiya", title="Eng yirik davlatlar, mln kv. km")
# p8
lines(G + "c-davlatlar-soni.webp", [1900, 1945, 1990, 2000, 2022], {"": [57, 76, 172, 191, 194]}, title="Dunyodagi mustaqil davlatlar soni", ymin=0)
# p11
bars(G + "c-yim-jon.webp", [("AQSH", 63078), ("Germaniya", 54551), ("Kanada", 48947), ("Fransiya", 46213), ("Buyuk Britaniya", 45329), ("Yaponiya", 42154), ("Italiya", 41279), ("Meksika", 19117), ("Braziliya", 14890), ("Hindiston", 6532)],
     hi=("AQSH", "Germaniya", "Kanada", "Fransiya", "Buyuk Britaniya", "Yaponiya", "Italiya"), title="Kishi boshiga YIM, dollar, 2020-yil (to‘q rang — Katta yettilik)")
# p13
bars(G + "c-boshqaruv.webp", [("Respublika", 151), ("Konstitutsion monarxiya", 38), ("Mutlaq monarxiya", 5)], " ta", hi="Respublika", title="Boshqaruv shakli, 2022-yil")
# p14
bars(G + "c-tuzilish.webp", [("Unitar", 167), ("Federativ", 27)], " ta", hi="Unitar", title="Davlat tuzilishi, 2022-yil")
# p18: reserves divided by yearly output
bars(G + "c-zaxira-yil.webp", [("Ko‘mir", 139), ("Temir rudasi", 76), ("Neft", 58), ("Tabiiy gaz", 48)], " yil", hi="Ko‘mir", title="Zaxira necha yilga yetadi? (2020-yil)")
# p22
bars(G + "c-yer-fondi.webp", [("Unumsiz yerlar", 33), ("O‘rmonlar", 30), ("Yaylovlar", 23), ("Ekin yerlari", 11), ("Shahar, yo‘l, zavod", 3)], "%", hi="Ekin yerlari", title="Dunyo yer fondi")
# p28
lines(G + "c-dunyo-aholisi.webp", [1804, 1927, 1960, 1987, 2011, 2037], {"": [1, 2, 3, 5, 7, 9]}, title="Dunyo aholisi, mlrd kishi (2037 — prognoz)", ymin=0)
# p29
groups(G + "c-qitalar-ulushi.webp", ["Osiyo", "Afrika", "Amerika", "Yevropa", "Avstraliya va\nOkeaniya"], {"2020-yil": [59.5, 17.2, 13.2, 9.6, 0.5], "2050-yil (prognoz)": [55.2, 24.1, 12.6, 7.5, 0.6]}, "%", "Dunyo aholisidagi ulush")
# p30
bars(G + "c-aholi-2020.webp", [("Xitoy", 1434.2), ("Hindiston", 1400.1), ("AQSH", 329.9), ("Indoneziya", 271.7), ("Pokiston", 220.9), ("Braziliya", 211.8), ("Nigeriya", 206.1), ("Bangladesh", 169.8), ("Rossiya", 146.7), ("Meksika", 127.8)],
     hi=("Xitoy", "Hindiston"), title="Aholi, mln kishi, 2020-yil")
# p31
bars(G + "c-zichlik.webp", [("Bangladesh", 1179), ("Dunyo o‘rtachasi", 57), ("Kanada", 3.8), ("Avstraliya", 3.3), ("Mongoliya", 2.2)], hi="Dunyo o‘rtachasi", title="1 kv. km ga necha kishi, 2020-yil")
# p32
groups(G + "c-yosh.webp", ["Yevropa", "Osiyo", "Afrika", "Amerika", "Dunyo"], {"0–14 yosh": [16, 24, 41, 22, 26], "15–64 yosh": [65, 67, 56, 67, 65], "65 va katta": [19, 9, 3, 11, 9]}, "%", "Aholining yosh tarkibi, 2020-yil")
# p37-38
bars(G + "c-dinlar.webp", [("Xristianlik", 2400), ("Islom", 1600), ("Buddizm", 700)], title="Jahon dinlari, mln kishidan ortiq")
# p39
lines(G + "c-shahar-tarix.webp", [1800, 1900, 2000, 2020], {"": [3, 14, 47, 56]}, title="Dunyoda shahar aholisi, %", ymin=0)
# p40
groups(G + "c-urban-mintaqa.webp", ["Shimoliy Amerika", "Lotin Amerikasi", "Yevropa", "Avstraliya va\nOkeaniya", "Osiyo", "Afrika"], {"1950-yil": [64, 41, 51, 62, 16, 14], "2020-yil": [82, 79, 75, 68, 51, 43]}, "%", "Shahar aholisining ulushi")
# p41
bars(G + "c-aglomeratsiya.webp", [("Tokio-Iokogama", 37.8), ("Jakarta", 30.5), ("Dehli", 25), ("Manila", 24.1), ("Seul-Inchxon", 23.5)], hi="Tokio-Iokogama", title="Eng yirik aglomeratsiyalar, mln kishi")
# p46
groups(G + "c-tarmoqlar.webp", ["Rivojlangan", "Rivojlanayotgan"], {"Qishloq xo‘jaligi": [1, 25], "Sanoat": [24, 25], "Xizmatlar": [75, 50]}, "%", "Iqtisodiyot nimadan iborat? 2019-yil")
# p49
bars(G + "c-markazlar.webp", [("Shimoliy Amerika", 26.4), ("Yevropa Ittifoqi", 17.8), ("Xitoy", 16.5), ("Yaponiya", 5.8), ("Hindiston", 3.2), ("MDH davlatlari", 2.5), ("Braziliya", 2.1), ("Boshqa davlatlar", 25.7)], "%", hi="Shimoliy Amerika", title="Dunyo mahsulotidagi ulush, 2019-yil")
# p50
bars(G + "c-tmk.webp", [("Walmart (AQSH)", 523.9), ("Sinopec (Xitoy)", 407), ("State Grid (Xitoy)", 383.9), ("Shell (Niderlandiya–Brit.)", 352.1), ("Volkswagen (Germaniya)", 282.7), ("Toyota (Yaponiya)", 275.3)], hi="Walmart (AQSH)", title="Yillik daromad, mlrd dollar, 2020-yil")
# p53-54
lines(G + "c-neft-osishi.webp", [1950, 1960, 1970, 1980, 2000, 2020], {"": [525, 1060, 2270, 3000, 3590, 4165]}, title="Dunyoda neft qazish, mln t", ymin=0)
bars(G + "c-neft.webp", [("AQSH", 712.7), ("Rossiya", 524.4), ("Saudiya Arabistoni", 519.6), ("Kanada", 252.2), ("Iroq", 202)], hi="AQSH", title="Neft qazish, mln t, 2020-yil")
bars(G + "c-gaz.webp", [("AQSH", 914.6), ("Rossiya", 638.5), ("Eron", 250.8), ("Xitoy", 194), ("Qatar", 171.3)], hi="AQSH", title="Gaz qazish, mlrd kub metr, 2020-yil")
# p55
bars(G + "c-elektr.webp", [("Xitoy", 7.8), ("AQSH", 4.3), ("Hindiston", 1.6), ("Rossiya", 1.1), ("Yaponiya", 1.0)], hi="Xitoy", title="Elektr energiyasi, trln kVt·soat, 2020-yil")
# p56-58
groups(G + "c-polat.webp", ["Xitoy", "Hindiston", "Yaponiya", "AQSH", "Rossiya"], {"2000-yil": [128, 27, 106, 102, 59], "2018-yil": [928, 109, 104, 87, 74]}, title="Po‘lat, mln t")
bars(G + "c-boksit.webp", [("Xitoy", 86.5), ("Avstraliya", 81.7), ("Braziliya", 30.7), ("Gvineya", 19.7), ("Hindiston", 14.9)], hi="Xitoy", title="Boksit qazish, mln t, 2019-yil")
bars(G + "c-alyuminiy.webp", [("Xitoy", 36), ("Rossiya", 3.7), ("Hindiston", 3.6), ("Kanada", 2.9), ("BAA", 2.7), ("Avstraliya", 1.6)], hi="Xitoy", title="Alyuminiy eritish, mln t, 2019-yil")
groups(G + "c-avtomobil.webp", ["Xitoy", "AQSH", "Yaponiya", "Germaniya"], {"2000-yil": [2.1, 12.8, 10.1, 5.5], "2018-yil": [27.8, 11.3, 9.7, 5.1]}, title="Avtomobil, mln dona")
# p59
bars(G + "c-bugdoy.webp", [("Xitoy", 131), ("Hindiston", 100), ("Rossiya", 72), ("AQSH", 51), ("Fransiya", 36)], hi="Xitoy", title="Bug‘doy, mln t, 2018-yil")
# p61
bars(G + "c-qoramol.webp", [("Hindiston", 299), ("Braziliya", 215), ("AQSH", 94.3), ("Xitoy", 90.5), ("Pokiston", 84.9)], hi="Hindiston", title="Qoramol, mln bosh, 2018-yil")
bars(G + "c-qoy.webp", [("Xitoy", 164), ("Avstraliya", 70.1), ("Hindiston", 61.7), ("Nigeriya", 43), ("Sudan", 40.8)], hi="Xitoy", title="Qo‘ylar, mln bosh, 2018-yil")
# p66
groups(G + "c-savdo.webp", ["Xitoy", "AQSH", "Germaniya", "Yaponiya", "Fransiya"], {"Eksport": [2590.6, 1430.2, 1385.8, 641.3, 488.5], "Import": [2055.6, 2405.4, 1173.2, 635.4, 582.8]}, title="Tashqi savdo, mlrd dollar, 2020-yil")
# p91
bars(G + "c-rossiya-tok.webp", [("Issiqlik (IES)", 64), ("Atom (AES)", 19), ("Suv (GES)", 17)], "%", hi="Issiqlik (IES)", title="Rossiyada tok nimadan olinadi? 2020-yil")
# p76-85
bars(G + "c-yevropa-aholi.webp", [("Rossiya", 146.7), ("Germaniya", 83.3), ("Buyuk Britaniya", 67.2), ("Fransiya", 64.9), ("Italiya", 60.3)], hi="Rossiya", title="Aholi, mln kishi, 2020-yil")
# 6-bob
T = "Aholi jon boshiga mahsulot, ming dollar, 2020-yil"
bars(G + "c-osiyo-yim.webp", [("Indoneziya", 3302), ("Turkiya", 2546), ("Eron", 1326), ("Pokiston", 1209), ("Vetnam", 1061), ("Filippin", 919)], hi="Indoneziya", title="Yalpi ichki mahsulot, mlrd dollar, 2020-yil")
bars(G + "c-otish-yim.webp", [("Qozog‘iston", 26.6), ("Turkmaniston", 16.5), ("Gruziya", 14.8), ("Ozarbayjon", 14.5), ("Armaniston", 13.3), ("Mongoliya", 12.1), ("O‘zbekiston", 7.8), ("Qirg‘iziston", 5.0), ("Tojikiston", 3.9)], hi="O‘zbekiston", title=T)
bars(G + "c-qozoq-millat.webp", [("Qozoqlar", 68.5), ("Ruslar", 18.9), ("O‘zbeklar", 3.2), ("Uyg‘urlar", 1.5), ("Ukrainlar", 1.4), ("Tatarlar", 1.1), ("Nemislar", 0.9), ("Boshqalar", 4.5)], "%", hi="Qozoqlar", title="Qozog‘iston aholisi, 2020-yil")
bars(G + "c-qoshni-aholi.webp", [("Qozog‘iston", 18.7), ("Tojikiston", 9.4), ("Qirg‘iziston", 6.6), ("Turkmaniston", 6.0)], hi="Qozog‘iston", title="Aholi, mln kishi, 2020-yil")
bars(G + "c-qoshni-maydon.webp", [("Qozog‘iston", 2724.9), ("Turkmaniston", 491.2), ("Qirg‘iziston", 199.9), ("Tojikiston", 141.4)], hi="Qozog‘iston", title="Maydon, ming kv. km")
bars(G + "c-osiyo-shahar.webp", [("Koreya Respublikasi", 80), ("Turkiya", 76), ("Eron", 75), ("Xitoy", 61), ("Pokiston", 37), ("Hindiston", 35), ("Afg‘oniston", 25)], "%", hi="Koreya Respublikasi", title="Shahar aholisi ulushi, 2020-yil")
bars(G + "c-uch-davlat.webp", [("Pokiston", 220.9), ("Eron", 84.2), ("Afg‘oniston", 38.9)], hi="Pokiston", title="Aholi, mln kishi, 2020-yil")
bars(G + "c-xitoy-ulush.webp", [("Choy", 41.2), ("Tuxum", 39.6), ("Sholi", 27.4), ("Kartoshka", 26.3), ("Go‘sht", 25.7), ("Meva", 24.3), ("Makkajo‘xori", 22.4), ("Jun", 19.9), ("Bug‘doy", 17.9)], "%", hi="Choy", title="Dunyo hosilida Xitoy ulushi, 2018-yil")
# 7-bob
bars(G + "c-afrika-aholi.webp", [("Nigeriya", 206.1), ("Efiopiya", 115), ("Misr", 100.8), ("KDR", 89.6), ("Tanzaniya", 59.7), ("JAR", 59.6), ("Keniya", 53.5)], hi="Nigeriya", title="Aholi, mln kishi, 2020-yil")
bars(G + "c-afrika-bola.webp", [("Niger", 7.1), ("KDR", 6.2), ("Germaniya", 1.6), ("Yaponiya", 1.3)], hi="Niger", title="Bir ayolga nechta bola to‘g‘ri keladi? 2020-yil")
groups(G + "c-jar.webp", ["15 yoshgacha", "64 yoshdan katta", "Shahar aholisi"], {"JAR": [29, 6, 67], "Afrika": [41, 3, 43]}, "%", "JAR va butun Afrika, 2020-yil")
bars(G + "c-aqsh-energiya.webp", [("Neft", 39), ("Tabiiy gaz", 32), ("Ko‘mir", 12), ("Atom", 8), ("Quyosh, shamol", 6), ("Suv", 3)], "%", hi="Neft", title="AQSH energiyani nimadan oladi? 2019-yil")
bars(G + "c-tort-davlat.webp", [("AQSH", 329.9), ("Braziliya", 211.8), ("Kanada", 38.2), ("Avstraliya", 25.8)], hi="AQSH", title="Aholi, mln kishi, 2020-yil")
bars(G + "c-tort-shahar.webp", [("Braziliya", 87), ("Avstraliya", 86), ("AQSH", 82), ("Kanada", 81)], "%", hi="Braziliya", title="Shahar aholisi ulushi, 2020-yil")
