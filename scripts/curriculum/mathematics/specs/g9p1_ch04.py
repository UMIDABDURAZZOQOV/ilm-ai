"""Algebra 9, IV bob. Sonli ketma-ketliklar. Progressiyalar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *  # noqa: E402,F403

start("math-uz-g9-p1", 4, "Sonli ketma-ketliklar. Progressiyalar", "grade9/g9p1-ch04-progressiyalar.json", first=34)


def P(page, box, name):
    return pic(f"algebra-9/{name}.webp", page, box, raw=True)


# 28-§ ------------------------------------------------------------------
lesson(
    "Sonli ketma-ketliklar",
    cards=[
        card("Ketma-ketlik",
             r"Har bir natural $n$ ga bitta $a_n$ son mos qo‘yilsa, $a_1, a_2, \dots, a_n, \dots$ sonli ketma-ketlik hosil bo‘ladi. $a_1$ — birinchi had, $a_n$ — $n$-had, $n$ — hadning nomeri.",
             150, "ketma-ketlikning birinchi hadi"),
        card("$n$-had formulasi",
             r"Ketma-ketlik ko‘pincha $n$-hadining formulasi bilan beriladi. Masalan, $a_n=n^2$: $1, 4, 9, 16, \dots$; $a_n=\frac1n$: $1, \frac12, \frac13, \dots$",
             151, "Sonli ketma-ketliklar ko‘pincha umumiy"),
        card("Rekurrent usul",
             r"Ba’zan har bir had oldingi hadlar orqali beriladi. Masalan, $b_{n+2}=b_{n+1}+b_n$, $b_1=1$, $b_2=3$. Bu usul rekurrent (lotincha «qaytish») usul deyiladi.",
             151, "rekurrent (lotincha recuro"),
    ],
    examples=[
        ex("Yuzinchi had",
           r"$a_n=n(n-2)$ ketma-ketlikning yuzinchi hadini hisoblang.",
           [r"$n=100$ ni qo‘yamiz.", r"$a_{100}=100\cdot98=9800$."], r"$9800$", 151, "Uning yuzinchi hadini hisoblang"),
        ex("Had nomeri",
           r"$c_n=2n+3$. $43$ ga teng hadning nomerini toping; $50$ ketma-ketlik hadi bo‘ladimi?",
           [r"$2n+3=43$, $n=20$.", r"$2n+3=50$ dan $n=23{,}5$ — natural son emas."],
           r"$n=20$; $50$ had emas", 151, "50 soni ketma-ketlikning hadi emas"),
        ex("Rekurrent formula",
           r"$b_{n+2}=b_{n+1}+b_n$, $b_1=1$, $b_2=3$. $b_5$ ni toping.",
           [r"$b_3=3+1=4$, $b_4=4+3=7$.", r"$b_5=7+4=11$."], r"$11$", 151, "Bu ketma-ketlikning beshinchi hadini hisoblang"),
    ],
    qs=[
        num(r"$a_n=2n+3$ ketma-ketlikning uchinchi hadini toping.", "9",
            [r"$n=3$ ni qo‘yamiz.", r"$a_3=2\cdot3+3=9$."], 152, "rinchi uchta hadini hisoblang"),
        num(r"$x_n=n^2$ ketma-ketlikda $144$ qaysi nomerdagi had?", "12",
            [r"$n^2=144$.", r"$n=12$ (nomer natural son)."], 152, "48, 49, 169 sonlari shu"),
        ch(r"$48$ soni $x_n=n^2$ ketma-ketlikning hadi bo‘ladimi?",
           ["Yo‘q", r"Ha, $n=24$", r"Ha, $n=7$", r"Ha, $n=6$"],
           [r"$n^2=48$ bo‘lishi kerak.", r"$6^2=36$, $7^2=49$ — butun $n$ yo‘q."], 152, "48, 49, 169 sonlari shu"),
        num(r"$a_n=n^2-2n-6$ ketma-ketlikda $-3$ qaysi nomerdagi had?", "3",
            [r"$n^2-2n-6=-3$, ya’ni $n^2-2n-3=0$.", r"$n=3$ yoki $n=-1$; nomer natural, $n=3$."],
            152, "sonlari ketma-ketlikning hadlari bo‘ladimi"),
        num(r"$a_{n+1}=3a_n+1$, $a_1=2$. $a_4$ ni toping.", "67",
            [r"$a_2=7$, $a_3=22$.", r"$a_4=3\cdot22+1=67$."], 152, "dastlabki to‘rtta hadini toping"),
        num(r"$a_n=(n-1)(n+4)$ ketma-ketlikda $a_n=150$ bo‘lsa, $n$ ni toping.", "11",
            [r"$(n-1)(n+4)=150$, ya’ni $n^2+3n-154=0$.", r"$n=11$ ($10\cdot15=150$)."], 152, "bo‘lsa,n ni toping"),
        num(r"$a_{n+1}=\sqrt{a_n}$, $a_1=256$. $a_4$ ni toping.", "2",
            [r"$a_2=16$, $a_3=4$.", r"$a_4=2$."], 152, "rekurrent formula va a, = 256 shart"),
    ])

# 29-§ ------------------------------------------------------------------
P80 = P(156, "150,318,268,405", "p156-burchakdagi-parallel-kesmalar")
lesson(
    "Arifmetik progressiya",
    figures=[P80],
    cards=[
        card("Ta’rif",
             r"Agar barcha $n$ uchun $a_{n+1}=a_n+d$ bo‘lsa, ketma-ketlik arifmetik progressiya, $d$ esa uning ayirmasi deyiladi. Masalan, $5, 10, 15, 20, \dots$ ($d=5$).",
             154, "progressiyaning ayirmasi deyiladi"),
        card("Nomi qayerdan",
             r"$a_n=\frac{a_{n-1}+a_{n+1}}2$ ($n>1$): ikkinchi haddan boshlab har bir had qo‘shni ikki hadning o‘rta arifmetigiga teng.",
             154, "o‘rta arifmetigiga teng"),
        card("$n$-had formulasi",
             r"$a_n=a_1+(n-1)d$, chunki $a_n$ ni olish uchun $a_1$ ga $d$ ni $n-1$ marta qo‘shamiz.",
             155, "arifmetik progressiyaning n-hadi formulasi deyiladi"),
        card("Geometrik misol",
             r"Burchak tomonida teng kesmalar ajratib, parallel chiziqlar o‘tkazsak, ular orasidagi $a_1, a_2, a_3, \dots$ kesmalar arifmetik progressiya tashkil qiladi: $a_n$ — trapetsiyaning o‘rta chizig‘i.",
             156, "Burchakning bir tomonida uning uchidan", fig=P80["id"]),
    ],
    examples=[
        ex("Yuzinchi had",
           r"$a_1=-6$, $d=4$. $a_{100}$ ni toping.",
           [r"$a_{100}=a_1+99d$.", r"$-6+99\cdot4=390$."], r"$390$", 155, "yuzinchi hadini toping"),
        ex("Hadning nomeri",
           r"$99$ soni $3, 5, 7, 9, \dots$ progressiyaning hadi. Nomerini toping.",
           [r"$a_1=3$, $d=2$: $99=3+(n-1)\cdot2$.", r"$96=2(n-1)$, $n=49$."], r"$n=49$", 155, "Shu hadning nomerini toping"),
        ex("Ikki haddan formula",
           r"$a_8=130$, $a_{12}=166$. $n$-had formulasini toping.",
           [r"$a_1+7d=130$, $a_1+11d=166$.", r"Ayirsak $4d=36$, $d=9$; $a_1=130-63=67$.", r"$a_n=67+9(n-1)=9n+58$."],
           r"$a_n=9n+58$", 155, "Ikkinchi tenglamadan birinchi tenglamani ayirib"),
    ],
    qs=[
        ch(r"$25, 21, 17, \dots$ arifmetik progressiyaning birinchi hadi va ayirmasi:",
           [r"$a_1=25$, $d=-4$", r"$a_1=25$, $d=4$", r"$a_1=17$, $d=4$", r"$a_1=21$, $d=-4$"],
           [r"Birinchi had $25$.", r"$d=21-25=-4$."], 156, "Arifmetik progressiyaning birinchi hadini va ayirma"),
        num(r"$a_1=2$, $d=3$ bo‘lsa, $a_{15}$ ni toping.", "44",
            [r"$a_{15}=a_1+14d$.", r"$2+42=44$."], 156, "Arifmetik progressiyada", variant=True),
        num(r"$-22$ soni $44, 38, 32, \dots$ progressiyaning hadi. Nomerini toping.", "12",
            [r"$d=-6$: $44-6(n-1)=-22$.", r"$6(n-1)=66$, $n=12$."], 157, "arifmetik progressiyaning hadi. Shu son"),
        ch(r"$12$ soni $-18, -15, -12, \dots$ progressiyaning hadi bo‘ladimi?",
           [r"Ha, $11$-hadi", r"Ha, $10$-hadi", "Yo‘q", r"Ha, $12$-hadi"],
           [r"$d=3$: $-18+3(n-1)=12$.", r"$n-1=10$, $n=11$ — natural son, demak had."],
           157, "arifmetik progressiyaning hadi bo‘ladimi"),
        num(r"$-59$ soni $1, -5, \dots$ progressiyaning hadi. Nomerini toping.", "11",
            [r"$d=-6$: $1-6(n-1)=-59$.", r"$n-1=10$, $n=11$."], 157, "1,-5 ... arifmetik progressiyaning hadi"),
        expr(r"$1, 6, 11, 16, \dots$ progressiyaning $n$-had formulasini yozing ($a_n$ ning ifodasi).", "5n-4", ["n"],
             [r"$a_1=1$, $d=5$.", r"$a_n=1+5(n-1)=5n-4$."], 157, "Arifmetik progressiyaning n-hadi formulasini yozing"),
        num(r"$15, 13, 11, \dots$ progressiyaning nechanchi hadidan boshlab hadlar manfiy bo‘ladi?", "9",
            [r"$a_n=15-2(n-1)=17-2n<0$.", r"$n>8{,}5$, eng kichik nomer $9$."], 157, "ning hadlari manfiy bo‘ladi"),
        num(r"$a_1=-10$, $d=0{,}5$. $a_n<2$ bajariladigan eng katta $n$ ni toping.", "24",
            [r"$a_n=-10+0{,}5(n-1)<2$.", r"$0{,}5(n-1)<12$, $n<25$; eng katta $n=24$."], 157, "tengsizlik bajariladi"),
    ])

# 30-§ ------------------------------------------------------------------
P81 = P(161, "160,405,402,530", "p161-tosinlar-taxlami")
lesson(
    "Arifmetik progressiya dastlabki $n$ ta hadining yig‘indisi",
    figures=[P81],
    cards=[
        card("1 dan 100 gacha",
             r"$S=1+2+\dots+100$ ni teskari tartibda ham yozib, qo‘shamiz: $2S=101\cdot100$, $S=5050$.",
             158, "1 dan 100 gacha bo‘lgan barcha natural sonlar"),
        card("Yig‘indi formulasi",
             r"$S_n=\frac{(a_1+a_n)n}2$. Bundan $a_n=a_1+(n-1)d$ ni qo‘ysak: $S_n=\frac{2a_1+(n-1)d}2\,n$.",
             [158, 159], ["Bu tengliklarni hadlab go‘shamiz", "Dastlabki n ta had yig‘indisi formulasini quyidagicha"]),
        card("Natural sonlar yig‘indisi",
             r"$1+2+3+\dots+n=\frac{n(n+1)}2$.",
             159, "ketma-ketligi ayirmasi d = 1 bo“lgan arifmetik progressiyadir"),
    ],
    examples=[
        ex("Yig‘indini topish",
           r"$38+35+32+\dots+(-7)$ yig‘indini toping (qo‘shiluvchilar arifmetik progressiya).",
           [r"$a_1=38$, $d=-3$, $a_n=-7$: $-7=38-3(n-1)$, $n=16$.", r"$S_{16}=\frac{(38-7)\cdot16}2=248$."],
           r"$248$", 159, "3-masala. Agar 38 + 35 + 32"),
        ex("Nechta son qo‘shish kerak",
           r"Yig‘indi $153$ bo‘lishi uchun $1$ dan boshlab nechta ketma-ket natural son qo‘shish kerak?",
           [r"$\frac{n(n+1)}2=153$, ya’ni $n^2+n-306=0$.", r"$n=17$ (manfiy ildiz yaroqsiz)."],
           r"$17$ ta", [159, 160], ["Yig‘indi 153 ga teng bo‘lishi uchun", "Qo‘shiluvehilar soni manfiy bo‘lishi mumkin emas"]),
    ],
    qs=[
        num(r"$a_1=1$, $a_{50}=20$ bo‘lsa, $S_{50}$ ni toping.", "525",
            [r"$S_{50}=\frac{(a_1+a_{50})\cdot50}2$.", r"$\frac{21\cdot50}2=525$."], 160, "dastlabki nn ta hadining yig‘indisini toping"),
        num(r"$2$ dan $98$ gacha bo‘lgan barcha natural sonlar yig‘indisini toping.", "4850",
            [r"$97$ ta son, $a_1=2$, $a_{97}=98$.", r"$S=\frac{(2+98)\cdot97}2=4850$."], 160, "2 dan 98 gacha bo‘lgan barcha natural sonlar"),
        num(r"$1$ dan $133$ gacha bo‘lgan barcha toq sonlar yig‘indisini toping.", "4489",
            [r"$1, 3, \dots, 133$: $133=1+2(n-1)$, $n=67$.", r"$S=\frac{(1+133)\cdot67}2=4489$."], 160, "1 dan 133 gacha bo‘lgan barcha toq sonlarning"),
        num(r"$a_1=-5$, $d=0{,}5$ bo‘lsa, dastlabki $12$ ta had yig‘indisini toping.", "-27",
            [r"$S_{12}=\frac{2a_1+11d}2\cdot12$.", r"$\frac{-10+5{,}5}2\cdot12=-27$."], 160, "dastlabki o‘n ikkita hadi yig‘indisini toping"),
        num(r"$9; 13; 17; \dots$ progressiyaning dastlabki $11$ ta hadi yig‘indisini toping.", "319",
            [r"$a_1=9$, $d=4$: $S_{11}=\frac{18+10\cdot4}2\cdot11$.", r"$29\cdot11=319$."],
            160, "arifmetik progressiyaning dastlabki n ta hadi yig‘indisini toping"),
        num(r"Barcha ikki xonali sonlar yig‘indisini toping.", "4905",
            [r"$10, 11, \dots, 99$ — $90$ ta son.", r"$S=\frac{(10+99)\cdot90}2=4905$."], 160, "Barcha ikki xonali, barcha uch xonali sonlar"),
        num(r"Yig‘indi $75$ bo‘lishi uchun $3$ dan boshlab nechta ketma-ket natural son qo‘shish kerak?", "10",
            [r"$3+4+\dots+(n+2)=\frac{(n+5)n}2=75$.", r"$n^2+5n-150=0$, $n=10$."], 161, "Yig‘indi 75 ga teng bo‘lishi uchun 3 dan"),
    ])

# 31-§ ------------------------------------------------------------------
P82 = P(162, "150,300,258,408", "p162-ichma-ich-uchburchaklar")
P83 = P(165, "328,296,445,435", "p165-kvadrat-va-aylanalar")
lesson(
    "Geometrik progressiya",
    figures=[P82, P83],
    cards=[
        card("Misol",
             r"Tomoni $4$ cm bo‘lgan teng tomonli uchburchak tomonlari o‘rtalarini tutashtirib, yangi uchburchaklar yasaymiz. Tomonlar: $4, 2, 1, \frac12, \frac14, \dots$ — har bir had oldingisining $\frac12$ qismi.",
             162, "Tomoni 4 em bo‘lgan teng tomonli", fig=P82["id"]),
        card("Ta’rif",
             r"Agar $b_1\ne0$, $q\ne0$ va barcha $n$ uchun $b_{n+1}=b_nq$ bo‘lsa, ketma-ketlik geometrik progressiya, $q$ uning maxraji deyiladi.",
             162, "progressiyaning maxraji deyiladi"),
        card("Nomi qayerdan",
             r"Hadlar musbat bo‘lsa, $b_n=\sqrt{b_{n-1}b_{n+1}}$: har bir had qo‘shni ikki hadning o‘rta geometrigiga teng.",
             163, "o‘rta geometrigiga teng"),
        card("$n$-had formulasi",
             r"$b_n=b_1q^{n-1}$.",
             164, "geometrik progressiya n-hadi formulasi deyiladi"),
    ],
    examples=[
        ex("Yettinchi had",
           r"$b_1=81$, $q=\frac13$. $b_7$ ni toping.",
           [r"$b_7=b_1q^6$.", r"$81\cdot\frac1{729}=\frac19$."], r"$\frac19$", 164, "yettinchi hadini toping"),
        ex("Hadning nomeri",
           r"$486$ soni $2, 6, 18, \dots$ progressiyaning hadi. Nomerini toping.",
           [r"$b_1=2$, $q=3$: $486=2\cdot3^{n-1}$.", r"$3^{n-1}=243=3^5$, $n=6$."], r"$n=6$", 164, "486 soni 2,6,18"),
        ex("Aylanalar radiuslari",
           r"Aylanaga kvadrat, kvadratga aylana, unga yana kvadrat va hokazo ichki chizilgan. Radiuslar geometrik progressiya tashkil qilishini ko‘rsating.",
           [r"Kvadratning yarim diagonali $r_n$, ichki aylana radiusi $r_{n+1}$ — kvadrat tomonining yarmi.",
            r"Pifagor: $r_{n+1}^2+r_{n+1}^2=r_n^2$, ya’ni $r_{n+1}=\frac{r_n}{\sqrt2}$."],
           r"maxraj $q=\frac1{\sqrt2}$", 165, "Aylanaga kvadrat ichki chizilgan", fig=P83["id"]),
    ],
    qs=[
        ch(r"$-10, 20, -40, \dots$ geometrik progressiyaning birinchi hadi va maxraji:",
           [r"$b_1=-10$, $q=-2$", r"$b_1=-10$, $q=2$", r"$b_1=20$, $q=-2$", r"$b_1=-10$, $q=-\frac12$"],
           [r"Birinchi had $-10$.", r"$q=\frac{20}{-10}=-2$."], 165, "geometrik progressiyaning birinchi hadi va maxraji"),
        num(r"$b_1=3$, $q=10$ bo‘lsa, $b_4$ ni toping.", "3000",
            [r"$b_4=b_1q^3$.", r"$3\cdot1000=3000$."], 166, "Geometrik progressiyada", variant=True),
        ch(r"$4, 12, 36, \dots$ progressiyaning $n$-had formulasi:",
           [r"$b_n=4\cdot3^{n-1}$", r"$b_n=4\cdot3^n$", r"$b_n=3\cdot4^{n-1}$", r"$b_n=4+8(n-1)$"],
           [r"$b_1=4$, $q=3$.", r"$b_n=4\cdot3^{n-1}$."], 166, "Geometrik progressiya n-hadining formulasini yozing"),
        num(r"$6, 12, 24, \dots, 192, \dots$ progressiyada $192$ nechanchi had?", "6",
            [r"$6\cdot2^{n-1}=192$, $2^{n-1}=32$.", r"$n-1=5$, $n=6$."], 166, "tagiga chizilgan hadning nomerini"),
        num(r"$2, 6, 18, \dots$ progressiyaning sakkizinchi hadini hisoblang.", "4374",
            [r"$b_8=2\cdot3^7$.", r"$2\cdot2187=4374$."], 166, "sakkizinchi hadini hisoblang"),
        num(r"$2, 6, 18, \dots$ progressiyada $162$ nechanchi had?", "5",
            [r"$2\cdot3^{n-1}=162$, $3^{n-1}=81$.", r"$n-1=4$, $n=5$."], 166, "ga teng hadining nomerini toping"),
        num(r"$b_1=2$, $b_5=162$, maxraj musbat. $q$ ni toping.", "3",
            [r"$b_5=b_1q^4$: $q^4=81$.", r"$q>0$ uchun $q=3$."], 166, "uning maxrajini toping", variant=True),
        num(r"Tomoni $4$ cm bo‘lgan kvadrat tomonlari o‘rtalari ikkinchi kvadrat uchlari va hokazo. Yettinchi kvadratning yuzini toping ($\text{cm}^2$).", "1/4",
            [r"Har bir kvadrat yuzi oldingisining yarmi: $16, 8, 4, \dots$, $q=\frac12$.", r"$S_7=16\cdot\left(\frac12\right)^6=\frac14$."],
            167, "Yettinchi kvadratning yuzini toping", accept=["0,25"]),
    ])

# 32-§ ------------------------------------------------------------------
lesson(
    "Geometrik progressiya dastlabki $n$ ta hadining yig‘indisi",
    cards=[
        card("Usul",
             r"$S=1+3+3^2+\dots+3^5$ ni $3$ ga ko‘paytirib, $3S-S=3^6-1$ ni olamiz: $S=364$.",
             167, "Qavslarning ichida turgan ifodalar bir xil"),
        card("Formula",
             r"$q\ne1$ bo‘lsa, $S_n=\frac{b_1(1-q^n)}{1-q}$; $q=1$ bo‘lsa, $S_n=nb_1$. Oxirgi had ma’lum bo‘lsa: $S_n=\frac{b_nq-b_1}{q-1}$.",
             [168, 169], ["Agar q = 1 bo‘lsa", "Masalaning shartidan foydalanib,topamiz"]),
    ],
    examples=[
        ex("Beshta had",
           r"$6, 2, \frac23, \dots$ progressiyaning dastlabki beshta hadi yig‘indisini toping.",
           [r"$b_1=6$, $q=\frac13$: $S_5=\frac{6\left(1-\frac1{243}\right)}{1-\frac13}$.", r"$=9\cdot\frac{242}{243}=\frac{242}{27}=8\frac{26}{27}$."],
           r"$8\frac{26}{27}$", 168, "dastlabki beshta hadining yig‘indisini toping"),
        ex("Oxirgi had ma’lum",
           r"$5+15+45+\dots+1215$ ni toping.",
           [r"$b_1=5$, $q=3$, $b_n=1215$.", r"$S_n=\frac{1215\cdot3-5}{3-1}=\frac{3640}2=1820$."],
           r"$1820$", 169, "Masalaning shartidan foydalanib,topamiz"),
    ],
    qs=[
        num(r"$5, 10, 20, \dots$ progressiyaning dastlabki yettita hadi yig‘indisini toping.", "635",
            [r"$S_7=\frac{5(2^7-1)}{2-1}$.", r"$5\cdot127=635$."], 169, "Geometrik progressiya dastlabki yettita hadining yig‘indisini toping"),
        num(r"$2, 6, 18, \dots$ progressiyaning dastlabki yettita hadi yig‘indisini toping.", "2186",
            [r"$S_7=\frac{2(3^7-1)}{3-1}$.", r"$3^7-1=2186$."], 169, "Geometrik progressiya dastlabki yettita hadining yig‘indisini toping"),
        num(r"$q=2$, $S_7=635$ bo‘lsa, $b_1$ ni toping.", "5",
            [r"$635=\frac{b_1(2^7-1)}{1}=127b_1$.", r"$b_1=5$."], 169, "Agar geometrik progressiyada", variant=True),
        num(r"$S_n=189$, $b_1=3$, $q=2$ bo‘lsa, hadlar soni $n$ ni toping.", "6",
            [r"$3(2^n-1)=189$, $2^n-1=63$.", r"$2^n=64$, $n=6$."], 170, "uning hadlari soni n ni toping"),
        num(r"$S_n=635$, $b_1=5$, $q=2$ bo‘lsa, $n$ ni toping.", "7",
            [r"$5(2^n-1)=635$, $2^n=128$.", r"$n=7$."], 170, "uning hadlari soni n ni toping"),
        num(r"$1+2+4+\dots+128$ yig‘indini toping.", "255",
            [r"$b_1=1$, $q=2$, $b_n=128$.", r"$S=\frac{128\cdot2-1}{1}=255$."], 170, "shu yig‘indini toping"),
        num(r"$5-15+45-\dots+405$ yig‘indini toping.", "305",
            [r"$q=-3$, $405=5\cdot(-3)^4$, demak $n=5$.", r"$S_5=\frac{5(1-(-3)^5)}{1+3}=\frac{5\cdot244}4=305$."], 170, "shu yig‘indini toping"),
        num(r"$b_1=7$, $q=1$ bo‘lsa, $S_{10}$ ni toping.", "70",
            [r"$q=1$ da barcha hadlar $7$ ga teng.", r"$S_{10}=10\cdot7=70$."], 168, "Agar q = 1 bo‘lsa"),
    ])

# 33-§ ------------------------------------------------------------------
P84 = P(171, "322,479,448,616", "p171-kichrayuvchi-kvadratlar")
P85 = P(172, "146,490,258,621", "p172-yarimlab-shtrixlash")
P86 = P(176, "198,495,281,618", "p176-kublar-minorasi")
P87 = P(176, "298,502,419,618", "p176-burchakdagi-aylanalar")
lesson(
    "Cheksiz kamayuvchi geometrik progressiya",
    figures=[P84, P85, P86, P87],
    cards=[
        card("Ta’rif",
             r"Maxrajining moduli birdan kichik ($|q|<1$) geometrik progressiya cheksiz kamayuvchi deyiladi. Masalan, kvadratlar tomonlari $1, \frac12, \frac14, \dots$ nolga yaqinlashadi.",
             171, "cheksiz kamayuvchi progressiyalar deyiladi", fig=P84["id"]),
        card("Cheksiz yig‘indi",
             r"Kvadratning yarmini, keyin qolganining yarmini va hokazo shtrixlasak, butun kvadrat qoplanadi: $\frac12+\frac14+\frac18+\dots=1$.",
             172, "butun kvadrat shtrix bilan qop", fig=P85["id"]),
        card("Yig‘indi formulasi",
             r"$n\to\infty$ da $q^n\to0$, shuning uchun $S=\frac{b_1}{1-q}$ ($|q|<1$). Xususan, $1+q+q^2+\dots=\frac1{1-q}$.",
             173, "Cheksiz kamayuvchi geometrik progressiyaning yig‘indisi deb"),
        card("Davriy kasr",
             r"$0{,}(15)=\frac{15}{100}+\frac{15}{100^2}+\dots=\frac{15/100}{1-1/100}=\frac{15}{99}=\frac5{33}$.",
             175, "Taqribiy qiymatlarni bunday yozish"),
    ],
    examples=[
        ex("Yig‘indini topish",
           r"$1, -\frac13, \frac19, -\frac1{27}, \dots$ progressiya yig‘indisini toping.",
           [r"$b_1=1$, $q=-\frac13$.", r"$S=\frac1{1+\frac13}=\frac34$."], r"$\frac34$", 174,
           "cheksiz kamayuvchi geometrik progressiya yig‘indisini toping"),
        ex("Uchinchi haddan",
           r"$b_3=-1$, $q=\frac17$ bo‘lsa, cheksiz kamayuvchi progressiya yig‘indisini toping.",
           [r"$b_3=b_1q^2$: $-1=\frac{b_1}{49}$, $b_1=-49$.", r"$S=\frac{-49}{1-\frac17}=-\frac{343}6=-57\frac16$."],
           r"$-57\frac16$", 174, "formula bo‘yicha S yig‘indini topamiz"),
    ],
    qs=[
        num(r"$-25, -5, -1, \dots$ cheksiz kamayuvchi progressiya yig‘indisini toping.", "-125/4",
            [r"$b_1=-25$, $q=\frac15$.", r"$S=\frac{-25}{1-\frac15}=-\frac{125}4$."], 175, "geometrik progressiya yig‘indisini toping",
            accept=["-31,25"]),
        num(r"$128, 64, 32, \dots$ cheksiz kamayuvchi progressiya yig‘indisini toping.", "256",
            [r"$q=\frac12$.", r"$S=\frac{128}{1/2}=256$."], 175, "geometrik progressiya yig‘indisini toping"),
        ch(r"$b_1=40$, $b_2=-20$ bo‘lgan geometrik progressiya cheksiz kamayuvchi bo‘ladimi?",
           [r"Ha, $q=-\frac12$", r"Yo‘q, $q=-2$", r"Yo‘q, hadlar ishorasi almashadi", r"Ha, $q=\frac12$"],
           [r"$q=\frac{-20}{40}=-\frac12$.", r"$|q|<1$, demak cheksiz kamayuvchi."], 175, "u cheksiz kamayuvchi bo‘ladimi"),
        num(r"$100, -10, 1, \dots$ progressiya yig‘indisini toping.", "1000/11",
            [r"$q=-\frac1{10}$.", r"$S=\frac{100}{1+\frac1{10}}=\frac{1000}{11}$."], 176,
            "Cheksiz kamayuvchi geometrik progressiya yig‘indisini toping"),
        num(r"Cheksiz kamayuvchi progressiya yig‘indisi $150$, $q=\frac13$. $b_1$ ni toping.", "100",
            [r"$150=\frac{b_1}{1-\frac13}$.", r"$b_1=150\cdot\frac23=100$."], 176, "yig‘indisi 150 ga teng"),
        num(r"$0{,}(3)$ ni oddiy kasr shaklida yozing.", "1/3",
            [r"$0{,}333\ldots=\frac3{10}+\frac3{100}+\dots=\frac{3/10}{1-1/10}$.", r"$=\frac39=\frac13$."], 177,
            "Cheksiz davriy o‘nli kasrni oddiy kasr shaklida yozing"),
        num(r"$0{,}(12)$ ni oddiy kasr shaklida yozing.", "4/33",
            [r"$\frac{12/100}{1-1/100}=\frac{12}{99}$.", r"$=\frac4{33}$."], 177, "Cheksiz davriy o‘nli kasrni oddiy kasr shaklida yozing"),
        ch(r"Qirrasi $a$ bo‘lgan kub ustiga qirrasi $\frac a2$, unga $\frac a4$ va hokazo kublar qo‘yildi. Shakl balandligi:",
           [r"$2a$", r"$\frac32a$", r"$4a$", r"cheksiz katta"],
           [r"$a+\frac a2+\frac a4+\dots$ — $q=\frac12$.", r"$S=\frac a{1-\frac12}=2a$."], 176, "Hosil bo‘lgan shaklning balandligini toping",
           fig=P86["id"]),
        ch(r"$60^\circ$ li burchakka bir-biriga urinuvchi aylanalar ketma-ket ichki chizilgan. Radiuslar progressiyasining maxraji:",
           [r"$\frac13$", r"$\frac12$", r"$\frac14$", r"$\frac{\sqrt3}2$"],
           [r"Markazdan uchgacha masofa $\frac R{\sin30^\circ}=2R$. Ikki qo‘shni aylana uchun $2R_1-2R_2=R_1+R_2$.",
            r"$R_2=\frac{R_1}3$, demak $q=\frac13$."], 177, "li burchakka bir-biriga urinuvchi aylanalar", fig=P87["id"]),
    ])

# IV bobni takrorlash -----------------------------------------------------
P88 = P(185, "190,205,402,328", "p185-sakrayotgan-koptok")
lesson(
    "IV bobni takrorlash",
    figures=[P88],
    cards=[
        card("Formulalar",
             r"Arifmetik: $a_n=a_1+(n-1)d$, $S_n=\frac{(a_1+a_n)n}2$. Geometrik: $b_n=b_1q^{n-1}$, $S_n=\frac{b_1(1-q^n)}{1-q}$; $|q|<1$ da $S=\frac{b_1}{1-q}$.",
             177, "Arifmetik progressiyaning ayirmasini toping"),
        card("Sodda va murakkab protsent",
             r"$b$ so‘m yiliga $p\%$ dan qo‘yilsa: sodda protsentda $n$ yildan keyin $b\left(1+\frac{pn}{100}\right)$ (arifmetik progressiya), murakkab protsentda $b\left(1+\frac p{100}\right)^n$ (geometrik progressiya).",
             183, "Protsentni hisoblashning bu usuli murakkab protsent deyiladi"),
    ],
    examples=[
        ex("Erkin tushish",
           r"Jism birinchi sekundda $4{,}9$ m, keyingi har sekundda oldingisidan $9{,}8$ m ko‘p tushadi. $4410$ m balandlikdan qancha vaqtda tushadi?",
           [r"$a_1=4{,}9$, $d=9{,}8$: $S_n=\frac{2\cdot4{,}9+9{,}8(n-1)}2n=4{,}9n^2$.", r"$4{,}9n^2=4410$, $n^2=900$, $n=30$."],
           r"$30$ s", 182, "Erkin tushayotgan jism birinchi sekundda"),
        ex("Bank omonati",
           r"$4\,000\,000$ so‘m yiliga $8\%$ dan qo‘yildi. Ikki yildan keyin sodda va murakkab protsentda qancha bo‘ladi?",
           [r"Sodda: $4\,000\,000\cdot1{,}16=4\,640\,000$ so‘m.", r"Murakkab: $4\,000\,000\cdot1{,}08^2=4\,665\,600$ so‘m."],
           r"$4\,640\,000$ va $4\,665\,600$ so‘m", 183, "Protsentni hisoblashning bu usuli murakkab protsent deyiladi"),
    ],
    qs=[
        ch(r"$701$ soni $1, 8, 15, 22, \dots$ progressiyaning nechanchi hadi?",
           [r"$101$", r"$100$", r"$102$", r"$99$"],
           [r"$1+7(n-1)=701$.", r"$n-1=100$, $n=101$."], 181, "progressiyaning nechanchi nomerli hadi"),
        ch(r"$1002, 999, 996, \dots$ progressiyaning nechanchi hadidan boshlab hadlar manfiy bo‘ladi?",
           [r"$336$", r"$335$", r"$337$", r"$334$"],
           [r"$a_n=1002-3(n-1)<0$, $n-1>334$.", r"$n\ge336$ ($a_{335}=0$, $a_{336}=-3$)."], 181, "progressiyaning nechanchi nomerli hadidan boshlab"),
        ch(r"$7$ ga karrali dastlabki nechta natural son qo‘shilganda $385$ hosil bo‘ladi?",
           [r"$10$", r"$11$", r"$12$", r"$55$"],
           [r"$7(1+2+\dots+n)=\frac{7n(n+1)}2=385$.", r"$n(n+1)=110$, $n=10$."], 181, "ga karrali dastlabki nechta natural sonni"),
        ch(r"Geometrik progressiyada $b_1=2$, $q=3$. $S_6$ ni toping.",
           [r"$728$", r"$1458$", r"$729$", r"$364$"],
           [r"$S_6=\frac{2(3^6-1)}{3-1}$.", r"$3^6-1=728$."], 181, "Geometrik progressiyada b, = 2,q = 3"),
        num(r"Erkin tushuvchi jism birinchi sekundda $4{,}9$ m, keyingi har sekundda oldingisidan $9{,}8$ m ko‘p yo‘l bosadi. Beshinchi sekundda necha metr bosadi?", "441/10",
            [r"$a_5=a_1+4d$.", r"$4{,}9+4\cdot9{,}8=44{,}1$ m."], 184, "Tushayotgan jism beshinchi sekundda", accept=["44,1"]),
        num(r"Sirk sektorida birinchi qatorda $8$ ta o‘rindiq, har keyingi qatorda bittadan ko‘p, jami $22$ qator. Sektorda nechta joy bor?", "407",
            [r"$S_{22}=\frac{2\cdot8+21\cdot1}2\cdot22$.", r"$37\cdot11=407$."], 184, "Sirkning sektorlaridan birida"),
        num(r"Sayyohlar $140$ km yurishmoqchi: birinchi kun $5$ km, har keyingi kun $2$ km ko‘p. Sayohat necha kun davom etadi?", "10",
            [r"$S_n=\frac{10+2(n-1)}2n=n(n+4)=140$.", r"$n^2+4n-140=0$, $n=10$."], 184, "Sayyohlar daryo bo‘ylab 140 km"),
        num(r"Boshida $6$ ta xamirturush hujayrasi bor, har bo‘linishda soni ikki baravar ortadi. $10$ marta bo‘linishdan keyin nechta bo‘ladi?", "6144",
            [r"$6\cdot2^{10}$.", r"$6\cdot1024=6144$."], 184, "Xamirturush hujayralari"),
        num(r"$3$ m dan tashlangan koptok har safar oldingi balandligining $80\%$ iga ko‘tariladi. Pastga va tepaga bosgan umumiy vertikal yo‘lini toping (metrda).", "27",
            [r"Pastga: $3+2{,}4+1{,}92+\dots=\frac3{1-0{,}8}=15$ m.", r"Tepaga: $2{,}4+1{,}92+\dots=\frac{2{,}4}{0{,}2}=12$ m. Jami $27$ m."],
            184, "Tashlangan elastik koptok", fig=P88["id"]),
        ch(r"Dam oluvchi chorshanba kuni $5$ minut toblandi, har keyingi kuni $5$ minutdan oshirdi. Qaysi kuni $40$ minut toblanadi?",
           ["chorshanba", "seshanba", "payshanba", "dushanba"],
           [r"$5+5(n-1)=40$, $n=8$ — sakkizinchi kun.", r"Chorshanbadan $7$ kun o‘tib yana chorshanba."], 180, "Dam oluvchi shifokor tavsiyasiga"),
    ])

finish()
