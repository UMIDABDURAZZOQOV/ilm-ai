"""Matematika 3-sinf, 1-qism: masalalar, narx-qiymat va vaqt — kitobdagi 35-39-mavzular va yakuniy dars, 36-darsdan boshlab. PDF 111-127."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonspec import *  # noqa: E402,F403
from rep import Book  # noqa: E402
B = Book(3, 1)
one = B.one
start("math-uz-g3-p1", 3, "Masalalar, narx-qiymat va vaqt",
      "grade3/g3p1-ch04-masalalar-vaqt.json", first=36)

# 35-mavzu ------------------------------------------------------------
lesson(
    "Masalalar yechish: ishlab chiqarish",
    figures=B.figs(111, 112, 113),
    cards=[
        card("Masalani yechish tartibi",
             "1) Nima ma’lum va nimani topish kerakligini aniqlaymiz.\n"
             "2) Ifoda yoki tenglama tuzamiz.\n"
             "3) Amallar tartibida hisoblaymiz va javobni tekshiramiz.\n\n"
             "Masalan: 8 dona g‘isht uchun 32 kg loy kerak — bitta g‘ishtga $32 : 8 = 4$ kg.",
             111, "8 dona g‘isht ishlab chiqarish uchun 32 kg loy", figs=[one(111, 1)]),
        card("Son nuridagi tenglamalar",
             "Chizmada noma’lum son va unga qo‘shilgan (yoki ayrilgan) son ko‘rsatiladi. Masalan, $n + 45\\,860 = 510\\,390$ bo‘lsa, noma’lum qo‘shiluvchi: $n = 510\\,390 - 45\\,860$.",
             112, "Chizma asosida tenglamalar yozing", figs=[one(112, 1)]),
    ],
    examples=[
        ex("O‘ylangan son",
           "Elbek bir sonni o‘yladi, unga 13 600 ni qo‘shib, 70 va 8 300 ning ko‘paytmasiga teng son oldi. U qanday sonni o‘ylagan?",
           ["Tenglama: $x + 13\\,600 = 70 \\cdot 8\\,300 = 581\\,000$.", "$x = 581\\,000 - 13\\,600 = 567\\,400$.", "Tekshiruv: $567\\,400 + 13\\,600 = 581\\,000$."],
           "$567\\,400$", 112, "Elbek qanday sonni o‘ylagan?"),
        ex("Amallar tartibi",
           "Hisoblang: $(5\\,000 - 87 \\cdot 39) \\cdot (90 \\cdot 205 - 12\\,730) + 6\\,300 : 90$.",
           ["$87 \\cdot 39 = 3\\,393$; $5\\,000 - 3\\,393 = 1\\,607$.", "$90 \\cdot 205 = 18\\,450$; $18\\,450 - 12\\,730 = 5\\,720$.",
            "$1\\,607 \\cdot 5\\,720 = 9\\,192\\,040$; $6\\,300 : 90 = 70$.", "$9\\,192\\,040 + 70 = 9\\,192\\,110$."],
           "$9\\,192\\,110$", 112, "(5 000 - 87 ■ 39) (90 ■ 205 - 12 730)"),
    ],
    qs=[
        ch("Qaysi taqqoslash to‘g‘ri?",
           ["4 dm < 404 mm", "6 m < 59 dm", "73 cm < 7 cm 3 mm", "$78\\,000 : 6\\,000 > 78\\,000 \\cdot 3\\,000$"],
           ["4 dm $= 400$ mm, $400 < 404$ — to‘g‘ri.", "6 m $= 60$ dm $> 59$ dm; 73 cm $= 730$ mm $> 73$ mm.",
            "$78\\,000 : 6\\,000 = 13$, $78\\,000 \\cdot 3\\,000$ esa juda katta — qolganlari noto‘g‘ri."],
           111, "6 m 59 dm 73 cm 7 cm 3 mm"),
        num("Rasmga qarang: kartoshka 1 kg — 6 300 so‘m, yog‘ 1 l — 16 500 so‘m. Hamid 7 kg kartoshka va 3 shisha (litrlik) yog‘ oldi. U jami necha so‘m sarfladi?", "93600",
            ["Kartoshka: $6\\,300 \\cdot 7 = 44\\,100$ so‘m.", "Yog‘: $16\\,500 \\cdot 3 = 49\\,500$ so‘m.", "Jami: $44\\,100 + 49\\,500 = 93\\,600$ so‘m. (100 000 dan $6\\,400$ so‘m qoladi.)"],
            111, "U barcha xarid uchun qancha pul sarflaydi?", fig=one(111, 2)),
        num("8 dona g‘isht uchun 32 kg loy kerak. 14 250 dona g‘isht uchun necha kilogramm loy kerak?", "57000",
            ["Bitta g‘isht: $32 : 8 = 4$ kg.", "$14\\,250 \\cdot 4 = 57\\,000$ kg."],
            111, "14 250 dona g‘isht ishlab chiqarish uchun"),
        num("Hisoblang va santimetrda yozing: 3 m 6 dm − 2 m 7 dm + 14 dm + 5 m + 32 cm.", "762",
            ["Santimetrda: $360 - 270 + 140 + 500 + 32$.", "$90 + 140 = 230$; $230 + 500 = 730$; $730 + 32 = 762$ cm."],
            111, "b) 3 m 6 dm - 2 m 7 dm + 14 dm + 5 m + 32 cm"),
        num("Rasmdagi a) chizmaga qarang: $n + 45\\,860 = 510\\,390$. $n$ ni toping.", "464530",
            ["Noma’lum qo‘shiluvchi = yig‘indi − ma’lum qo‘shiluvchi.", "$n = 510\\,390 - 45\\,860 = 464\\,530$."],
            112, "Chizma asosida tenglamalar yozing", fig=one(112, 1)),
        num("Mohigul 200 000 dan o‘ylagan sonini ayirib, 156 va 708 ning ko‘paytmasiga teng natija oldi. U qanday sonni o‘ylagan?", "89552",
            ["$156 \\cdot 708 = 110\\,448$.", "$200\\,000 - y = 110\\,448$, demak $y = 200\\,000 - 110\\,448 = 89\\,552$."],
            112, "Mohigul 200 000 dan o‘ylagan sonini ayirib"),
        num("Jadvaldagi retsept bo‘yicha xamirning massasi necha kilogramm bo‘ladi?", "459",
            ["$100 + 1 + 80 + 60 = 241$.", "$23 + 120 + 25 + 50 = 218$.", "$241 + 218 = 459$ kg."],
            112, "Xamirning massasi necha", fig=one(112, 3)),
        ch("Rasmdagi ikkala ifodani amallar tartibida hisoblang va natijalarga mos harflarni yozing. Qaysi so‘zlar yashirilgan?",
           ["KIRIM va CHIQIM", "KIRIM va CHIQIN", "MIRIK va CHIQIM", "KIRIT va MOQICH"],
           ["a) $63\\,000 : 70 = 900$ (K), $45 \\cdot 3\\,546 = 159\\,570$ (I), $900 + 159\\,570 = 160\\,470$ (R), $760\\,102 - 160\\,470 = 599\\,632$ (I), $599\\,632 + 65\\,879 = 665\\,511$ (M).",
            "b) $5\\,600 : 70 = 80$ (CH), $80 \\cdot 27 = 2\\,160$ (I), $46\\,923 - 2\\,160 = 44\\,763$ (Q), $6 \\cdot 44\\,763 = 268\\,578$ (I), $268\\,578 + 28\\,158 = 296\\,736$ (M).",
            "KIRIM — keladigan pul, CHIQIM — sarflanadigan pul."],
           113, "Ushbu ifodalarda qanday so‘zlar yashirilgan?", fig=one(113, 1)),
        num("Rasmdagi katta uchburchak kichik uchburchaklardan tuzilgan. Bo‘yalgan eng kichik uchburchakning massasi 1 kg bo‘lsa (hamma joyi bir xil qalinlikda), butun uchburchakning massasi necha kilogramm?", "64",
            ["Eng tepadagi uchburchak 4 ta eng kichik uchburchakdan iborat: 4 kg.", "Uning kattaroq qismi shunday 4 ta uchburchakdan: $4 \\cdot 4 = 16$ kg.",
             "Butun uchburchak 4 ta shunday qismdan: $16 \\cdot 4 = 64$ kg."],
            113, "butun uchburchakning massasi", fig=one(113, 2)),
        num("Non zavodi soatiga 800 paket teshikkulcha chiqaradi, ish kuni 8 soat. Aprel oyida (30 kun) har kuni ishlab, necha paket teshikkulcha pishirgan?", "192000",
            ["Bir kunda: $800 \\cdot 8 = 6\\,400$ paket.", "Aprelda 30 kun: $6\\,400 \\cdot 30 = 192\\,000$ paket."],
            113, "Aprel oyida novvoyxona har kuni ishlab"),
    ])
# 36-mavzu ------------------------------------------------------------
lesson(
    "Masalalar yechish: daromad, xarajat va foyda",
    figures=B.figs(114, 115, 116),
    cards=[
        card("Daromad, xarajat va foyda",
             "Daromad — mahsulotni sotishdan olingan pul.\n"
             "Xarajat — tovar ishlab chiqarishga sarflangan mablag‘.\n"
             "Foyda — daromad va xarajat o‘rtasidagi farq:\n\n"
             "Foyda = Daromad − Xarajat.",
             116, "Foyda = Daromad - Xarajat", figs=[one(114, 1)]),
        card("Kvadrat metr va kvadrat detsimetr",
             "$1$ m² $= 100$ dm². Masalan, $45$ m² $13$ dm² $= 4\\,500 + 13 = 4\\,513$ dm².\n"
             "Yuzlarni qo‘shish va ayirishdan oldin ularni bir xil birlikka o‘tkazamiz.",
             115, "Javoblarni kvadrat detsimetrlarda ifodalang."),
    ],
    examples=[
        ex("Yuzlar bilan amallar",
           "Hisoblang va kvadrat detsimetrda yozing: 49 m² 25 dm² − 26 m² 63 dm² + 17 m² 24 dm².",
           ["$4\\,925 - 2\\,663 = 2\\,262$ dm².", "$2\\,262 + 1\\,724 = 3\\,986$ dm²."],
           "3 986 dm²", 115, "b) 49 m2 25 dm2 - 26 m2 63 dm2"),
        ex("Yuzlar bilan amallar",
           "Hisoblang va kvadrat detsimetrda yozing: 19 m² 22 dm² + 46 m² 39 dm² − 18 m² 73 dm².",
           ["$1\\,922 + 4\\,639 = 6\\,561$ dm².", "$6\\,561 - 1\\,873 = 4\\,688$ dm²."],
           "4 688 dm²", 116, "a) 19 m2 22 dm2 + 46 m2 39 dm2"),
    ],
    qs=[
        ch("Diagrammaga qarang. Qaysi oyda Ominaning xarajatlari ko‘proq bo‘lgan?",
           ["Fevralda", "Yanvarda", "Teng", "Aniqlab bo‘lmaydi"],
           ["Sport va ekskursiya xarajatlari ikkala oyda bir xil.", "Fevralda o‘quv qurollari, transport va ovqatlanishga ko‘proq sarflangan (ko‘k ustunlar uzunroq).", "Demak fevralda xarajat ko‘p."],
           114, "qaysi oyda Ominaning xarajatlari", fig=one(114, 2)),
        num("Hisoblang va kvadrat detsimetrda yozing: 45 m² 13 dm² + 37 m² 92 dm² − 23 m² 65 dm².", "5940",
            ["$4\\,513 + 3\\,792 = 8\\,305$ dm².", "$8\\,305 - 2\\,365 = 5\\,940$ dm²."],
            115, "a) 45 m2 13 dm2 + 37 m2 92 dm2"),
        num("Hisoblang va kvadrat detsimetrda yozing: 61 m² 92 dm² + 14 m² 92 dm² · 7.", "16636",
            ["Avval ko‘paytirish: $1\\,492 \\cdot 7 = 10\\,444$ dm².", "$6\\,192 + 10\\,444 = 16\\,636$ dm²."],
            115, "d) 61 m2 92 dm2 + 14 m2 92 dm2 ■ 7"),
        ch("Rasmdagi mato bo‘laklaridan qaysi birining yuzi eng katta? (Birinchisi tomoni 28 cm bo‘lgan kvadrat.)",
           ["Tomoni 28 cm bo‘lgan kvadrat", "21 cm × 37 cm bo‘lak", "32 cm × 24 cm bo‘lak", "Hammasi teng"],
           ["$28 \\cdot 28 = 784$ cm².", "$21 \\cdot 37 = 777$ cm²; $32 \\cdot 24 = 768$ cm².", "Eng kattasi — kvadrat."],
           115, "Qaysi mato bo‘lagining yuzi kattaroq?", fig=one(115, 1)),
        ch("Taqqoslang: $2\\,175 : 75$ va $2\\,175 : 29$.",
           ["$2\\,175 : 75 < 2\\,175 : 29$", "$2\\,175 : 75 > 2\\,175 : 29$", "$2\\,175 : 75 = 2\\,175 : 29$", "Taqqoslab bo‘lmaydi"],
           ["Bir xil sonni kattaroq songa bo‘lsak, bo‘linma kichikroq bo‘ladi.", "$75 > 29$, demak $2\\,175 : 75 < 2\\,175 : 29$ ($29 < 75$)."],
           115, "h) 2 175 : 75 □ 2 175 : 29"),
        ch("Bitta darparda uchun 25 m shoyi, 13 m tafta va 7 m bog‘ich kerak. Jadvalga qarang: qaysi tumandagi do‘kondan xarid qilish arzonroq?",
           ["Yashnobod", "Chilonzor", "Yunusobod", "Hammasida teng"],
           ["Chilonzor: $25 \\cdot 76\\,000 + 13 \\cdot 36\\,000 + 7 \\cdot 15\\,000 = 2\\,473\\,000$.",
            "Yunusobod: $1\\,800\\,000 + 442\\,000 + 196\\,000 = 2\\,438\\,000$.",
            "Yashnobod: $1\\,825\\,000 + 429\\,000 + 147\\,000 = 2\\,401\\,000$ — eng arzon."],
           115, "Qaysi do‘kondan xarid qilish yaxshiroq?", fig=one(115, 2)),
        num("Anora har bir taqinchoqqa 120 000 so‘m sarflaydi va uni 200 000 so‘mdan sotadi. 12 ta taqinchoq sotsa, necha so‘m foyda ko‘radi?", "960000",
            ["Bittasidan foyda: $200\\,000 - 120\\,000 = 80\\,000$ so‘m.", "12 tasidan: $80\\,000 \\cdot 12 = 960\\,000$ so‘m."],
            116, "Agar u 12 ta taqinchoq sotsa", fig=one(116, 1)),
        num("Har bir turda Farida opasidan 3 ta fishka yutib oladi yoki 4 ta yutqazadi. Opasidan 22 ta fishkani kamida nechta turda yutib olishi mumkin?", "12",
            ["$a$ ta yutuq va $b$ ta yutqiziq bo‘lsa: $3a - 4b = 22$.", "$b = 0$: $3a = 22$ — bo‘lmaydi; $b = 1$: $3a = 26$ — bo‘lmaydi; $b = 2$: $3a = 30$, $a = 10$.",
             "Eng kami: $10 + 2 = 12$ tur."],
            116, "kamida nechta turda yutib olishi mumkin?"),
        num("Hisoblang va kvadrat detsimetrda yozing: (31 m² 75 dm² + 24 m² 46 dm²) · 4.", "22484",
            ["Qavs: $3\\,175 + 2\\,446 = 5\\,621$ dm².", "$5\\,621 \\cdot 4 = 22\\,484$ dm²."],
            116, "b) (31 m2 75 dm2 + 24 m2 46 dm2) • 4"),
        num("7 kg yeryong‘oq, 5 kg mayiz va 3 kg yong‘oq olish kerak. Jadvalga qarang: arzonroq bozordan olinsa, qimmatrog‘iga nisbatan necha so‘m tejaladi?", "18300",
            ["Oloy: $7 \\cdot 42\\,500 + 5 \\cdot 77\\,500 + 3 \\cdot 132\\,000 = 1\\,081\\,000$ so‘m.",
             "Mirobod: $7 \\cdot 41\\,300 + 5 \\cdot 74\\,500 + 3 \\cdot 133\\,700 = 1\\,062\\,700$ so‘m.",
             "Mirobod arzon: $1\\,081\\,000 - 1\\,062\\,700 = 18\\,300$ so‘m tejaladi."],
            116, "Qaysi bozordan xarid qilishi foydaliroq?", fig=one(116, 2)),
    ])
# 37-mavzu ------------------------------------------------------------
lesson(
    "Narx, miqdor va qiymat",
    figures=B.figs(117, 118, 119),
    cards=[
        card("Narx, miqdor va qiymat",
             "Qiymat = Narx · Miqdor: $C = a \\cdot n$.\n"
             "Narx = Qiymat : Miqdor: $a = C : n$.\n"
             "Miqdor = Qiymat : Narx: $n = C : a$.\n\n"
             "Masalan, daftar 700 so‘m bo‘lsa, 8 ta daftar: $700 \\cdot 8 = 5\\,600$ so‘m.",
             117, "Bitta daftarning narxi 700 so‘m.", figs=[one(117, 3), one(117, 2)]),
        card("Jadval bilan ishlash",
             "Jadvalning har bir qatorida ikkita kattalik ma’lum bo‘lsa, uchinchisini formuladan topamiz. Masalan, olma 22 800 so‘m/kg, 7 kg: qiymati $22\\,800 \\cdot 7 = 159\\,600$ so‘m.",
             117, "Jadvalni to‘ldiring.", figs=[one(117, 4), one(117, 1)]),
    ],
    examples=[
        ex("Daftarlar",
           "Bitta daftar 700 so‘m. 8 ta daftar qancha bo‘ladi?",
           ["Qiymat = Narx · Miqdor.", "$700 \\cdot 8 = 5\\,600$ so‘m."],
           "5 600 so‘m", 117, "8 ta daftar qancha bo‘ladi?"),
        ex("Tenglama",
           "Yeching: $178\\,300 + (x + 340\\,125) = 551\\,925$.",
           ["Qavsdagi qo‘shiluvchi: $x + 340\\,125 = 551\\,925 - 178\\,300 = 373\\,625$.", "$x = 373\\,625 - 340\\,125 = 33\\,500$."],
           "$x = 33\\,500$", 119, "a) 178 300 + (x + 340 125) = 551 925"),
    ],
    qs=[
        num("Jadvalga qarang: qalam 3 000 so‘m/dona, qiymati 60 000 so‘m. Nechta qalam olingan?", "20",
            ["Miqdor = Qiymat : Narx.", "$60\\,000 : 3\\,000 = 20$ dona."],
            117, "Jadvalni to‘ldiring.", fig=one(117, 4)),
        ch("Tasma 5 m, qiymati 45 000 so‘m. Uning narxini qaysi formula bilan topamiz?",
           ["$a = C : n$, ya’ni $45\\,000 : 5 = 9\\,000$ so‘m/m", "$C = a \\cdot n$, ya’ni $45\\,000 \\cdot 5$", "$n = C : a$, ya’ni $45\\,000 : 9\\,000$", "$a = n : C$"],
           ["Narx = Qiymat : Miqdor.", "$45\\,000 : 5 = 9\\,000$ so‘m/m."],
           117, "Narx = Qiymat : Miqdor"),
        num("Murod 12 000 so‘mlik 8 dona muzqaymoq va 23 000 so‘mlik 3 dona tort olmoqchi. Hamyonida 200 000 so‘m bor. Unda necha so‘m qoladi?", "35000",
            ["Muzqaymoq: $12\\,000 \\cdot 8 = 96\\,000$; tort: $23\\,000 \\cdot 3 = 69\\,000$.", "Xarid: $96\\,000 + 69\\,000 = 165\\,000$.", "Qoladi: $200\\,000 - 165\\,000 = 35\\,000$ so‘m."],
            117, "Hamyonida 200 ming so‘m bor."),
        num("5 kg kartoshka 30 000 so‘m bo‘lsa, 7 kg kartoshka necha so‘m bo‘ladi?", "42000",
            ["1 kg narxi: $30\\,000 : 5 = 6\\,000$ so‘m.", "7 kg: $6\\,000 \\cdot 7 = 42\\,000$ so‘m."],
            118, "7 kilogramm kartoshka qancha bo‘ladi?"),
        num("Bir shisha yog‘ 13 000 so‘m va u bir quti sutdan 4 000 so‘m arzon. 3 shisha yog‘ va 4 quti sut necha so‘m bo‘ladi?", "107000",
            ["Sut: $13\\,000 + 4\\,000 = 17\\,000$ so‘m.", "$13\\,000 \\cdot 3 + 17\\,000 \\cdot 4 = 39\\,000 + 68\\,000 = 107\\,000$ so‘m."],
            118, "3 shisha yog‘ va 4 quti sutning"),
        num("Jadvalga qarang: bo‘g‘irsoq 1 600 so‘mdan 3 dona, somsa 2 300 so‘mdan 6 dona. Jami qiymat necha so‘m?", "18600",
            ["Bo‘g‘irsoq: $1\\,600 \\cdot 3 = 4\\,800$ so‘m.", "Somsa: $2\\,300 \\cdot 6 = 13\\,800$ so‘m.", "Jami: $4\\,800 + 13\\,800 = 18\\,600$ so‘m."],
            118, "Jadvalga qarab masala tuzing.", fig=one(118, 1)),
        num("Tenglamani yeching: $45\\,600 + (720\\,675 - y) = 551\\,925$.", "214350",
            ["$720\\,675 - y = 551\\,925 - 45\\,600 = 506\\,325$.", "$y = 720\\,675 - 506\\,325 = 214\\,350$."],
            119, "a) 45 600 + (720 675 - y) = 551 925"),
        num("Tenglamani yeching: $289\\,410 - (x + 13\\,135) = 76\\,499$.", "199776",
            ["Ayriluvchi: $x + 13\\,135 = 289\\,410 - 76\\,499 = 212\\,911$.", "$x = 212\\,911 - 13\\,135 = 199\\,776$."],
            119, "b) 289 410 - (x + 13 135) = 76 499"),
        num("Jadvalga qarang: chit 27 500 so‘m/m dan 9 m, atlas 48 300 so‘m/m dan 7 m. Hammasi necha so‘m?", "585600",
            ["Chit: $27\\,500 \\cdot 9 = 247\\,500$ so‘m.", "Atlas: $48\\,300 \\cdot 7 = 338\\,100$ so‘m.", "Jami: $247\\,500 + 338\\,100 = 585\\,600$ so‘m."],
            119, "Jadval asosida masalani yeching.", fig=one(119, 2)),
        num("Tenglamani yeching: $423\\,700 - (x - 60\\,498) = 121\\,156$.", "363042",
            ["Ayriluvchi: $x - 60\\,498 = 423\\,700 - 121\\,156 = 302\\,544$.", "Kamayuvchi: $x = 302\\,544 + 60\\,498 = 363\\,042$."],
            119, "b) 423 700 - (x - 60 498) = 121 156"),
    ])
finish()
