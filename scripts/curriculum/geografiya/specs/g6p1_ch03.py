import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *
B, B5 = "geografiya-6/", "geografiya-5/"
start("geo-uz-g6-p1", 3, "Afrika, Atlantika va Hind okeanlari", "grade6/g6p1-ch03-afrika.json", first=19)
afr = ours(B + "m-afrika.webp")
atlas = pic(B + "p151-afrika-tabiiy.webp", 151, "55,66,431,558", raw=True)

lesson("Afrikaning geografik o‘rni",
    figures=[afr, pic(B + "p043-materiklar-yarimshari.webp", 43, "296,398,431,532", raw=True)],
    cards=[
        card("To‘rt yarimsharda", "Afrika — to‘rttala yarimsharda joylashgan yagona materik. Ekvator uni deyarli teng ikkiga bo‘ladi, g‘arbidan bosh meridian o‘tadi.", 43, "Ekvator Afrikani deyarli qoq", fig="m-afrika"),
        card("Rekordlar", "Afrika — eng issiq materik. Eng katta cho‘l — Sahroyi Kabir, eng yirik maymun va eng yirik quruqlik hayvonlari shu yerda.", 43, "eng issiq materik, eng yuqori harorat"),
        card("Qo‘shnilari", "Yevropadan Gibraltar bo‘g‘izi, Osiyodan Suvaysh kanali ajratadi. G‘arb va shimolda Atlantika, sharqda Hind okeani. Sharqda Madagaskar oroli, g‘arbda Gvineya qo‘ltig‘i.", 44, "ropa, Suvaysh kanali orqali Osiyo", fig="m-afrika"),
        card("Materiklar yarimshari", "Globusni bir tomondan qarasak, quruqlik eng ko‘p — 53 % bo‘lgan yarimshar ko‘rinadi. Uning markaziga Afrika va Yevropa yaqin.", 43, "Ushbu yarimsharda quruqlik 53 % maydonni", fig="p043-materiklar-yarimshari"),
        card("Kim o‘rgangan?", "Ibn Battuta shimol va sharqni kezgan. Vasko da Gama 1498-yilda Afrikani aylanib, Hindistonga yetgan. Livingston ichki qismini o‘rganib, Viktoriya sharsharasiga nom bergan.", [44, 45], ["nishda mashhur marokashlik sayyoh Ibn Battutaning", "dagi sharsharaga Viktoriya nomini berdi"]),
    ],
    examples=[
        ex("Fasllar teskari", "Afrikaning shimolida yoz bo‘lsa, janubida qaysi fasl?", ["Ekvatorning ikki tomonida fasllar qarama-qarshi.", "Shimolda yoz — janubda qish."], "Qish", 43, "Ekvator Afrikani deyarli qoq", fig="m-afrika"),
        ex("Eng qisqa yo‘l", "Kema O‘rta dengizdan Hind okeaniga Afrikani aylanmasdan qanday o‘tadi?", ["Afrika bilan Osiyo orasida kanal bor.", "Bu — Suvaysh kanali."], "Suvaysh kanali orqali", 44, "ropa, Suvaysh kanali orqali Osiyo"),
    ],
    qs=[
        ch("Afrikani Yevropadan nima ajratadi?", ["Gibraltar bo‘g‘izi", "Suvaysh kanali", "Dreyk bo‘g‘izi", "Mozambik bo‘g‘izi"], ["Suvaysh — Osiyo tomonda.", "Yevropa tomonda Gibraltar."], 43, "Gibraltar bo‘g‘izi orqali Yev"),
        ch("Afrikaning sharqida qaysi okean bor?", ["Hind", "Atlantika", "Tinch", "Shimoliy Muz"], ["G‘arbida Atlantika.", "Sharqida Hind okeani."], 44, "sharqiy sohillarini esa Hind okeani", fig="m-afrika"),
        ch("Afrika yonidagi eng katta orol qaysi?", ["Madagaskar", "Grenlandiya", "Tasmaniya"], ["U sharqda, Mozambik bo‘g‘izi ortida.", "Bu — Madagaskar."], 44, "Madagaskar oroli joylashgan", fig="m-afrika"),
        ch("Ekvator Afrikaning qayeridan o‘tadi?", ["Deyarli o‘rtasidan", "Shimoliy chetidan", "Umuman o‘tmaydi"], ["Xaritadagi 0° chiziqqa qarang.", "U materikni ikkiga bo‘ladi."], 43, "Ekvator Afrikani deyarli qoq", fig="m-afrika"),
        ch("Viktoriya sharsharasiga kim nom bergan?", ["Livingston", "Vasko da Gama", "Ibn Battuta"], ["U Zambezi daryosini o‘rgangan ingliz edi.", "Bu — Devid Livingston."], 45, "dagi sharsharaga Viktoriya nomini berdi"),
        ch("Afrikaga nima xos emas?", ["Eng sovuq materik", "Eng issiq materik", "Eng katta cho‘l bor", "To‘rt yarimsharda joylashgan"], ["Eng sovug‘i — Antarktida.", "Afrika eng issiq."], 43, "eng issiq materik, eng yuqori harorat"),
    ])

lesson("Afrika relyefi va boyliklari",
    figures=[atlas, afr, table("baland", ["«Past» Afrika", "«Baland» Afrika"], [["1000 m gacha", "1000 m dan baland"], ["Shimol va g‘arb", "Sharq va janub"], ["Sahroyi Kabir, Kongo botig‘i", "Efiopiya va Sharqiy Afrika tog‘ligi"]])],
    cards=[
        card("Qadimgi platforma", "Afrika — Gondvananing bo‘lagi. U qadimgi platforma ustida yotadi, shuning uchun asosan tekislik va yassitog‘. Shimoli-g‘arbda yosh Atlas tog‘lari ko‘tarilgan.", 46, "bo‘lib, ko‘proq tekislik va yassi tog‘liklardan iborat"),
        card("Buyuk yer yorig‘i", "Sharqda 6500 km uzunlikdagi yoriq o‘tadi. U yerda vulqon va zilzilalar bo‘ladi, yoriqda chuqur ko‘llar paydo bo‘lgan.", 46, "Afrika yer yorig‘i 6 500 km masofaga"),
        card("«Past» va «baland» Afrika", "Shimol va g‘arb past — 1000 m gacha. Sharq va janub baland. Eng baland cho‘qqi — Kilimanjaro, 5895 m. Eng past joy — Assal ko‘li, −153 m.", [46, 47], ["Baland“ Afrika Sharqiy va", "(Kilimanjaro vulqoni, 5 895 m)"], fig="baland"),
        card("Foydali qazilmalar", "Afrika olmos qazib olishda dunyoda birinchi. Zambiya va Kongo chegarasida «mis mintaqasi» bor. Oltin, uran, neft va gaz ham ko‘p.", 46, "Afrika olmos qazib chiqarishda dunyoda birinchi", fig="p151-afrika-tabiiy"),
    ],
    examples=[
        ex("Balandlik farqi", "Kilimanjaro bilan Assal ko‘li orasidagi farq necha metr?", ["Kilimanjaro 5895 m, Assal −153 m.", "5895 + 153 = 6048 m."], "6048 m", 47, "(Kilimanjaro vulqoni, 5 895 m)"),
        ex("Ruda yoki neft?", "Nega Afrikada rudali boyliklar ko‘p?", ["Rudalar magmatik jinslarda hosil bo‘ladi.", "Afrikada bunday jinslar keng tarqalgan."], "Magmatik jinslar ko‘p", 46, "magmatik jinslarning keng tarqalishi"),
    ],
    qs=[
        ch("Afrikaning eng baland cho‘qqisi qaysi?", ["Kilimanjaro", "Keniya", "Tubkal", "Jomolungma"], ["Balandligi 5895 m.", "Bu vulqon — Kilimanjaro."], 47, "(Kilimanjaro vulqoni, 5 895 m)", fig="m-afrika"),
        ch("«Baland» Afrika qayerda?", ["Sharq va janubda", "Shimol va g‘arbda", "Faqat orollarda"], ["U yerda Efiopiya tog‘ligi bor.", "Sharqiy va Janubiy Afrika."], 46, "Baland“ Afrika Sharqiy va", fig="baland"),
        ch("Afrika qaysi boylikni qazib olishda birinchi o‘rinda?", ["Olmos", "Toshko‘mir", "Osh tuzi"], ["Bu — eng qattiq qimmatbaho tosh.", "Olmos."], 46, "Afrika olmos qazib chiqarishda dunyoda birinchi"),
        ch("Atlas tog‘lari Afrikaning qayerida?", ["Shimoli-g‘arbida", "Janubida", "Markazida"], ["Xaritaning yuqori chap qismi.", "Bu — shimoli-g‘arb."], 46, "Atlas burmali tog‘ tizmasi", fig="m-afrika"),
        ch("Buyuk Afrika yer yorig‘ida nimalar ko‘p?", ["Chuqur ko‘llar va vulqonlar", "Keng botqoqliklar", "Muzliklar"], ["Yer po‘sti yorilgan joy serharakat.", "Vulqon, zilzila va tektonik ko‘llar bor."], 46, "Chuqur ko‘llar grabenlarda"),
        ch("«Mis mintaqasi» qayerda?", ["Zambiya va Kongo chegarasida", "Sahroyi Kabirda", "Madagaskarda"], ["Bu Markaziy Afrika janubi.", "Zambiya — Kongo DR chegarasi."], 46, "mis mintaqasi", fig="p151-afrika-tabiiy"),
        num("Buyuk Afrika yer yorig‘ining uzunligi necha km?", "6500", ["U Akoba qo‘ltig‘idan Zambezigacha boradi.", "6500 km."], 46, "Afrika yer yorig‘i 6 500 km masofaga", unit="km"),
    ])

lesson("Afrika iqlimi",
    figures=[ours(B + "m-afrika-iqlim.webp"), ours(B + "m-oqimlar.webp"),
             table("mintaqa", ["Mintaqa", "Yoz", "Qish"], [["Ekvatorial", "Issiq, yomg‘irli", "Issiq, yomg‘irli"], ["Subekvatorial", "Sernam", "Quruq"], ["Tropik", "Juda issiq, quruq", "Iliq, quruq"], ["Subtropik", "Issiq, quruq", "Iliq, yog‘inli"]])],
    cards=[
        card("Nega eng issiq?", "Afrikaning katta qismi tropiklar orasida. Quyosh yiliga ikki marta tepaga tik keladi. Ko‘p joyda har oy +20 °C dan issiq.", 48, "yiliga bir kv sm ga"),
        card("Mintaqalar takrorlanadi", "Ekvatorial mintaqa bitta, subekvatorial, tropik va subtropik — ikkitadan. Ular ekvatorning ikki tomonida takrorlanadi.", 49, "Afrikada bitta ekvatorial, ikkitadan subekvatorial", fig="m-afrika-iqlim"),
        card("Ekvatorial va subekvatorial", "Ekvatorda har kuni tushdan keyin yomg‘ir yog‘adi. Subekvatorialda ikki fasl bor: sernam yoz va quruq qish.", 50, "ikkita fasl, ya‘ni sernam yoz, quruq qish", fig="mintaqa"),
        card("Tropik va subtropik", "Sahroyi Kabir — dunyodagi eng issiq va quruq joy, qum yuzasi 70–80 °C gacha qiziydi. Subtropikda yoz quruq, qish yog‘inli.", 50, "Quyosh toshloq va qumli cho‘llarning"),
        card("Sovuq oqimlar", "Bengela va Kanar sovuq oqimlari qirg‘oqqa yog‘in bermaydi. Shuning uchun Namib okean yonida bo‘lsa ham cho‘l.", 48, "Agar sohil bo‘yida sovuq oqim bo‘lsa", fig="m-oqimlar"),
    ],
    examples=[
        ex("Qaysi mintaqa?", "Yozi yomg‘irli, qishi quruq, har doim issiq. Bu qaysi mintaqa?", ["Ekvatorialda yil bo‘yi yomg‘ir.", "Yozda nam, qishda quruq — subekvatorial."], "Subekvatorial", 50, "ikkita fasl, ya‘ni sernam yoz, quruq qish", fig="mintaqa"),
        ex("Sutkalik farq", "Cho‘lda kunduzi +45 °C, kechasi 0 °C. Farq qancha?", ["Amplituda = 45 − 0.", "45 °C."], "45 °C", 50, "havo harorati 40 — 45 °C gacha ko‘tariladi"),
    ],
    qs=[
        ch("Afrikada qaysi iqlim mintaqasi bitta?", ["Ekvatorial", "Tropik", "Subtropik", "Subekvatorial"], ["Qolganlari ikkitadan takrorlanadi.", "Ekvatorial mintaqa bitta."], 49, "Afrikada bitta ekvatorial, ikkitadan subekvatorial", fig="m-afrika-iqlim"),
        ch("Sahroyi Kabir qaysi iqlim mintaqasida?", ["Tropik", "Ekvatorial", "Mo‘tadil"], ["U issiq va juda quruq.", "Tropik mintaqada."], 50, "Kabirning juda katta qismini egallagan", fig="m-afrika-iqlim"),
        ch("Namib nega okean yonida cho‘l bo‘lib qolgan?", ["Sovuq Bengela oqimi tufayli", "Baland tog‘ tufayli", "Iliq oqim tufayli"], ["Sovuq oqim ustida bulut hosil bo‘lmaydi.", "Yog‘in yog‘maydi."], 48, "Agar sohil bo‘yida sovuq oqim bo‘lsa", fig="m-oqimlar"),
        ch("Ekvatorial mintaqada nechta fasl bor?", ["Bitta — yoz", "Ikkita", "To‘rtta"], ["Harorat yil bo‘yi 26 °C atrofida.", "Doim yoz."], 50, "Ekvatorial mintaqa uchun yil bo‘yi bitta yoz"),
        ch("Subtropik mintaqada yog‘in ko‘proq qachon yog‘adi?", ["Qishda", "Yozda", "Yil bo‘yi bir xil"], ["Yozda quruq tropik havo turadi.", "Qishda nam mo‘tadil havo keladi."], 50, "tropik havosi, qishda mo‘tadil", fig="mintaqa"),
        ch("Samum nima?", ["Issiq, qumli shamol", "Sovuq oqim", "Kuchli yomg‘ir"], ["Arabcha «issiq shamol».", "U qum bo‘roni ko‘taradi."], 50, "kuchli samum (arabcha"),
    ])

lesson("Afrikaning daryo va ko‘llari",
    figures=[afr, table("daryo", ["Daryo", "Xususiyati", "Quyiladi"], [["Nil", "Eng uzun, 6671 km", "O‘rta dengiz"], ["Kongo", "Eng sersuv, 4320 km", "Atlantika okeani"], ["Niger", "Uchinchi o‘rinda", "Atlantika okeani"], ["Zambezi", "Viktoriya sharsharasi", "Hind okeani"]])],
    cards=[
        card("Nil", "Dunyodagi eng uzun daryolardan biri, 6671 km. Oq Nil va Ko‘k Nil qo‘shilishidan hosil bo‘ladi, O‘rta dengizga quyilishda delta hosil qiladi. Al-Farg‘oniy Nilda suvni o‘lchaydigan «nilometr» qurgan.", [51, 52], ["dunyodagi eng uzun (6 671 km) daryolardan", "birinchi bo‘lib Nil daryosi misolida suv sarfini"], fig="m-afrika"),
        card("Kongo", "Afrikaning eng sersuv daryosi, dunyoda Amazonkadan keyin ikkinchi. Ekvatorni ikki marta kesib o‘tadi, shuning uchun yil bo‘yi to‘la oqadi.", 52, "ekvatorni ikki marta kesib o‘tadi", fig="daryo"),
        card("Niger va Zambezi", "Niger uchinchi yirik daryo. Zambezi Hind okeaniga quyiladi. Undagi Viktoriya sharsharasi 120 m baland, 1800 m keng.", 52, "Bulardan eng yirigi Zambezi daryosidir"),
        card("Ko‘llar", "Viktoriya eng katta, Tanganika eng chuqur va uzun. Tanganika va Nyasa yer yorig‘ida joylashgan. Chad — oqmas ko‘l, yomg‘ir paytida ikki baravar kattalashadi.", [52, 53], ["qolgan ikkitasi Afrika yer yorig‘ida", "ko‘l maydoni ikki baravar kengayadi"], fig="m-afrika"),
    ],
    examples=[
        ex("Qisqaroq, lekin sersuvroq", "Kongo Nildan qisqa, ammo nega sersuvroq?", ["Kongo ekvatorial, doim yomg‘irli joydan oqadi.", "Nilning ko‘p qismi cho‘ldan o‘tadi."], "Kongo havzasida yil bo‘yi yomg‘ir yog‘adi", 52, "Bunga sabab yillik yog‘inlarning bir"),
        ex("Havzani topamiz", "Shari daryosi Chad ko‘liga quyiladi. U qaysi havzada?", ["Chad okean bilan tutashmagan.", "Demak, berk havza."], "Berk havzada", 52, "Berk havzada joylashgan Shari daryosi", fig="m-afrika"),
    ],
    qs=[
        ch("Afrikaning eng uzun daryosi qaysi?", ["Nil", "Kongo", "Niger", "Zambezi"], ["Uzunligi 6671 km.", "Bu — Nil."], 51, "dunyodagi eng uzun (6 671 km) daryolardan", fig="daryo"),
        ch("Ekvatorni ikki marta kesib o‘tadigan daryo qaysi?", ["Kongo", "Nil", "Oranj"], ["U Afrikaning markazida.", "Bu — Kongo."], 52, "ekvatorni ikki marta kesib o‘tadi", fig="m-afrika"),
        ch("Viktoriya sharsharasi qaysi daryoda?", ["Zambezi", "Nil", "Kongo", "Niger"], ["Daryo Hind okeaniga quyiladi.", "Bu — Zambezi."], 52, "Daryodagi Viktoriya sharsharasi keng (1 800 m)", fig="daryo"),
        ch("Afrikaning eng chuqur ko‘li qaysi?", ["Tanganika", "Chad", "Viktoriya"], ["U yer yorig‘ida joylashgan, 1470 m.", "Bu — Tanganika."], 43, "chuqur Tanganika (1 470 m)", fig="m-afrika"),
        ch("Nil qayerga quyiladi?", ["O‘rta dengizga", "Hind okeaniga", "Qizil dengizga"], ["U shimolga oqadi.", "Shimolda O‘rta dengiz."], 52, "Nil daryosi O‘rta dengizga quyilish", fig="m-afrika"),
        ch("Oqmas ko‘lni toping.", ["Chad", "Viktoriya", "Tanganika", "Nyasa"], ["Viktoriya, Tanganika, Nyasa — oqar.", "Chaddan daryo chiqmaydi."], 53, "Chad, Rudolf, Rukva oqmas ko‘llar"),
    ])

lesson("Ekvatorial o‘rmon va savannalar",
    figures=[pic(B + "p055-afrika-hayvonlari.webp", 55, "45,49,430,277", raw=True), pic(B5 + "p099-ekvatorial-ormon.webp", 99, "35,47,218,162", book="geo-uz-g5-p1", raw=True), pic(B5 + "p099-savanna.webp", 99, "238,169,421,284", book="geo-uz-g5-p1", raw=True)],
    cards=[
        card("Ekvatorial o‘rmon — gileya", "O‘rmon doim yashil, juda qalin va ko‘p qavatli. Eng balandi 35–50 m. Daraxtlarning 1000 turi bor. Pastga quyosh nuri deyarli tushmaydi.", [53, 54], ["Uni gileya yoki yomg‘irli o‘rmonlar", "daraxtlarning 1 000 turi mavjud"], fig="p099-ekvatorial-ormon"),
        card("O‘rmon hayvonlari", "Ko‘pi daraxtda yashaydi: martishka, shimpanze, qushlar. Yerda karlik begemot, okapi va gorilla bor. Yirtqichi — qoplon.", 54, "Hayvonlarning ko‘pchiligi daraxtlarda yashaydi"),
        card("Savanna", "Afrikaning 40 % i savanna. O‘t bo‘yi 3 m gacha, orada akatsiya va baobab o‘sadi. Yozi sernam, qishi quruq.", 54, "Afrika maydonining 40 % ini savannalar", fig="p099-savanna"),
        card("Savanna hayvonlari", "Dunyoning boshqa joyida bunchalik ko‘p yirik hayvon yo‘q: fil, jirafa, zebra, sher, begemot, karkidon. Eng katta qush — tuyaqush, bo‘yi 2,8 m.", 55, "Dunyoning biror joyi yo‘qki, savannadagidek", fig="p055-afrika-hayvonlari"),
    ],
    examples=[
        ex("Kim qayerda?", "Gorilla va zebra qaysi zonada yashaydi?", ["Gorilla — qalin o‘rmon jonzoti.", "Zebra o‘tloqda o‘tlaydi."], "Gorilla — ekvatorial o‘rmonda, zebra — savannada", 55, "zebra, jirafa, fil", fig="p055-afrika-hayvonlari"),
        ex("Qaysi fasl?", "Savannada o‘tlar sarg‘ayib, hayvonlar suv izlab ketdi. Qaysi fasl?", ["Yozda yog‘in ko‘p.", "Qishda qurg‘oqchilik."], "Qurg‘oqchil qish", 54, "qurg‘oqchil fasllar almashinib turadi"),
    ],
    qs=[
        ch("Afrikaning necha foizini savanna egallaydi?", ["40 %", "10 %", "80 %"], ["Bu eng katta zonalardan biri.", "40 %."], 54, "Afrika maydonining 40 % ini savannalar"),
        ch("Ekvatorial o‘rmon yana qanday ataladi?", ["Gileya", "Pampa", "Tayga", "Tundra"], ["Pampa — Janubiy Amerika dashti.", "Yomg‘irli o‘rmon — gileya."], 53, "Uni gileya yoki yomg‘irli o‘rmonlar", fig="p099-ekvatorial-ormon"),
        ch("Qaysi hayvon savannada yashaydi?", ["Jirafa", "Gorilla", "Okapi"], ["Gorilla va okapi — o‘rmonda.", "Jirafa savanna daraxtlari bargini yeydi."], 55, "zebra, jirafa, fil", fig="p055-afrika-hayvonlari"),
        ch("O‘rmon hayvonlari nega ko‘proq daraxtda yashaydi?", ["Oziq va yorug‘lik yuqorida ko‘p", "Yerda suv yo‘q", "Yer juda issiq"], ["Pastga nur deyarli tushmaydi.", "Barg va mevalar yuqorida."], 54, "Hayvonlarning ko‘pchiligi daraxtlarda yashaydi"),
        ch("Savannaga xos daraxt qaysi?", ["Baobab", "Archa", "Qayin"], ["Archa va qayin sovuqroq joyda.", "Savannada baobab va akatsiya."], 55, "vannalar uchun baobab va kaktuslar ham xos", fig="p099-savanna"),
        ch("Eng katta qush qaysi?", ["Afrika tuyaqushi", "Marabu", "Nektarxo‘r"], ["Bo‘yi 2,8 m, og‘irligi 90 kg.", "Bu — tuyaqush."], 55, "(bo‘yi 2,8 m, og‘irligi 90 kg gacha)", fig="p055-afrika-hayvonlari"),
    ])

lesson("Afrika cho‘llari va subtropiklari",
    figures=[pic(B5 + "p099-chol.webp", 99, "238,47,421,162", book="geo-uz-g5-p1", raw=True), afr],
    cards=[
        card("Sahroyi Kabir", "Dunyodagi eng katta cho‘l — 7,8 mln km². Yiliga 100 mm gacha yog‘in, ba’zan bir necha yil yomg‘ir yo‘q. Kunduzi 40–50 °C, kechasi 0 °C gacha sovishi mumkin.", 56, "Yillik yo- g‘in miqdori 100 mm gacha", fig="m-afrika"),
        card("Toshloq va qumli cho‘l", "Kun-tun farqidan toshlar yorilib, toshloq sahro — gamada paydo bo‘ladi. Boshqa joyda qum tepaliklari — barxanlar cho‘ziladi.", 56, "bunday joylarda mahalliy aholi gamada".capitalize(), fig="p099-chol"),
        card("Cho‘l hayoti", "Yulg‘un, saksovul, Namibda noyob velvichiya o‘sadi. Vohalarda xurmo yetishtiriladi. Tuya, tulki, echkemar yashaydi.", 57, "Vohalarning asosiy o‘simligi xurmo hisoblanadi", fig="p099-chol"),
        card("Subtropiklar", "Shimoli-g‘arbda va janubi-g‘arbda qattiq bargli doim yashil o‘rmon va butalar o‘sadi: zaytun, kedr, probka emani. Atlas tog‘larida qishda qor yog‘adi.", 57, "Shimoliy subtropikdagi Atlas tog‘larining"),
    ],
    examples=[
        ex("Tosh nega yoriladi?", "Cho‘lda toshlar nega o‘z-o‘zidan yoriladi?", ["Kunduzi qiziydi — kengayadi.", "Kechasi soviydi — torayadi.", "Har kuni takrorlansa, yoriladi."], "Harorat keskin o‘zgargani uchun", 56, "Tropik cho‘llarda tun bilan kunlik harorat keskin"),
        ex("Yog‘inni solishtiramiz", "Toshkentda 400 mm, Sahroyi Kabirda 100 mm gacha. Necha marta farq?", ["400 : 100 = 4."], "Kamida 4 marta", 56, "Yillik yo- g‘in miqdori 100 mm gacha"),
    ],
    qs=[
        ch("Dunyodagi eng katta cho‘l qaysi?", ["Sahroyi Kabir", "Namib", "Kalaxari", "Gobi"], ["Maydoni 7,8 mln km².", "Bu — Sahroyi Kabir."], 56, "dagi cho‘llarning eng yirigi", fig="m-afrika"),
        ch("Gamada nima?", ["Toshloq sahro", "Voha", "Qum bo‘roni"], ["Tog‘ jinslari parchalanadi.", "Toshloq yuzani mahalliy aholi gamada deydi."], 56, "gamada deb ataydigan toshloq sahrolar"),
        ch("Vohalarda asosan nima yetishtiriladi?", ["Xurmo", "Bug‘doy", "Choy"], ["Bu daraxt issiqqa chidamli.", "Xurmo."], 57, "Vohalarning asosiy o‘simligi xurmo hisoblanadi"),
        ch("Velvichiya qaysi cho‘lda o‘sadi?", ["Namib", "Sahroyi Kabir", "Qizilqum"], ["U faqat Afrikaning janubi-g‘arbida bor.", "Namib cho‘li."], 57, "Namib cho‘lida noyob", fig="m-afrika"),
        ch("Subtropik o‘rmonga xos o‘simlik qaysi?", ["Zaytun", "Baobab", "Velvichiya"], ["U O‘rta dengiz atrofida o‘sadi.", "Zaytun."], 57, "makvis, zaytun, pakana palma"),
        ch("Cho‘lda kechasi nega sovuq?", ["Bulut yo‘q, issiqlik tez ketadi", "Yomg‘ir yog‘adi", "Muzlik yaqin"], ["Bulut ko‘rpaga o‘xshab issiqni ushlaydi.", "Cho‘lda bulut deyarli yo‘q."], 56, "Tropik cho‘llarda tun bilan kunlik harorat keskin"),
    ])

lesson("Afrika o‘lkalari va aholisi",
    figures=[pic(B + "p061-serengeti.webp", 61, "44,49,228,183", raw=True), pic(B + "p061-sher.webp", 61, "246,49,431,183", raw=True), afr,
             table("olka", ["O‘lka", "Nimasi bilan mashhur"], [["Shimoliy", "Sahroyi Kabir, Atlas, Sudan savannasi"], ["Markaziy", "Kongo o‘rmonlari"], ["Sharqiy", "Kilimanjaro, yer yorig‘i, ko‘llar"], ["Janubiy", "Kalaxari, Namib, Madagaskar yonida"]])],
    cards=[
        card("To‘rt o‘lka", "Afrika tabiatiga ko‘ra to‘rtga bo‘linadi: Shimoliy, Markaziy, Sharqiy va Janubiy.", 58, "Markaziy, Sharqiy va Janubiy Afrika deb nomlangan", fig="olka"),
        card("Sharqiy Afrika — «materikning tomi»", "Bu eng baland o‘lka: Kilimanjaro, Efiopiya tog‘ligi va yer yorig‘i shu yerda. Tektonik ko‘llar ko‘p.", 59, "materigining tomi", fig="m-afrika"),
        card("Aholisi", "2016-yilda 1 mlrd 203 mln kishi, 50 dan ortiq mamlakat. Shimolda arab va berberlar, qolgan joyda asosan negroid irqi. Eng bo‘ydorlari savannada, eng past bo‘ylilari — pigmeylar o‘rmonda.", 60, "1 mlrd 203 mln (2016- yil"),
        card("Aholi qayerda zich?", "O‘rta dengiz bo‘yi, Gvineya qo‘ltig‘i va janubi-sharqda. Madagaskarda malagasiylar yashaydi.", 60, "larida aholi zich joylashgan"),
        card("Milliy bog‘lar", "Afrikada 392 ta milliy bog‘ va qo‘riqxona bor: Serengeti, Masai-Mara, Kryugera. Milliy bog‘ga sayyoh kirishi mumkin, qo‘riqxonaga — faqat olimlar.", 61, "maqsadida 392 ta milliy bog‘ va qo‘riqxonalar", figs=["p061-serengeti", "p061-sher"]),
    ],
    examples=[
        ex("Qo‘riqxonami, milliy bog‘mi?", "Oilang bilan hayvonlarni tomosha qilgani bormoqchisan. Qayerga kirish mumkin?", ["Qo‘riqxonaga faqat ilmiy ish uchun.", "Milliy bog‘ga sayyohlar kiradi."], "Milliy bog‘ga", 61, "Milliy bog‘larga esa undan farqli", fig="p061-serengeti"),
        ex("O‘lkani topamiz", "Sayohatchi vulqon, chuqur ko‘l va yer yorig‘ini ko‘rdi. U qaysi o‘lkada?", ["Yer yorig‘i sharqdan o‘tadi.", "Tektonik ko‘llar ham shu yerda."], "Sharqiy Afrikada", 59, "Afrika materigining tomi".replace("Afrika ", ""), fig="olka"),
    ],
    qs=[
        ch("«Materikning tomi» deb qaysi o‘lka ataladi?", ["Sharqiy Afrika", "Shimoliy Afrika", "Markaziy Afrika"], ["Eng baland tog‘lar u yerda.", "Sharqiy Afrika."], 59, "materigining tomi", fig="olka"),
        ch("Pigmeylar qayerda yashaydi?", ["Ekvatorial o‘rmonlarda", "Sahroyi Kabirda", "Atlas tog‘larida"], ["Ular past bo‘yli o‘rmon xalqi.", "Ekvatorial o‘rmonlarda."], 60, "pigmeylar, past bo‘yli"),
        ch("Shimoliy Afrikada asosan kimlar yashaydi?", ["Arablar va berberlar", "Pigmeylar", "Malagasiylar"], ["Ular yevropeoid irqiga mansub.", "Arablar va berberlar."], 60, "Materik shimolida arablar bilan berberlar"),
        ch("Serengeti nima?", ["Milliy bog‘", "Cho‘l", "Daryo", "Vulqon"], ["U yerda zebra, sher va fillar himoya qilinadi.", "Bu — milliy bog‘."], 61, "Serengeti milliy bog‘idagi", fig="p061-serengeti"),
        num("Afrika nechta tabiiy geografik o‘lkaga bo‘linadi?", "4", ["Shimoliy, Markaziy, Sharqiy, Janubiy.", "Jami 4 ta."], 58, "Markaziy, Sharqiy va Janubiy Afrika deb nomlangan"),
        ch("Madagaskar orolida kimlar yashaydi?", ["Malagasiylar", "Bushmenlar", "Berberlar"], ["Ular ikki irq aralashishidan kelib chiqqan.", "Malagasiylar."], 60, "ning aralashishidan kelib chiqqan malagasiylar"),
    ])

lesson("Atlantika okeani",
    figures=[ours(B + "m-atlantika.webp")],
    cards=[
        card("Geografik o‘rni", "Atlantika — ikkinchi katta okean, 91 mln km². U shimoldan janubga 12 ming km cho‘zilgan va beshta materik orasida yotadi.", 62, "Atlantika okeani beshta materik orasida joylashgan", fig="m-atlantika"),
        card("Tubi", "O‘rtasidan O‘rta Atlantika suvosti tog‘ tizmasi o‘tadi. Eng chuqur joyi — Puerto-Riko cho‘kmasi, 8742 m.", 63, "Okeanning eng chuqur qismi Puerto-Riko", fig="m-atlantika"),
        card("Suvi", "O‘rtacha harorati +16,5 °C — Tinch va Hind okeanidan sovuqroq. Sho‘rligi esa yuqori: 37,5 ‰.", 63, "suvlariga nisbatan past (+16,5 °C)"),
        card("Golfstrim", "Bu qudratli iliq oqim Shimoliy Amerikadan Yevropaga boradi, muzlarni eritadi. Uning sharofati bilan Yevropada qish yumshoq.", [63, 64], ["Mashhur Golfstrim oqimi", "Shimoliy Amerika va Yevropa iqlimiga ta‘sir qilib"], fig="m-atlantika"),
        card("Sargasso va kanallar", "Sargasso dengizining qirg‘og‘i yo‘q. Suvaysh va Panama kanallari okean yo‘llarini qisqartirgan. Atlantika dengiz transportida birinchi o‘rinda.", 64, "Suvaysh (1869- y.) va Panama (1914- y.)"),
    ],
    examples=[
        ex("Kemaga yo‘l", "Kema Nyu-Yorkdan Yevropaga ketyapti. Qaysi oqim unga yordam beradi?", ["Oqim Amerikadan Yevropaga oqadi.", "Bu — Golfstrim."], "Golfstrim", 63, "Mashhur Golfstrim oqimi", fig="m-atlantika"),
        ex("Materiklarni sanaymiz", "Atlantika qaysi materiklar orasida?", ["G‘arbda Shimoliy va Janubiy Amerika.", "Sharqda Yevrosiyo va Afrika, janubda Antarktida."], "5 ta materik orasida", 62, "Atlantika okeani beshta materik orasida joylashgan"),
    ],
    qs=[
        ch("Atlantika okeanining eng chuqur joyi qaysi?", ["Puerto-Riko cho‘kmasi", "Mariana cho‘kmasi", "Yava cho‘kmasi"], ["Mariana — Tinch, Yava — Hind okeanida.", "Atlantikada — Puerto-Riko."], 63, "Okeanning eng chuqur qismi Puerto-Riko", fig="m-atlantika"),
        ch("Golfstrim qanday oqim?", ["Iliq", "Sovuq", "Suvosti"], ["U janubdan shimolga oqadi.", "Iliq suv olib boradi."], 63, "Mashhur Golfstrim oqimi", fig="m-atlantika"),
        ch("Qirg‘og‘i yo‘q dengiz qaysi?", ["Sargasso", "Karib", "O‘rta dengiz", "Boltiq"], ["Uni quruqlik emas, oqimlar o‘rab turadi.", "Bu — Sargasso."], 64, "Sargasso dengizi joylashgan", fig="m-atlantika"),
        ch("Panama kanali qaysi okeanlarni bog‘laydi?", ["Atlantika va Tinch", "Atlantika va Hind", "Tinch va Shimoliy Muz"], ["Kanal ikki Amerika orasida.", "Bir tomoni Atlantika, bir tomoni Tinch okean."], 64, "Suvaysh (1869- y.) va Panama (1914- y.)"),
        ch("Atlantika kattaligi bo‘yicha nechanchi o‘rinda?", ["Ikkinchi", "Birinchi", "Uchinchi", "To‘rtinchi"], ["Birinchi — Tinch okean, 180 mln km².", "Atlantika 91 mln km² — ikkinchi."], 62, "Okeanning maydoni 91 mln kv km"),
        ch("Atlantika nega Tinch okeandan sovuqroq?", ["Shimol va janubdan sovuq oqimlar kiradi", "Kichik bo‘lgani uchun", "Quyosh tushmaydi"], ["U Shimoliy Muz okeaniga ochiq.", "Antarktidadan ham sovuq suv keladi."], 63, "tomonidan sovuq oqimlar"),
    ])

lesson("Hind okeani",
    figures=[ours(B + "m-hind.webp")],
    cards=[
        card("Geografik o‘rni", "Hind okeani uchinchi o‘rinda, 76 mln km². To‘rt materik orasida: Afrika, Yevrosiyo, Avstraliya, Antarktida. Asosiy qismi janubiy yarimsharda.", 65, "Hind okeani to‘rtta materik (Afrika, Yevrosiyo", fig="m-hind"),
        card("Rekordlar", "Eng sho‘r okean. Neft va gaz zaxirasi, neft tashish bo‘yicha birinchi. Marvarid ham ko‘p yig‘iladi.", 65, "neft va gaz zaxirasi va qazib olinishi"),
        card("Suvi", "Shimolda suv iliq: +25…+28 °C. Qizil dengiz eng sho‘r — 42 ‰. Bengaliya qo‘ltig‘ida sho‘rlik past, chunki Gang kabi yirik daryolar quyiladi. Eng chuqur joyi — Yava cho‘kmasi, 7729 m.", 66, "Qizil dengiz suvi eng sho‘r", fig="m-hind"),
        card("Hayoti", "Plankton ko‘p, ayrimlari kechasi nur sochadi. Skumbriya, akula, ulkan toshbaqa, dengiz iloni yashaydi. Marjon riflarida hayot eng boy.", 66, "Planktonlar orasida kechasi nur"),
    ],
    examples=[
        ex("Bengaliya nega kam sho‘r?", "Bengaliya qo‘ltig‘i issiq joyda, lekin sho‘rligi 30–34 ‰. Nega?", ["Unga Gang kabi sersuv daryolar quyiladi.", "Chuchuk suv sho‘rlikni kamaytiradi."], "Yirik daryolar quyilgani uchun", 66, "eng past Bengaliya qo‘ltig‘i", fig="m-hind"),
        ex("Vasko da Gama yo‘li", "Portugaliyadan Hindistonga Afrikani aylanib borgan kema qaysi okeanlardan o‘tadi?", ["Avval Atlantika.", "Yaxshi Umid burnidan keyin Hind okeani."], "Atlantika va Hind", 65, "da Gama Hindistonga dengiz yo‘lini ochdi (1498- y.)"),
    ],
    qs=[
        ch("Hind okeani qaysi materik bilan tutashmaydi?", ["Janubiy Amerika", "Afrika", "Avstraliya", "Antarktida"], ["U Afrika, Yevrosiyo, Avstraliya, Antarktida orasida.", "Janubiy Amerika Atlantika va Tinch okean bo‘yida."], 65, "Hind okeani to‘rtta materik (Afrika, Yevrosiyo", fig="m-hind"),
        ch("Hind okeanining eng chuqur joyi qaysi?", ["Yava cho‘kmasi", "Mariana cho‘kmasi", "Puerto-Riko cho‘kmasi"], ["U Yava oroli yonida, 7729 m.", "Yava (Zond) cho‘kmasi."], 66, "chuqurligi 7 729 m ga teng", fig="m-hind"),
        ch("Neft tashish bo‘yicha qaysi okean birinchi?", ["Hind", "Shimoliy Muz", "Atlantika"], ["Fors ko‘rfazi shu okeanda.", "Hind okeani."], 65, "neft va gaz zaxirasi va qazib olinishi"),
        ch("Hindistonga dengiz yo‘lini kim ochgan?", ["Vasko da Gama", "Kolumb", "Magellan"], ["Bu 1498-yilda bo‘lgan.", "Vasko da Gama."], 65, "da Gama Hindistonga dengiz yo‘lini ochdi (1498- y.)"),
        ch("Hind okeanidagi eng katta orol qaysi?", ["Madagaskar", "Shri-Lanka", "Tasmaniya"], ["U Afrikaning sharqida.", "Xaritada Mozambik bo‘g‘izi yonida."], 65, "Hind okeani to‘rtta materik (Afrika, Yevrosiyo", fig="m-hind"),
        ch("Okean hayoti qayerda eng boy?", ["Marjon riflari atrofida", "Eng chuqur joyda", "Muz ostida"], ["Sayoz, iliq va yorug‘ joy kerak.", "Marjon riflari — shunday joy."], 66, "jon riflari atrofida organizmlar eng ko‘p"),
    ])
sys.exit(finish())
