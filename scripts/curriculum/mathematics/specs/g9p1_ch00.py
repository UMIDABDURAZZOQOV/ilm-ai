"""Algebra 9, 8-sinfda o‘rganilgan mavzularni takrorlash (PDF 3–4)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *  # noqa: E402,F403

start("math-uz-g9-p1", 0, "8-sinfda o‘rganilgan mavzularni takrorlash", "grade9/g9p1-ch00-takrorlash.json", first=1)

Q_GRAPH = "Grafikning Ox va Oy o‘qlar bilan kesishish nuqtalari koordi- natalarini ayting"
Q_KB = "nuqtalardan o‘tadi. k va b ni toping"
Q_SYS = "Tenglamalar sistemasini yeching"

lesson(
    "Chiziqli funksiya, sistemalar va tengsizliklar",
    figures=[graph("f1", (-5, 5), (-6, 6), [("2*x+3", r"$y=2x+3$"), ("-3*x+4", r"$y=-3x+4$"),
                                             ("4*x-1", r"$y=4x-1$"), ("-2*x-5", r"$y=-2x-5$")])],
    cards=[
        card("Chiziqli funksiya grafigi",
             r"$y=kx+b$ funksiyaning grafigi to‘g‘ri chiziq. U $Oy$ o‘qini $(0;b)$ nuqtada kesadi. $Ox$ o‘qi bilan kesishish nuqtasini topish uchun $y=0$ deb olamiz.",
             3, Q_GRAPH, fig="f1"),
        card("Ikki nuqtadan o‘tuvchi to‘g‘ri chiziq",
             r"Nuqtalarning koordinatalarini $y=kx+b$ ga qo‘yamiz. Hosil bo‘lgan tengliklardan $k$ va $b$ ni topamiz.",
             3, Q_KB),
        card("Sistemalar va tengsizliklar",
             "Tenglamalar sistemasini qo‘shish yoki o‘rniga qo‘yish usuli bilan yechamiz. Tengsizliklar sistemasining yechimi ikkala tengsizlikni ham qanoatlantiradi.",
             3, "Tengsizliklar sistemasini yeching"),
    ],
    examples=[
        ex("Ikki nuqtadan $k$ va $b$ ni topish",
           r"$y=kx+b$ funksiya grafigi $A(0;-7)$ va $B(2;3)$ nuqtalardan o‘tadi. $k$ va $b$ ni toping.",
           [r"$A(0;-7)$ nuqtadan: $-7=k\cdot0+b$, demak $b=-7$.",
            r"$B(2;3)$ nuqtadan: $3=2k-7$, demak $k=5$."],
           r"$k=5$, $b=-7$", 3, Q_KB),
        ex("Qo‘shish usuli",
           r"$\begin{cases}7x+4y=29\\5x+2y=19\end{cases}$ sistemani yeching.",
           [r"Ikkinchi tenglamani 2 ga ko‘paytiramiz: $10x+4y=38$.",
            r"Undan birinchisini ayiramiz: $3x=9$, $x=3$.",
            r"$5\cdot3+2y=19$, demak $y=2$."],
           r"$(3;2)$", 3, Q_SYS),
    ],
    qs=[
        num(r"$y=2x+3$ funksiya grafigi $Ox$ o‘qini qaysi nuqtada kesadi? Shu nuqtaning abssissasini yozing.",
            "-3/2", [r"$Ox$ o‘qida $y=0$: $2x+3=0$.", r"$x=-\frac32$."], 3, Q_GRAPH, accept=["-1,5"]),
        ch(r"$y=-2x-5$ funksiya grafigi qaysi choraklarda yotadi?",
           ["II, III va IV choraklarda", "I, II va III choraklarda", "I, III va IV choraklarda", "Faqat III chorakda"],
           [r"Grafik $Oy$ ni $(0;-5)$ da, $Ox$ ni $(-2{,}5;0)$ da kesadi.",
            "Chiziq pasayuvchi, shuning uchun II, III va IV choraklardan o‘tadi."],
           3, "funksiya grafigini chizing. Grafik qaysi choraklarda yotadi?"),
        expr(r"To‘g‘ri chiziq $A(0;5)$ va $B(1;2)$ nuqtalardan o‘tadi. Uning tenglamasi $y=kx+b$ ko‘rinishida. $y$ ning ifodasini yozing.",
             "-3*x+5", ["x"],
             [r"$A(0;5)$ dan $b=5$.", r"$B(1;2)$ dan $2=k+5$, $k=-3$.", r"$y=-3x+5$."],
             3, "Shu to‘g‘ri chiziq tenglamasini yozing"),
        num(r"$\begin{cases}5x-4y=13\\2x-y=4\end{cases}$ sistemaning yechimida $y$ ni toping.",
            "-2", [r"Ikkinchi tenglamadan $y=2x-4$.", r"$5x-4(2x-4)=13$, $-3x=-3$, $x=1$.",
                   r"$y=2\cdot1-4=-2$."], 3, Q_SYS),
        num("3 ta ot va 4 ta sigirga bir kunda 27 kg yem beriladi. Bir kunda 9 ta otga berilgan yem 5 ta sigirga berilgan yemdan 30 kg ko‘p. Bitta otga bir kunda necha kilogramm yem beriladi?",
            "5", [r"Bitta otga $x$ kg, bitta sigirga $y$ kg: $3x+4y=27$, $9x-5y=30$.",
                  r"Birinchisini 3 ga ko‘paytirib, ikkinchisini ayiramiz: $17y=51$, $y=3$.",
                  r"$3x=27-12=15$, $x=5$."], 3, "3ta ot va 4 ta sigirga bir kunda 27 kg yem beriladi"),
        num(r"Kitob va daftar birgalikda 5800 so‘m turadi. Kitob narxining $10\%$ i daftar narxining $35\%$ idan 220 so‘m qimmat. Daftar necha so‘m turadi?",
            "800", [r"Kitob $x$ so‘m, daftar $5800-x$ so‘m: $0{,}1x-0{,}35(5800-x)=220$.",
                    r"$0{,}45x=2250$, $x=5000$.", r"Daftar $5800-5000=800$ so‘m."],
            3, "Kitob va daftar birgalikda 5800 so‘m turadi"),
        ch(r"$|5-2x|\le3$ tengsizlikning yechimini tanlang.",
           [r"$[1;4]$", r"$(1;4)$", r"$[-4;-1]$", r"$(-\infty;1]\cup[4;+\infty)$"],
           [r"$-3\le5-2x\le3$.", r"$-8\le-2x\le-2$, ya’ni $1\le x\le4$."], 3, "Tengsizlikni yeching"),
        num(r"$\begin{cases}4(2-x)>7-5x,\\15-4x<3\end{cases}$ sistemaning eng kichik butun yechimini toping.",
            "4", [r"Birinchisi: $8-4x>7-5x$, $x>-1$.", r"Ikkinchisi: $-4x<-12$, $x>3$.",
                  r"Umumiy yechim $x>3$. Eng kichik butun son $4$."], 3, "Tengsizliklar sistemasini yeching"),
    ])

Q_CALC = "Hisoblang: 1) /121-0,04-289"
Q_EQ = "Tenglamani yeching (12-14)"

lesson(
    "Ildizlar, kvadrat tenglamalar va masalalar",
    cards=[
        card("Kvadrat ildizlar",
             r"$a\ge0$ va $b\ge0$ bo‘lsa, $\sqrt{ab}=\sqrt a\cdot\sqrt b$. Ko‘paytuvchini ildiz belgisidan chiqarib, o‘xshash ildizlarni qo‘shamiz: $\sqrt{28}=2\sqrt7$.",
             4, "Soddalashtiring"),
        card("Kvadrat tenglama va Viyet teoremasi",
             r"$ax^2+bx+c=0$ ning ildizlari $x_{1,2}=\frac{-b\pm\sqrt D}{2a}$, bunda $D=b^2-4ac$. $x^2+px+q=0$ uchun $x_1+x_2=-p$, $x_1x_2=q$.",
             4, "tenglamaning ildizlari x, va x, bo‘lsa"),
        card("Yaxlitlash va standart shakl",
             r"Yuzdan birgacha yaxlitlaganda verguldan keyin ikki raqam qoladi. Sonning standart shakli $a\cdot10^n$, bunda $1\le a<10$.",
             4, "Sonni standart shaklda yozing"),
    ],
    examples=[
        ex("Ildizni hisoblash", r"$\sqrt{121\cdot0{,}04\cdot289}$ ni hisoblang.",
           [r"$\sqrt{121}=11$, $\sqrt{0{,}04}=0{,}2$, $\sqrt{289}=17$.", r"$11\cdot0{,}2\cdot17=37{,}4$."],
           r"$37{,}4$", 4, Q_CALC),
        ex("Harakatga doir masala",
           "240 km masofani bir avtomobil ikkinchisiga qaraganda 1 soat tezroq bosib o‘tdi. Birinchi avtomobilning tezligi ikkinchisinikidan 20 km/h ortiq. Tezliklarni toping.",
           [r"Ikkinchi avtomobil tezligi $x$ km/h, birinchisiniki $x+20$ km/h.",
            r"$\frac{240}{x}-\frac{240}{x+20}=1$, bundan $x^2+20x-4800=0$.",
            r"$x=60$; manfiy ildiz mos kelmaydi. Birinchisining tezligi $80$ km/h."],
           r"$80$ km/h va $60$ km/h", 4, "240 km masofani bir avtomobil ikkinchisiga qaraganda 1 soat tezroq"),
    ],
    qs=[
        num(r"$\frac{3x+4}{2}-\frac{1-x}{3}<\frac{7x-3}{2}-\frac{3-x}{3}$ tengsizlikning eng kichik butun yechimini toping.",
            "3", [r"Ikkala tomonni 6 ga ko‘paytiramiz: $9x+12-2+2x<21x-9-6+2x$.",
                  r"$11x+10<23x-15$, $12x>25$, $x>\frac{25}{12}$.", r"Eng kichik butun yechim $3$."],
            4, "tengsizlikning eng kichik butun yechi"),
        num(r"$\sqrt{5\frac17\cdot3\frac47}$ ni hisoblang.",
            "30/7", [r"$5\frac17=\frac{36}{7}$, $3\frac47=\frac{25}{7}$.",
                     r"$\sqrt{\frac{36\cdot25}{49}}=\frac{6\cdot5}{7}=\frac{30}{7}$."], 4, Q_CALC),
        num(r"$(\sqrt{32}+\sqrt8)^2$ ni hisoblang.",
            "72", [r"$\sqrt{32}=4\sqrt2$, $\sqrt8=2\sqrt2$.", r"$(6\sqrt2)^2=36\cdot2=72$."], 4, Q_CALC),
        num(r"$(8\sqrt{63}+3\sqrt{28}-5\sqrt{112}):2\sqrt7$ ni soddalashtiring.",
            "5", [r"$8\sqrt{63}=24\sqrt7$, $3\sqrt{28}=6\sqrt7$, $5\sqrt{112}=20\sqrt7$.",
                  r"$(24+6-20)\sqrt7=10\sqrt7$, $10\sqrt7:2\sqrt7=5$."], 4, "Soddalashtiring"),
        ch(r"$\frac{2}{\sqrt{11}+3}+\frac{7}{\sqrt{11}-2}$ ifoda nimaga teng?",
           [r"$2\sqrt{11}-1$", r"$2\sqrt{11}+1$", r"$\sqrt{11}-1$", r"$-5$"],
           [r"$\frac{2}{\sqrt{11}+3}=\frac{2(\sqrt{11}-3)}{11-9}=\sqrt{11}-3$.",
            r"$\frac{7}{\sqrt{11}-2}=\frac{7(\sqrt{11}+2)}{11-4}=\sqrt{11}+2$.",
            r"Yig‘indi $2\sqrt{11}-1$."], 4, "Soddalashtiring"),
        num(r"$6x^2+7x-3=0$ tenglamaning musbat ildizini toping.",
            "1/3", [r"$D=49+72=121$.", r"$x=\frac{-7\pm11}{12}$: $x_1=\frac13$, $x_2=-\frac32$.",
                    r"Musbat ildiz $\frac13$."], 4, Q_EQ),
        num(r"$x^2-8x+3=0$ tenglamaning ildizlari $x_1$ va $x_2$. $x_1^3+x_2^3$ ni toping.",
            "440", [r"Viyet teoremasi: $x_1+x_2=8$, $x_1x_2=3$.",
                    r"$x_1^3+x_2^3=(x_1+x_2)^3-3x_1x_2(x_1+x_2)=512-72=440$."],
            4, "tenglamaning ildizlari x, va x, bo‘lsa"),
        num(r"Yig‘indisi $1{,}4$ ga, kvadratlarining yig‘indisi $1$ ga teng bo‘lgan ikki sondan kattasini toping.",
            "4/5", [r"$(a+b)^2=1{,}96$, demak $2ab=1{,}96-1=0{,}96$, $ab=0{,}48$.",
                    r"$t^2-1{,}4t+0{,}48=0$: $t=0{,}8$ yoki $t=0{,}6$.", r"Kattasi $0{,}8$."],
            4, "Yig‘indisi 1,4 ga,kvadratlarining yig‘indisi 1 ga teng bo‘lgan ikkita sonni toping",
            accept=["0,8"]),
        ch(r"$0{,}000\,000\,85$ sonining standart shakli qaysi?",
           [r"$8{,}5\cdot10^{-7}$", r"$8{,}5\cdot10^{-6}$", r"$85\cdot10^{-8}$", r"$8{,}5\cdot10^{7}$"],
           [r"Vergulni 7 xona o‘ngga surib, $8{,}5$ ni olamiz.", r"$0{,}000\,000\,85=8{,}5\cdot10^{-7}$."],
           4, "Sonni standart shaklda yozing"),
        num(r"$5{,}6409$ sonini yuzdan birgacha yaxlitlang.",
            "5.64", [r"Mingdan birlar raqami $0<5$, shuning uchun yuzdan birlar o‘zgarmaydi.", r"$5{,}6409\approx5{,}64$."],
            4, "Sonni yuzdan birgacha yaxlitlang"),
    ])

sys.exit(finish())
