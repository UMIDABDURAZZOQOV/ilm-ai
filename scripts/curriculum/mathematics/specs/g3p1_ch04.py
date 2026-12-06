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
finish()
