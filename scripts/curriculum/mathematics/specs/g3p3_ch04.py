"""Matematika 3-sinf, 3-qism: doira va aylana, ulushlar — kitobdagi 89-95-mavzular va yakuniy dars. PDF 65-86."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402

B = Book(3, 3)
one = B.one

start("math-uz-g3-p3", 4, "Doira, aylana va ulushlar",
      "grade3/g3p3-ch04-doira-ulushlar.json", first=22)




# 89-mavzu ------------------------------------------------------------
lesson(
    "Doira va aylana",
    figures=B.figs(65, 66, 67),
    cards=[
        card("Aylana va doira",
             "Aylana bir nuqta atrofida yasaladi. Bu nuqta aylananing markazi deyiladi.\n\n"
             "Aylana — doiraning chegarasi, doira esa aylana va uning ichki sohasi. Halqa aylanaga, patnis va non doiraga o‘xshaydi.",
             65, "aylana - bu doiraning chegarasi", figs=[one(65, 2), one(65, 1)]),
        card("Radius va diametr",
             "Aylana markazini uning istalgan nuqtasi bilan tutashtiruvchi kesma — radius. Markazdan o‘tib, aylananing ikki nuqtasini tutashtiruvchi kesma — diametr.\n\n"
             "Diametr ikki radiusga teng: $d = r \\cdot 2$, $r = d : 2$. Bitta aylananing barcha radiuslari teng.",
             65, "Aylananing markazi bilan uning istalgan nuqtasini", figs=[one(65, 3), one(66, 1)]),
    ],
    examples=[
        ex("Daraxtli yo‘lak",
           "Bo‘lishni bajaring: X $1325 : 5$, I $3780 : 12$, N $4080 : 2$, O $6186 : 6$, Y $3192 : 7$, B $8940 : 10$, O $5588 : 11$. Uch xonali javoblarni o‘sish tartibida joylashtiring.",
           ["X 265, I 315, Y 456, O 508, B 894 — uch xonali, o‘sish tartibida: X-I-Y-O-B.",
            "Qolganlari to‘rt xonali: O 1031, N 2040 — ular ham o‘sish tartibida so‘z oxiriga qo‘shiladi.",
            "So‘z: XIYOBON — bir yoki ikki tomoniga daraxt ekilgan yo‘lak."],
           "XIYOBON", 66, "Uch xonali javoblarni o‘sish tartibida joylashtiring"),
        ex("Arg‘imchoq",
           "To‘rt bola arg‘imchoq uchdi: har gal uch kishi uchib, bittasi qarab turdi. Jasur hammadan ko‘p — 10 marta, Aziza hammadan kam — 7 marta uchdi. Madina va Akmal necha martadan uchgan?",
           ["Har gal 3 kishi uchadi, demak jami uchishlar soni 3 ga bo‘linadi.",
            "Madina va Akmal 7 dan ko‘p, 10 dan kam: 8 yoki 9 marta. $10 + 7 + 8 + 8 = 33$ — 3 ga bo‘linadi; 34 va 35 bo‘linmaydi.",
            "Demak, 11 marta uchilgan: Madina 8, Akmal 8 marta."],
           "Jasur 10, Madina 8, Akmal 8, Aziza 7", 67, "har bir bola necha martadan"),
    ],
    qs=[
        num("Yumaloq maydonchaning diametri 40 m 6 dm. Uning radiusi necha detsimetr?", "203",
            ["40 m 6 dm $= 406$ dm.", "Radius diametrning yarmi: $406 : 2 = 203$ dm $= 20$ m 3 dm."],
            66, "Yumaloq maydonchaning diametri 40 m 6 dm", fig=one(66, 2)),
        num("78 ta chinor, qayrag‘och undan 18 ta ko‘p, akatsiya qayrag‘ochdan 3 marta kam keltirildi. Jami nechta ko‘chat?", "206",
            ["Qayrag‘och: $78 + 18 = 96$ ta.", "Akatsiya: $96 : 3 = 32$ ta.", "$78 + 96 + 32 = 206$ ta."],
            66, "Hammasi bo‘lib nechta ko‘chat olib kelingan?", fig=one(66, 3)),
        num("Hisoblang: $100000 \\cdot 293$.", "29300000",
            ["100 000 ga ko‘paytirish — songa beshta nol yozish.", "$293 \\cdot 100000 = 29300000$."],
            67, "Doira va aylana 7. Hisoblang"),
        num("Kvadrat gulpushtining tomoni $a = 1$ m 8 dm. Uning yuzi necha dm²?", "324",
            ["1 m 8 dm $= 18$ dm.", "$18 \\cdot 18 = 324$ dm²."],
            67, "Har bir gulpushtining yuzini toping"),
        num("Gulpushtining yuzi 324 dm² $= 32400$ cm². Bitta gulga $b = 9$ cm² yer kerak. Gulpushtiga nechta gul ekiladi?", "3600",
            ["324 dm² $= 32400$ cm² (1 dm² $= 100$ cm²).", "$32400 : 9 = 3600$ ta gul."],
            67, "Bitta bunday gulpushtiga"),
        num("Bog‘da $n = 12$ ta yumaloq va undan 2 marta ko‘p kvadrat gulpushti bor. Jami nechta gulpushti?", "36",
            ["Kvadrat: $12 \\cdot 2 = 24$ ta.", "$12 + 24 = 36$ ta."],
            67, "Bog‘da jami nechta gulpushti bor?"),
        num("36 ta gulpushtining har biriga 3600 tadan gul ketadi. Jami nechta gul ko‘chati kerak?", "129600",
            ["$36 \\cdot 3600$.", "$36 \\cdot 36 = 1296$, ikki nol qo‘shamiz: $129600$."],
            67, "jami nechta gul ko‘chati olib kelish kerak"),
        num("570 240 soni 2, 3, 4, 5, 6, 7, 9 va 11 sonlaridan qaysi biriga bo‘linmaydi?", "7",
            ["Raqamlar yig‘indisi 18 — 2, 3, 6, 9 ga bo‘linadi; 0 bilan tugaydi — 5 ga; 40 — 4 ga; $570240 : 11 = 51840$.",
             "$570240 : 7 = 81462$ (qoldiq 6) — 7 ga bo‘linmaydi."],
            67, "570240 soni 2, 3, 4, 5, 6, 7, 9 va 11"),
        ch("Qaysi doiraning diametri eng katta: OA = 7 dm 3 cm, OB = 72 cm (radiuslar), CD = 156 cm (diametr), OM = 740 mm (radius)?",
           ["CD = 156 cm bo‘lgan doira", "OA = 7 dm 3 cm bo‘lgan doira", "OM = 740 mm bo‘lgan doira", "OB = 72 cm bo‘lgan doira"],
           ["Diametrlar: $73 \\cdot 2 = 146$ cm, $72 \\cdot 2 = 144$ cm, $156$ cm, $74 \\cdot 2 = 148$ cm.", "Eng kattasi — 156 cm."],
           67, "Qaysi doiraning diametri eng katta?", fig=one(67, 1)),
        ch("Aylananing markazidan o‘tib, uning ikki nuqtasini tutashtiruvchi kesma qanday ataladi?",
           ["Diametr", "Radius", "Markaz", "Doira"],
           ["Radius markazni aylananing bitta nuqtasi bilan tutashtiradi.", "Markazdan o‘tib, ikki nuqtani tutashtiruvchi kesma — diametr (rasmdagi BC)."],
           65, "Aylananing markazidan o‘tib, uning ikkita nuqtasini", fig=one(65, 3)),
    ],
)
# 90-mavzu ------------------------------------------------------------
lesson(
    "Aylana yasash",
    figures=B.figs(68, 69, 70),
    cards=[
        card("Sirkul bilan aylana yasash",
             "1) Aylananing markazi bo‘lgan nuqta belgilanadi.\n"
             "2) Sirkulning ignali uchi bilan qalamli uchi orasidagi masofa radiusga teng qilib ochiladi.\n"
             "3) Sirkul holatini o‘zgartirmay, ignali uchi markazga qo‘yiladi va qalamli uchi bilan aylana chiziladi.",
             68, "Aylana sirkul yordamida yasaladi", figs=[one(68, 3), one(68, 1)]),
        card("Qo‘lda va sirkulda",
             "Qo‘lda chizilgan aylana sirkulda chizilganiga to‘liq ustma-ust tushmaydi: aylananing barcha nuqtalari markazdan bir xil masofada bo‘lishi kerak.\n\n"
             "Aylanaga markazdan bir nechta radius o‘tkazilsa, ular aylanani shuncha bo‘lakka bo‘ladi: 3 ta radius — 3 bo‘lak, 6 ta radius — 6 bo‘lak.",
             69, "qo‘lda chizgan aylana bilan sirkulda", figs=[one(69, 1), one(70, 1)]),
        card("Shakllar",
             "Ko‘pburchakning tomonlari kesmalardan iborat va u yopiq. Uchburchak, kvadrat, beshburchak, oltiburchak — ko‘pburchaklar.\n\n"
             "Aylana — yopiq egri chiziq, unda burchak yo‘q.",
             68, "Ushbu shakllar orasidan", figs=[one(68, 2)]),
    ],
    examples=[
        ex("Qulay usulda",
           "Qulay usulda hisoblang: $459 + 819 + 541$ va $8 \\cdot 426 \\cdot 125$.",
           ["$459 + 541 = 1000$, $1000 + 819 = 1819$.", "$8 \\cdot 125 = 1000$, $1000 \\cdot 426 = 426000$."],
           "1 819 va 426 000", 69, "Qulay usulda hisoblang"),
        ex("Katakchalar",
           "Katakchalarga mos sonlarni yozing: $481 + \\square = 491$, $900 - \\square = 899$, $518 \\cdot \\square = 0$, $972 : \\square = 1$.",
           ["$491 - 481 = 10$; $900 - 899 = 1$.", "Songa 0 ni ko‘paytirsak 0 chiqadi; son o‘ziga bo‘linsa 1 chiqadi."],
           "10; 1; 0; 972", 70, "Katakchalarga shunday sonlar yozingki"),
    ],
    qs=[
        ch("Rasmdagi shakllar orasida nechta ko‘pburchak bor?",
           ["5 ta", "3 ta", "7 ta", "9 ta"],
           ["Ko‘pburchaklar: uchburchak, ikkita kvadrat, oltiburchak, beshburchak.",
            "Yurak, aylana, kesma va to‘lqinsimon chiziq ko‘pburchak emas. Demak, 5 ta."],
           68, "ko‘pburchaklarni; d) to‘g‘ri to‘rtburchaklarni", fig=one(68, 2)),
        num("Bir markazdan ikki aylana chizildi: birining radiusi 5 cm, ikkinchisiniki undan 20 mm kichik. Ikkinchi aylananing radiusi necha santimetr?", "3",
            ["20 mm $= 2$ cm.", "$5 - 2 = 3$ cm."],
            68, "ikkinchisining radiusi esa undan 20 mm kichik"),
        num("Radiusi 4 cm bo‘lgan aylanada 3 ta radius o‘tkazildi. Ular aylanani nechta bo‘lakka bo‘ladi?", "3",
            ["Har ikki qo‘shni radius orasida bitta bo‘lak hosil bo‘ladi.", "3 ta radius — 3 ta bo‘lak."],
            69, "Bu radiuslar aylanani nechta bo‘lakka bo‘ladi?"),
        num("Qulay usulda hisoblang: $583 + 186 + 417 + 114$.", "1300",
            ["$583 + 417 = 1000$, $186 + 114 = 300$.", "$1000 + 300 = 1300$."],
            69, "Qulay usulda hisoblang"),
        num("Qulay usulda hisoblang: $56 \\cdot 5 \\cdot 2 \\cdot 4 \\cdot 25$.", "56000",
            ["$5 \\cdot 2 = 10$, $4 \\cdot 25 = 100$.", "$56 \\cdot 10 \\cdot 100 = 56000$."],
            69, "Qulay usulda hisoblang"),
        num("Mehmonxonaga 18 ta shar ilindi. Bu yo‘lakdagidan 7 ta kam, Azizaning xonasidagidan 5 ta ko‘p. Uyga jami nechta shar ilingan?", "56",
            ["Yo‘lakda: $18 + 7 = 25$ ta.", "Azizaning xonasida: $18 - 5 = 13$ ta.", "$18 + 25 + 13 = 56$ ta."],
            69, "U mehmonxonaga 18 ta shar ildi"),
        num("Har bir sovg‘ada $x$ ta konfet bor. 80 ta sovg‘aga 960 ta konfet ketdi. $x$ = ?", "12",
            ["Tenglama: $x \\cdot 80 = 960$.", "$x = 960 : 80 = 12$. Tekshirish: $12 \\cdot 80 = 960$."],
            70, "hamma sovg‘alarga 960 ta konfet"),
        num("Qizlar 270 ta, o‘g‘il bolalar $y$ ta tabriknoma tayyorlashdi, jami 420 ta. $y$ = ?", "150",
            ["Tenglama: $270 + y = 420$.", "$y = 420 - 270 = 150$."],
            70, "Jami 420 ta tabriknoma"),
        num("Tenglamani yeching: $x \\cdot 3 = 201 \\cdot 20$. $x$ = ?", "1340",
            ["$201 \\cdot 20 = 4020$.", "$x = 4020 : 3 = 1340$. Tekshirish: $1340 \\cdot 3 = 4020$."],
            70, "Tenglamalarni tekshirishlar bilan yeching"),
        num("Tenglamani yeching: $y : 30 = 521 + 427$. $y$ = ?", "28440",
            ["$521 + 427 = 948$.", "$y = 948 \\cdot 30 = 28440$. Tekshirish: $28440 : 30 = 948$."],
            70, "Tenglamalarni tekshirishlar bilan yeching"),
    ],
)
# 91-mavzu ------------------------------------------------------------
lesson(
    "Aylana yordamida naqsh chizish",
    figures=B.figs(71, 72),
    cards=[
        card("Sirkulsiz aylana",
             "Aylanani sirkulsiz ham chizish mumkin: ipning bir uchini markazga mahkamlab, ikkinchi uchiga qalam bog‘lanadi. Ip tarang holda qalam markaz atrofida aylantiriladi.\n\n"
             "Ipning markazdan qalamgacha bo‘lgan uzunligi — aylananing radiusi.",
             71, "qanday qilib sirkulsiz aylana chizish", figs=[one(71, 1), one(71, 2)]),
        card("Sirkul bilan gul chizish qoidalari",
             "1. Sirkul bilan aylana chiziladi.\n"
             "2. Sirkul holati o‘zgartirilmay, ignasi aylananing istalgan nuqtasiga qo‘yilib, yana aylana chiziladi.\n"
             "3–7. Har bir yangi aylananing birinchi aylana bilan kesishish nuqtasi keyingi aylana uchun markaz qilib olinadi.\n"
             "8. Hosil bo‘lgan gul bo‘yaladi.",
             72, "Har bir yangi aylananing birinchi aylana bilan kesishish", figs=[one(71, 3), one(72, 1)]),
        card("Aylanalardan naqsh",
             "Bir xil radiusli aylanalarni bir qatorda, bir-birining markazidan o‘tkazib chizsak, takrorlanuvchi naqsh hosil bo‘ladi.\n\n"
             "Kesishgan qismlarni turli ranglarga bo‘yab, chiroyli ornament olish mumkin.",
             72, "Bu naqshni qanday chizishni o‘rganing", figs=[one(72, 2)]),
    ],
    examples=[
        ex("Ip bilan aylana",
           "Radiusi 3 cm bo‘lgan aylanani sirkulsiz chizish kerak. Ipni qanday tayyorlash kerak?",
           ["Ipning bir uchini markaz nuqtaga mahkamlaymiz.", "Markazdan qalamgacha ip uzunligi radiusga — 3 cm ga teng bo‘lishi kerak.", "Ipni tarang tutib, qalamni markaz atrofida aylantiramiz."],
           "Markazdan qalamgacha 3 cm ip", 71, "Shu usullardan biri bilan aylana chizing", fig=one(71, 2)),
        ex("Gul nechta aylanadan",
           "Qoidalar bo‘yicha gul chizildi: 1-qadamda bitta aylana, keyingi har bir qadamda bitta yangi aylana. 7-qadamdan keyin nechta aylana bo‘ladi?",
           ["Har bir qadamda bitta aylana qo‘shiladi.", "1-qadamdan 7-qadamgacha 7 ta qadam — 7 ta aylana: markaziy aylana va uning atrofida 6 ta."],
           "7 ta aylana", 71, "Sirkul yordamida gulni qanday chizish", fig=one(71, 3)),
    ],
    qs=[
        num("Amallarni bajaring: $935750 - 380 \\cdot (490 : 70) \\cdot 10$.", "909150",
            ["$490 : 70 = 7$; $380 \\cdot 7 = 2660$; $2660 \\cdot 10 = 26600$.", "$935750 - 26600 = 909150$."],
            72, "Amallarni bajaring"),
        num("Amallarni bajaring: $(2748 + 3696) : 6 \\cdot 20 + 178320$.", "199800",
            ["$2748 + 3696 = 6444$; $6444 : 6 = 1074$; $1074 \\cdot 20 = 21480$.", "$21480 + 178320 = 199800$."],
            72, "Amallarni bajaring"),
        num("Gul chizishda markaziy aylana atrofida nechta aylana chiziladi (1-qadamdagi aylanadan tashqari)?", "6",
            ["Jami 7 ta aylana chiziladi.", "Birinchisidan tashqari: $7 - 1 = 6$ ta."],
            72, "nuqtasini keyingi aylanalar uchun", fig=one(71, 3)),
        ch("Sirkul bilan gul chizishda ikkinchi aylanani chizishdan oldin sirkul bilan nima qilinadi?",
           ["Ochilishi o‘zgartirilmaydi, ignasi birinchi aylana ustiga qo‘yiladi", "Sirkul kengroq ochiladi", "Sirkul torroq ochiladi", "Ignasi birinchi aylananing markazida qoldiriladi"],
           ["Barcha aylanalar bir xil radiusli bo‘lishi kerak.", "Ignasi aylananing istalgan nuqtasiga qo‘yiladi."],
           72, "ignasini aylananing istalgan joyiga"),
        ch("Gul chizishda 3–7-aylanalarning markazi qayerda olinadi?",
           ["Yangi aylananing birinchi aylana bilan kesishish nuqtasida", "Har doim birinchi aylananing markazida", "Ixtiyoriy joyda, aylanadan tashqarida", "Diametrning o‘rtasida"],
           ["Qoida: har bir yangi aylananing birinchi aylana bilan kesishish nuqtasi keyingi aylana uchun markaz bo‘ladi."],
           72, "nuqtasini keyingi aylanalar uchun"),
        ch("Ip va qalam bilan aylana chizilganda ipning markazdan qalamgacha uzunligi nimaga teng?",
           ["Radiusga", "Diametrga", "Aylana uzunligiga", "Ikki diametrga"],
           ["Markazdan aylananing nuqtasigacha masofa — radius."],
           71, "qanday qilib sirkulsiz aylana chizish", fig=one(71, 2)),
        ch("Sirkul bilan chizilgan gulda barcha aylanalarning radiusi qanday?",
           ["Hammasi teng", "Har biri oldingisidan katta", "Har biri oldingisidan kichik", "Ikkitasi teng, qolganlari har xil"],
           ["Sirkulning holati o‘zgartirilmaydi.", "Demak, barcha aylanalar bir xil radiusli."],
           72, "o‘zgartirmagan holda, uning"),
    ],
)
# 92-mavzu ------------------------------------------------------------
lesson(
    "Doirani teng bo‘laklarga bo‘lish",
    figures=B.figs(73, 74, 75),
    cards=[
        card("Sektor",
             "Doiraning markazidan istalgan miqdorda radius o‘tkazish mumkin. Doira radiuslar bilan bo‘laklarga bo‘linsa, har bir bo‘lak sektor deb ataladi.\n\n"
             "Doirani o‘rtasidan bir marta buklasak — 2 ta teng bo‘lak, yana bir marta buklasak — 4 ta teng sektor hosil bo‘ladi.",
             73, "Doiraning markazidan istalgan miqdorda radius", figs=[one(73, 4), one(73, 3)]),
        card("Vitraj",
             "Rangli shisha bo‘laklaridan ishlangan rasm vitraj deb ataladi. Yumaloq vitrajlar ko‘pincha teng sektorlardan — bir xil takrorlanuvchi simmetrik bo‘laklardan tuziladi.\n\n"
             "Gorizontal va vertikal diametrlar doirani 4 ta teng sektorga bo‘ladi, har bir sektorning burchagi to‘g‘ri burchak.",
             73, "Rangli shisha bo‘laklaridan ishlangan rasm vitraj", figs=[one(73, 1), one(73, 2)]),
    ],
    examples=[
        ex("Ko‘rgazma",
           "Ko‘rgazmaga birinchi kun 1417 kishi, ikkinchi kun undan 218 kishi ko‘p keldi. Uch kunda 4924 kishi kelgan bo‘lsa, uchinchi kun necha kishi kelgan?",
           ["Ikkinchi kun: $1417 + 218 = 1635$ kishi.", "Ikki kunda: $1417 + 1635 = 3052$ kishi.", "Uchinchi kun: $4924 - 3052 = 1872$ kishi."],
           "1872 kishi", 75, "uchinchi kun ko‘rgazmaga necha nafar"),
        ex("Tekshirish bilan",
           "Bajaring va tekshiring: $7305 - 2879$ va $2064 : 8$.",
           ["$7305 - 2879 = 4426$; tekshirish: $4426 + 2879 = 7305$.", "$2064 : 8 = 258$; tekshirish: $258 \\cdot 8 = 2064$."],
           "4426 va 258", 74, "Amallarni tushuntirish bilan bajaring"),
    ],
    qs=[
        num("Doira o‘rtasidan ikki buklandi, keyin yana ikki buklandi. Ochilganda nechta teng bo‘lak hosil bo‘ladi?", "4",
            ["Birinchi buklashda — 2 bo‘lak.", "Ikkinchi buklashda har bo‘lak yana 2 ga bo‘linadi: $2 \\cdot 2 = 4$."],
            73, "Endi nechta bo‘lak hosil bo‘ldi?", fig=one(73, 3)),
        ch("Doira radiuslar bilan bo‘laklarga bo‘linganda hosil bo‘lgan har bir bo‘lak qanday ataladi?",
           ["Sektor", "Diametr", "Aylana", "Kesma"],
           ["Radiuslar bilan ajratilgan doira bo‘lagi — sektor."],
           73, "natijada hosil bo‘lgan har bir", fig=one(73, 4)),
        ch("Doirada gorizontal va vertikal diametrlar o‘tkazildi. Hosil bo‘lgan sektorlar haqida nima deyish mumkin?",
           ["4 ta sektor, har birining burchagi to‘g‘ri", "2 ta sektor, burchaklari o‘tmas", "4 ta sektor, burchaklari o‘tkir", "8 ta sektor, burchaklari to‘g‘ri"],
           ["Ikki diametr doirani 4 bo‘lakka bo‘ladi.", "Gorizontal va vertikal chiziqlar to‘g‘ri burchak hosil qiladi."],
           74, "Har bir sektorning burchagi"),
        num("Hisoblang: $895 \\cdot 56$.", "50120",
            ["$895 \\cdot 50 = 44750$, $895 \\cdot 6 = 5370$.", "$44750 + 5370 = 50120$."],
            74, "Amallarni tushuntirish bilan bajaring"),
        num("Vitrajda shaffof bo‘laklar rangli bo‘laklardan 3 marta ko‘p, jami 596 ta bo‘lak. Shaffof bo‘laklar nechta?", "447",
            ["Rangli bo‘laklarni 1 qism desak, shaffoflar 3 qism, jami 4 qism.", "1 qism: $596 : 4 = 149$.", "Shaffof: $149 \\cdot 3 = 447$ ta."],
            74, "shaffof bo‘laklar rangli bo‘laklardan 3 marta"),
        num("Vitraj: bo‘yi 1 m 3 dm, eni 80 cm bo‘lgan to‘g‘ri to‘rtburchak shisha va har birining yuzi undan 2 marta kichik bo‘lgan ikkita yumaloq shisha. Umumiy yuzi necha cm²?", "20800",
            ["1 m 3 dm $= 130$ cm; $130 \\cdot 80 = 10400$ cm².", "Bitta yumaloq: $10400 : 2 = 5200$ cm²; ikkitasi $10400$ cm².", "$10400 + 10400 = 20800$ cm²."],
            74, "vitrajning umumiy yuzini toping", fig=one(74, 1)),
        ch("Yumaloq vitraj bo‘laklari soni 12 ga bo‘linishi kerak. Qaysi qatorda sektorlar sonining to‘g‘ri misollari bor?",
           ["12, 24, 36", "6, 12, 18", "10, 20, 30", "4, 8, 12"],
           ["12 ga bo‘linadigan sonlar: 12, 24, 36, 48, …", "6, 18, 10, 20, 30, 4, 8 sonlari 12 ga bo‘linmaydi."],
           74, "nechta sektor bo‘lishi mumkin"),
        ch("ABCDEFKMN siniq chizig‘ida qaysi burchaklar to‘g‘ri burchak?",
           ["B va C", "E va K", "D va M", "F va E"],
           ["B da gorizontal AB va vertikal BC tutashadi, C da vertikal BC va gorizontal CD.", "E, F, K — o‘tkir, D va M — o‘tmas burchaklar."],
           75, "Burchaklarni uchta ustunga yozing", fig=one(75, 1)),
        ch("Vitraj chizmasi 30 cm va 40 cm. Tayyor vitrajning yuzi 48 m². Uning eni va bo‘yi qancha?",
           ["6 m va 8 m", "3 m va 4 m", "12 m va 4 m", "30 m va 40 m"],
           ["Chizma yuzi: $30 \\cdot 40 = 1200$ cm². 48 m² $= 480000$ cm² — bu $480000 : 1200 = 400$ marta katta.",
            "$400 = 20 \\cdot 20$, demak har bir o‘lcham 20 marta katta: $30 \\cdot 20 = 600$ cm $= 6$ m, $40 \\cdot 20 = 800$ cm $= 8$ m."],
           75, "Tayyor vitrajning yuzi 48"),
        num("Sxema bo‘yicha hisoblang: $(8505 : 45 - 67) \\cdot (20700 : 900)$.", "2806",
            ["$8505 : 45 = 189$; $189 - 67 = 122$.", "$20700 : 900 = 23$.", "$122 \\cdot 23 = 2806$."],
            75, "Sxemadan foydalanib, ifoda tuzing", fig=one(75, 2)),
    ],
)
finish()
