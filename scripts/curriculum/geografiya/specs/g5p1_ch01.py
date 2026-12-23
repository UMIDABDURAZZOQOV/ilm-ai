import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B = "geografiya-5/"
start("geo-uz-g5-p1", 1, "Geografiya fani va uning rivojlanishi", "grade5/g5p1-ch01-geografiya-fani.json", first=1)

lesson("Geografiya nimani o‘rganadi?",
    figures=[pic(B + "p006-ob-havo-belgilari.webp", 6, "2")],
    cards=[
        card("Geografiya nima?", "«Geografiya» so‘zi yunoncha: «ge» — Yer, «grafo» — yozaman. Demak, u «Yerning tasviri» degani. Geografiya Yer yuzining tabiatini, aholisini va xo‘jaligini o‘rganadi.", 4, "«Yerning tasviri» degan ma‘nolarni anglatadi"),
        card("Ikki asosiy yo‘nalish", "Fan rivojlangan sari unda ikkita asosiy yo‘nalish paydo bo‘ldi: tabiiy geografiya va ijtimoiy-iqtisodiy geografiya. 5-sinfda siz tabiiy geografiyaning boshlang‘ich kursini o‘rganasiz.", 4, "rivojlanib borgan sari unda ikkita asosiy yo‘nalish"),
        card("Tabiiy geografiya", "Tabiiy geografiya Yer yuzi tabiatining holatini, uning o‘zgarishini va tabiiy hodisalarni o‘rganadi. U tabiat nima uchun xilma-xil ekanini ham tushuntiradi: cho‘lda yog‘in nega kam, tog‘ ustidagi qor nega yozda ham erimaydi?", 5, "tog‘lar ustida jazirama yozda ham qor erimasligini"),
        card("Bu bilim nimaga kerak?", "Inson havo, suv, oziq-ovqat va foydali qazilmalarni tabiatdan oladi. Tabiat boyliklaridan unumli foydalanish va ularni asrash uchun geografiyani yaxshi bilish zarur.", 4, "oziq-ovqat va foydali qazilmalarni tabiatdan oladi"),
        card("Ob-havoni kuzatamiz", "Tabiatni o‘rganish kuzatishdan boshlanadi. Ob-havo kundaligida har bir hodisa o‘z shartli belgisi bilan yoziladi: ochiq havo, bulut, yomg‘ir, qor, tuman, do‘l.", 6, "Ob-havo va tabiatning boshqa hodisalarini kuzatishni", fig="p006-ob-havo-belgilari"),
    ],
    examples=[
        ex("Qaysi yo‘nalish?", "Olim tog‘larda qor nega yozda ham erimasligini o‘rganyapti. Bu geografiyaning qaysi yo‘nalishi?", ["Qor va tog‘ — tabiat hodisalari.", "Tabiat hodisalarini tabiiy geografiya o‘rganadi."], "Tabiiy geografiya", 5, "tog‘lar ustida jazirama yozda ham qor erimasligini"),
        ex("So‘z ma’nosini topamiz", "«Ge» — Yer, «grafo» — yozaman bo‘lsa, «geografiya» so‘zi nimani anglatadi?", ["«Ge» va «grafo» so‘zlarini qo‘shamiz: Yer + yozaman.", "Demak, «Yerni tasvirlab yozaman»."], "Yerning tasviri", 4, "«Yerning tasviri» degan ma‘nolarni anglatadi"),
    ],
    qs=[
        ch("«Geografiya» so‘zi qanday ma’noni bildiradi?", ["Yerning tasviri", "Yulduzlar haqidagi fan", "Tirik tabiat haqidagi fan", "Sonlar haqidagi fan"], ["«Ge» — Yer, «grafo» — yozaman.", "Birgalikda «Yerning tasviri» degani."], 4, "«Yerning tasviri» degan ma‘nolarni anglatadi"),
        ch("Geografiyaning ikki asosiy yo‘nalishi qaysilar?", ["Tabiiy va ijtimoiy-iqtisodiy geografiya", "Qadimgi va zamonaviy geografiya", "Quruqlik va suv geografiyasi"], ["Biri tabiatni, ikkinchisi aholi va xo‘jalikni o‘rganadi.", "Bular tabiiy va ijtimoiy-iqtisodiy geografiya."], 4, "rivojlanib borgan sari unda ikkita asosiy yo‘nalish"),
        ch("Quyidagi savollardan qaysi biriga tabiiy geografiya javob beradi?", ["Cho‘lda yog‘in nega kam?", "Zavod qancha mahsulot chiqaradi?", "Kitob qachon yozilgan?"], ["Tabiiy geografiya tabiat hodisalarini tushuntiradi.", "Yog‘in — tabiat hodisasi."], 5, "cho‘l zonalarida yog‘ingarchilikning kam"),
        ch("Geografiya bilan shug‘ullanadigan kishini nima deb ataymiz?", ["Geograf", "Geolog", "Botanik", "Astronom"], ["Kasb nomi fan nomidan olingan.", "Bunday kishi — geograf."], 4, "shug‘ullanadigan kishilarni geograflar deb ataymiz"),
        ch("Inson quyidagilardan qaysi birini bevosita tabiatdan oladi?", ["Foydali qazilmalarni", "Kompyuter dasturini", "Ko‘cha nomlarini"], ["Tabiat bizga havo, suv, oziq-ovqat va qazilmalar beradi.", "Foydali qazilmalar tabiatdan olinadi."], 4, "oziq-ovqat va foydali qazilmalarni tabiatdan oladi"),
        ch("Ob-havo kundaligida yomg‘irni qisqa qilib nima bilan yozish mumkin?", ["Shartli belgi bilan", "Faqat fotosurat bilan", "Xarita masshtabi bilan"], ["Har bir ob-havo hodisasining o‘z belgisi bor.", "Kundalikka shu shartli belgi chiziladi."], 6, "Daftarning birinchi betiga ob-havo hodisalarining"),
        ch("Tabiat «kambag‘allashib» ketmasligi uchun nima qilish kerak?", ["Uning boyliklaridan to‘g‘ri foydalanish", "Boyliklarini tezroq ishlatib tugatish", "Uni o‘rganishni to‘xtatish"], ["Geografiya tabiatdan qanday foydalanish kerakligini o‘rgatadi.", "Boyliklardan to‘g‘ri foydalansak, tabiat asraladi."], 5, "uning boyliklaridan qanday foydalanish kerak"),
    ])

lesson("Geografik kashfiyotlar va hozirgi geografiya",
    figures=[pic(B + "p007-eratosfen-xaritasi.webp", 7, "1"), pic(B + "p008-ptolemey-xaritasi.webp", 8, "1"),
             pic(B + "p009-xorazmiy-xaritasi.webp", 9, "1"), pic(B + "p009-beruniy-xaritasi.webp", 9, "2"),
             pic(B + "p010-nosir-xisrav-sayohati.webp", 10, "1"), pic(B + "p036-dunyo-tabiiy-xaritasi.webp", 36, "1")],
    cards=[
        card("Birinchi xaritalar", "Miloddan avvalgi 3-asrda yunon olimi Eratosfen Yerning kattaligini ancha aniq hisoblagan va dunyoning dastlabki xaritalaridan birini tuzgan. Milodiy 2-asrda Ptolemey undan mukammalroq xarita yaratgan.", [7, 7], ["Yerning kattaligini ancha aniq hisoblagan", "mukammalroq xaritani milodiy 2-asrda Ptolemey tuzgan"], figs=["p007-eratosfen-xaritasi", "p008-ptolemey-xaritasi"]),
        card("Bobokalon olimlarimiz", "Muhammad al-Xorazmiy «Surat ul-Arz» — «Yerning tasviri» kitobini yozgan. Abu Rayhon Beruniy Shimoliy yarimshar globusini yasagan va Yer sharining narigi tomonida ham quruqlik borligini yozib qoldirgan.", 8, "Shimoliy yarimshar globusini yasagan", figs=["p009-xorazmiy-xaritasi", "p009-beruniy-xaritasi"]),
        card("Nosir Xisrav sayohati", "Nosir Xisrav Janubi-g‘arbiy Osiyo va Shimoli-sharqiy Afrika bo‘ylab sayohat qilgan. Yetti yil ichida 15 ming kilometrdan ortiq yo‘l bosib o‘tgan.", 8, "Yetti yil davom etgan ikkita sayohatida", fig="p010-nosir-xisrav-sayohati"),
        card("Buyuk dengiz sayohatlari", "1492-yilda X. Kolumb Amerikaga yetib bordi. 1498-yilda Vasko da Gama Afrikani aylanib Hindistonga bordi. 1519–1522-yillarda F. Magellan ekspeditsiyasi dunyoni aylanib chiqdi va Yerning sharsimonligini isbotladi.", [9, 9], ["1498-yilda kemalarda Afrikani aylanib, Hindistonga bordi", "Natijada Yerning sharsimonligi isbotlandi"], fig="p036-dunyo-tabiiy-xaritasi"),
        card("Bugungi geografiya", "1820-yilda F. Bellinsgauzen va M. Lazarev Antarktidani kashf etdi. Hozir xaritaga tushmagan joy qolmagan. Geograflar kompyuter, kosmik suratlar va sun’iy yo‘ldoshlar yordamida Yer tabiatini chuqurroq o‘rganmoqda.", 10, "kompyuterlardan, kosmik suratlardan foydalanishmoqda"),
    ],
    examples=[
        ex("Kim oldin?", "Kolumb, Magellan va Vasko da Gama sayohatlarini vaqt tartibida joylang.", ["Kolumb — 1492-yil.", "Vasko da Gama — 1498-yil.", "Magellan — 1519-yil."], "Kolumb, Vasko da Gama, Magellan", [9, 9], ["1492-yilda X.Kolumb boshchiligidagi", "1498-yilda kemalarda Afrikani aylanib, Hindistonga bordi"]),
        ex("Yer sharsimonmi?", "Magellan kemalari g‘arbga suzib, uyga sharqdan qaytdi. Bu nimani isbotlaydi?", ["Kema bir tomonga suzib, boshlagan joyiga qaytdi.", "Bu faqat sharsimon Yerda bo‘lishi mumkin."], "Yerning sharsimonligini", 9, "Natijada Yerning sharsimonligi isbotlandi"),
    ],
    qs=[
        ch("Dunyoning dastlabki xaritalaridan birini miloddan avvalgi 3-asrda kim tuzgan?", ["Eratosfen", "Ptolemey", "Magellan", "Beruniy"], ["Bu yunon olimi Yerning kattaligini ham hisoblagan.", "Bu — Eratosfen."], 7, "Yerning kattaligini ancha aniq hisoblagan", fig="p007-eratosfen-xaritasi"),
        ch("«Surat ul-Arz» — «Yerning tasviri» kitobining muallifi kim?", ["Muhammad al-Xorazmiy", "Nosir Xisrav", "Mahmud Koshg‘ariy", "Zahiriddin Muhammad Bobur"], ["Bu olim 783–850-yillarda yashagan.", "Kitobni Muhammad al-Xorazmiy yozgan."], 8, "«Yerning tasviri» nomli kitobini yozgan"),
        ch("Shimoliy yarimshar globusini kim yasagan?", ["Abu Rayhon Beruniy", "Eratosfen", "Vasko da Gama"], ["Bu olim 973–1048-yillarda yashagan.", "Globusni Abu Rayhon Beruniy yasagan."], 8, "Shimoliy yarimshar globusini yasagan"),
        num("Kolumb ekspeditsiyasi nechanchi yilda Ispaniyadan g‘arbga suzib ketgan?", "1492", ["U Hindistonga dengiz yo‘lini qidirgan edi.", "Sayohat 1492-yilda boshlangan."], 9, "1492-yilda X.Kolumb boshchiligidagi"),
        ch("Magellan ekspeditsiyasining eng muhim natijasi nima?", ["Yerning sharsimonligi isbotlandi", "Antarktida kashf etildi", "Birinchi globus yasaldi"], ["Kemalar dunyoni g‘arbdan sharqqa aylanib chiqdi.", "Shu tariqa Yerning sharsimonligi isbotlandi."], 9, "Natijada Yerning sharsimonligi isbotlandi"),
        ch("1820-yilda F. Bellinsgauzen va M. Lazarev qaysi materikni kashf etgan?", ["Antarktida", "Avstraliya", "Janubiy Amerika", "Afrika"], ["Bu materik muz bilan qoplangan va eng uzoqda joylashgan.", "Bu — Antarktida."], 9, "yotgan Antarktida ma te rigini kashf etishdi"),
        ch("Yer yuzidagi nuqtaning aniq o‘rnini bugun nima yordamida bilsa bo‘ladi?", ["Sun’iy yo‘ldoshlar", "Yelkanli kemalar", "Faqat qadimgi xaritalar"], ["Hozirgi geograflar kosmik texnikadan foydalanadi.", "Aniq o‘rinni sun’iy yo‘ldoshlar ko‘rsatadi."], 10, "sun‘iy yo‘ldoshlari yordamida bilib olish mumkin"),
    ])
sys.exit(finish())
