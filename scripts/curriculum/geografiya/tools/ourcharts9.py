"""Grade 9 charts redrawn from the book's own numbers (page in the comment)."""
from charts import *
G = "geografiya-9/"
# p33
bars(G + "c-oltin.webp", [("Avstraliya", 9800), ("JAR", 6000), ("O‘zbekiston", 5990), ("Rossiya", 5500), ("AQSH", 3000),
     ("Indoneziya", 2500), ("Braziliya", 2400), ("Peru", 2300), ("Kanada", 2200), ("Xitoy", 2000)], " t", hi="O‘zbekiston", title="Oltin zaxirasi, 2024-yil")
# p47
bars(G + "c-suv-sarfi.webp", [("Qishloq xo‘jaligi", 91), ("Maishiy-kommunal", 4.5), ("Sanoat", 2), ("Boshqa tarmoqlar", 1.3), ("Baliqchilik", 1.2)],
     "%", hi="Qishloq xo‘jaligi", title="Suv qayerga ketadi?")
# p51
lines(G + "c-aholi-soni.webp", [1950, 1960, 1970, 1980, 1990, 2000, 2010, 2025], {"": [6.2, 8.4, 11.8, 15.8, 20.2, 24.5, 28.0, 37.5]}, title="O‘zbekiston aholisi, mln kishi")
# p52
groups(G + "c-tabiiy-kopayish.webp", [2020, 2022, 2024], {"Tug‘ilgan": [841.8, 932.2, 926.4], "Vafot etgan": [175.6, 172.1, 174.4]}, title="Ming kishi")
# p53
groups(G + "c-migratsiya.webp", [2020, 2021, 2022, 2023, 2024], {"Ketgan": [13648, 20140, 8790, 17336, 10842], "Kelgan": [1105, 1875, 2291, 2955, 2229]}, title="Kishi")
# p54
bars(G + "c-yosh-tarkibi.webp", [("Ishlash yoshidan kichik", 32), ("Ishlash yoshida", 56), ("Nafaqa yoshida", 12)], "%", hi="Ishlash yoshida", title="Aholi yoshi, 2025-yil")
# p55
AGES = ["85+", "80–84", "75–79", "70–74", "65–69", "60–64", "55–59", "50–54", "45–49", "40–44", "35–39", "30–34", "25–29", "20–24", "15–19", "10–14", "5–9", "0–4"]
W = [52.7, 97.4, 190.0, 345.7, 554.9, 751.9, 804.1, 929.7, 1040.8, 1234.4, 1495.6, 1570.0, 1404.9, 1240.4, 1437.8, 1570.0, 1749.5, 2168.9]
M = [27.8, 63.1, 141.3, 277.4, 480.4, 668.1, 733.9, 901.1, 1025.8, 1233.3, 1519.7, 1623.8, 1470.6, 1305.6, 1520.8, 1687.1, 1900.3, 2324.4]
pyramid(G + "c-piramida.webp", AGES, W, M, ("Ayollar", "Erkaklar"), title="Yosh-jins piramidasi, 2025-yil, ming kishi")
# p56-57: population divided by area
bars(G + "c-zichlik.webp", [("Andijon", 805), ("Farg‘ona", 613), ("Namangan", 421), ("Xorazm", 336), ("Samarqand", 256), ("Sirdaryo", 217), ("Toshkent v.", 205),
     ("Surxondaryo", 147), ("Qashqadaryo", 127), ("Jizzax", 72), ("Buxoro", 52), ("Qoraqalpog‘iston", 12), ("Navoiy", 10)], title="1 kv. km ga necha kishi, 2025-yil")
# p59
bars(G + "c-shaharlar.webp", [("Toshkent", 3112.8), ("Namangan", 713.4), ("Samarqand", 567), ("Andijon", 492.4), ("Nukus", 341.9), ("Farg‘ona", 328.4), ("Qo‘qon", 304.6), ("Qarshi", 293.2)], hi="Toshkent", title="Aholi, ming kishi, 2025-yil")
# p61
lines(G + "c-shahar-ulushi.webp", [1940, 1970, 1991, 2010, 2025], {"": [24.5, 36.6, 40.4, 51.5, 51.0]}, title="O‘zbekistonda shahar aholisi, %", ymin=0)
lines(G + "c-dunyo-shahar.webp", [1800, 1900, 1950, 2000, 2024], {"": [3, 14, 29, 47, 58]}, title="Dunyoda shahar aholisi, %", ymin=0)
# p68: people who came minus people who left, 2024
bars(G + "c-kelgan-shahar.webp", [("Toshkent shahri", 92145), ("Toshkent v.", 32434), ("Farg‘ona", 13362), ("Samarqand", 13330), ("Navoiy", 12341), ("Namangan", 3314)], hi="Toshkent shahri", title="2024-yilda ko‘chib kelganlar, kishi")
# p75
groups(G + "c-yaim.webp", ["Xizmatlar", "Sanoat", "Qishloq xo‘jaligi", "Qurilish"], {"2020": [41.3, 27.1, 23.0, 8.6], "2024": [48.1, 26.1, 18.5, 7.3]}, "%", title="YIM tarkibi")
# p82
lines(G + "c-gaz.webp", [2018, 2019, 2020, 2021, 2022, 2023, 2024], {"": [61.6, 60.5, 49.8, 53.8, 51.7, 46.7, 41.5]}, title="Tabiiy gaz, mlrd kub m", ymin=0)
# p85
bars(G + "c-elektr.webp", [("2010", 52.0), ("2020", 66.5), ("2022", 74.3), ("2023", 78.0), ("2024", 82.7)], hi="2024", title="Elektr energiyasi, mlrd kVt·soat")
# p98
bars(G + "c-avto.webp", [("2017", 140.2), ("2018", 220.7), ("2019", 271.1), ("2020", 280.1), ("2021", 236.7), ("2022", 335.3), ("2023", 421.4), ("2024", 430.1)], hi="2024", title="Yengil avtomobillar, ming dona")
# p108-109
groups(G + "c-dehqonchilik.webp", ["Sabzavot", "Don", "Kartoshka", "Meva", "Paxta", "Poliz", "Uzum"], {"2017": [10.2, 7.3, 2.8, 2.6, 2.9, 2.0, 1.6], "2024": [12.0, 8.9, 3.7, 3.3, 3.0, 2.7, 1.8]}, title="Hosil, mln tonna")
groups(G + "c-chorva.webp", ["Parranda", "Qo‘y va echki", "Qoramol"], {"2017": [74.9, 20.6, 12.5], "2024": [106.6, 24.6, 14.4]}, title="Mollar soni, mln bosh")
# p110
rings(G + "c-tyunen.webp", ["Shahar", "Sabzavot, sut", "Bug‘doy, paxta", "Yaylov, chorva"], title="Shahar atrofidagi halqalar")
# p116
bars(G + "c-yuk.webp", [("Avtomobil", 91), ("Temiryo‘l", 4.9), ("Quvur", 4.1)], "%", hi="Avtomobil", title="Tashilgan yuk, 2024-yil")
bars(G + "c-yuk-aylanma.webp", [("Quvur", 35.6), ("Avtomobil", 34), ("Temiryo‘l", 30.1), ("Havo", 0.3)], "%", title="Yuk aylanmasi (yuk × masofa), 2024-yil")
# p123-125
groups(G + "c-savdo.webp", ["2020", "2024"], {"Eksport": [15.1, 27.3], "Import": [21.2, 39.9]}, title="Mlrd AQSH dollari")
bars(G + "c-hamkorlar.webp", [("Xitoy", 18.9), ("Rossiya", 17.6), ("Qozog‘iston", 6.5), ("Turkiya", 4.5), ("Koreya", 3.0), ("Germaniya", 1.8)], "%", title="Tashqi savdodagi ulushi, 2024-yil")
bars(G + "c-eksport.webp", [("Xizmatlar", 27.8), ("Oltin", 27.4), ("To‘qimachilik", 10.4), ("Oziq-ovqat", 8.9), ("Kimyo", 6.7), ("Rangli metall", 5.2), ("Energiya, neft", 4.8), ("Mashinalar", 4.5)], "%", title="Eksport tarkibi, 2024-yil")
bars(G + "c-import.webp", [("Mashina, uskuna", 37.7), ("Kimyo", 13.7), ("Xizmatlar", 11.7), ("Oziq-ovqat", 10.8), ("Energiya, neft", 9.9), ("Qora metall", 6.0)], "%", hi="Mashina, uskuna", title="Import tarkibi, 2024-yil")
# p128-129: salted area / irrigated area
bars(G + "c-shorlangan.webp", [("Xorazm", 99), ("Sirdaryo", 96), ("Buxoro", 85), ("Navoiy", 78), ("Jizzax", 74), ("Qoraqalpog‘iston", 71), ("Qashqadaryo", 43), ("Surxondaryo", 29), ("Farg‘ona", 23), ("Namangan", 8), ("Toshkent v.", 2), ("Andijon", 2), ("Samarqand", 2)], "%", title="Sho‘rlangan sug‘oriladigan yer ulushi, 2024-yil")
# p132
lines(G + "c-orol-maydoni.webp", [1960, 1970, 1980, 1990, 2000, 2009, 2014], {"Maydon": [68.9, 58.9, 49.2, 36.5, 25.5, 10, 7.7]}, title="Orol dengizi maydoni, ming km²", ymin=0)
lines(G + "c-orol-shorligi.webp", [1960, 1970, 1980, 1990, 2000, 2009, 2014], {"Sho‘rlik": [10, 11, 16, 30, 60, 100, 150]}, title="Orol suvining sho‘rligi, ‰", ymin=0)
# p133-134
bars(G + "c-sayyohlar.webp", [("2022", 5.2), ("2024", 8.2)], "", hi="2024", title="Chet ellik sayyohlar, mln kishi")
bars(G + "c-dunyo-turizm.webp", [("Fransiya", 102), ("Ispaniya", 94), ("AQSH", 72), ("Turkiya", 61), ("O‘zbekiston", 8.2)], "", hi="O‘zbekiston", title="Kelgan sayyohlar, mln kishi, 2024-yil")
# p139
bars(G + "c-rayon-aholi.webp", [("Farg‘ona", 28.6), ("Zarafshon", 19.9), ("Janubiy", 17.5), ("Toshkent", 16.6), ("Quyi Amudaryo", 10.8), ("Mirzacho‘l", 6.6)], "%", title="Aholidagi ulushi, 2025-yil")
# p142
bars(G + "c-toshkent-aholi.webp", [("1950", 755), ("1970", 1385), ("1990", 2100), ("2010", 2234), ("2020", 2572), ("2025", 3113)], "", hi="2025", title="Toshkent aholisi, ming kishi")
# p152
bars(G + "c-andijon-ulush.webp", [("Meva", 21.4), ("Sabzavot", 15.3), ("Pilla", 13.0), ("Kartoshka", 12.3), ("Baliq", 11.0), ("Sut", 9.0), ("Tuxum", 8.7), ("Bug‘doy", 8.0), ("Poliz", 8.0), ("Paxta", 7.6), ("Go‘sht", 6.9), ("Uzum", 4.6)], "%", hi="Meva", title="Andijonning mamlakatdagi ulushi, 2024-yil")
# p156
groups(G + "c-kartoshka-hosili.webp", ["Andijon", "Farg‘ona", "Namangan"], {"2021": [405.1, 340.9, 301.3], "2024": [456.6, 386.6, 362.0]}, title="Kartoshka hosili, ming tonna")
groups(G + "c-kartoshka-maydoni.webp", ["Andijon", "Farg‘ona", "Namangan"], {"2021": [8.7, 11.8, 8.0], "2024": [13.1, 16.4, 8.3]}, title="Kartoshka maydoni, ming gektar")
# p157
groups(G + "c-hudud-savdo.webp", ["Toshkent sh.", "Toshkent v.", "Andijon", "Farg‘ona", "Namangan"], {"Eksport": [5.96, 1.92, 1.21, 0.84, 0.63], "Import": [20.57, 3.98, 2.99, 1.34, 0.76]}, title="Mlrd AQSH dollari, 2024-yil")
# p160
bars(G + "c-sirdaryo-sanoat.webp", [("Shirin sh.", 7258), ("Sirdaryo t.", 3907), ("Boyovut t.", 1537), ("Yangiyer sh.", 1436), ("Guliston sh.", 1363), ("Sayxunobod t.", 744)], "", hi="Shirin sh.", title="Sanoat mahsuloti, mlrd so‘m, 2024-yil")
# p163
groups(G + "c-jizzax-yer.webp", ["Zarbdor", "Do‘stlik", "Zomin", "G‘allaorol", "Forish"], {"Sug‘oriladigan": [50.8, 33.5, 17.0, 5.9, 0.4], "Lalmi": [1.5, 0.0, 39.8, 78.5, 43.3]}, title="Ekin yeri, ming gektar")
# p167
bars(G + "c-samarqand-sanoat.webp", [("Oziq-ovqat", 38.8), ("Yengil", 19.6), ("Mashinasozlik", 13.9), ("Metallurgiya", 8.9), ("Qurilish mollari", 7.6), ("Kimyo", 4.4)], "%", hi="Oziq-ovqat", title="Samarqand sanoati tarkibi, 2024-yil")
# p173
bars(G + "c-navoiy-yhm.webp", [("Sanoat, qurilish", 76.3), ("Xizmatlar", 13.0), ("Qishloq xo‘jaligi", 10.7)], "%", hi="Sanoat, qurilish", title="Navoiy mahsulotining tarkibi, 2024-yil")
# region pages
bars(G + "c-viloyat-zichlik.webp", [("Andijon", 805), ("Farg‘ona", 613), ("Xorazm", 336), ("Samarqand", 256), ("Sirdaryo", 220), ("Toshkent v.", 205), ("Qashqadaryo", 127), ("Buxoro", 52), ("Navoiy", 10)], "", hi="Andijon", title="1 km² yerda necha kishi, 2025-yil")
