"""Algebra 9, IX sinf algebra kursini takrorlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import *  # noqa: E402,F403

start("math-uz-g9-p1", 6, "9-sinf algebra kursini takrorlash", "grade9/g9p1-ch06-takrorlash.json", first=48)


def P(page, box, name):
    return pic(f"algebra-9/{name}.webp", page, box, raw=True)


P93 = P(222, "200,313,412,410", "p222-parabolalar")
P94 = P(224, "362,203,460,300", "p224-teleskop-kozgusi")

lesson(
    "Kvadrat funksiya va tengsizliklar",
    figures=[P93, P94],
    cards=[
        card("Parabola",
             r"$y=ax^2+bx+c$ grafigi — parabola: $a>0$ da tarmoqlari yuqoriga, $a<0$ da pastga yo‘nalgan; uchining abssissasi $x_0=-\frac b{2a}$.",
             222, "funksiya grafigidan foydalanib", fig=P93["id"]),
        card("Kvadrat tengsizlik",
             r"$ax^2+bx+c>0$ ni yechish uchun ildizlar topiladi va parabola qaysi oraliqlarda $Ox$ o‘qidan yuqorida (pastda) ekanligi aniqlanadi.",
             222, "Tengsizlikni yeching (516—519)"),
    ],
    examples=[
        ex("Uchi bo‘yicha parabola",
           r"Parabola $Ox$ o‘qini $x=5$ da kesadi, uchi $\left(2\frac34;\ 10\frac18\right)$. Tenglamasini yozing.",
           [r"$y=a\left(x-\frac{11}4\right)^2+\frac{81}8$.", r"$x=5$: $a\cdot\frac{81}{16}+\frac{81}8=0$, $a=-2$.",
            r"$y=-2\left(x-\frac{11}4\right)^2+\frac{81}8=-2x^2+11x-5$."],
           r"$y=-2x^2+11x-5$", 223, "Agar parabola abssissalar o‘qini 5 nuqtada kessa"),
    ],
    qs=[
        ch(r"93-rasm a) dagi parabola uchun $a$ koeffitsiyent:",
           [r"$a<0$", r"$a>0$", r"$a=0$"],
           [r"Parabolaning tarmoqlari pastga yo‘nalgan.", r"Demak, $a<0$."], 222, "funksiya grafigidan foydalanib", fig=P93["id"]),
        ch(r"$(x+15)(x+4)<0$ tengsizlikni yeching.",
           [r"$-15<x<-4$", r"$x<-15$, $x>-4$", r"$4<x<15$", r"$-4<x<15$"],
           [r"Ildizlar: $-15$ va $-4$.", r"Ko‘paytma manfiy — ildizlar orasida."], 222, "Tengsizlikni yeching (516—519)"),
        ch(r"$x^2+3x-54<0$ tengsizlikni yeching.",
           [r"$-9<x<6$", r"$-6<x<9$", r"$x<-9$, $x>6$", r"$x<-6$, $x>9$"],
           [r"$x^2+3x-54=0$: $x=\frac{-3\pm15}2$, ya’ni $-9$ va $6$.", r"$a>0$, demak ildizlar orasida manfiy."], 222, "Tengsizlikni yeching (516—519)"),
        num(r"$x^2-24x+144\le0$ tengsizlikning yechimini toping.", "12",
            [r"$x^2-24x+144=(x-12)^2$.", r"$(x-12)^2\le0$ faqat $x=12$ da."], 222, "Tengsizlikni yeching (516—519)"),
        num(r"$x^2+px+q$ uchhad $x=0$ da $-14$, $x=2$ da $-20$ qiymat qabul qiladi. $p$ ni toping.", "-5",
            [r"$x=0$: $q=-14$.", r"$x=2$: $4+2p-14=-20$, $p=-5$."], 223, "kvadrat uchhadning p va q koeffitsiyentlarini toping"),
        num(r"$y=x^2+px+q$ parabola $Ox$ o‘qiga $x=-7$ nuqtada urinadi. $q$ ni toping.", "49",
            [r"Urinish nuqtasi — ikki karrali ildiz: $y=(x+7)^2$.", r"$y=x^2+14x+49$, $q=49$."], 223, "abssissalar o‘qi bilan x = -7 nuqtada urinsa"),
        expr(r"$y=ax^2+bx+c$ grafigi $K(-2;0)$, $L(1;0)$, $M(0;2)$ nuqtalardan o‘tadi. Funksiyani yozing ($y$ ning ifodasi).", "-x^2-x+2", ["x"],
             [r"$y=a(x+2)(x-1)$; $x=0$ da $-2a=2$, $a=-1$.", r"$y=-(x+2)(x-1)=-x^2-x+2$."], 224, "2) K(-2;0), L(1;0), M(0; 2) nuqtalardan"),
        ch(r"Teleskop ko‘zgusining kesimi uchi koordinatalar boshida bo‘lgan parabola; uning eni $2r$, chuqurligi $h$ (94-rasm). Parabola tenglamasi:",
           [r"$y=\frac h{r^2}x^2$", r"$y=\frac r{h^2}x^2$", r"$y=\frac hrx^2$", r"$y=hx^2$"],
           [r"$y=ax^2$ va $x=r$ da $y=h$.", r"$ar^2=h$, $a=\frac h{r^2}$."], 224, "Teleskopning (reflektorning) qayta", fig=P94["id"]),
        num(r"Trapetsiyaning yuzi $19{,}22\ \text{cm}^2$ dan ortiq, o‘rta chizig‘i balandligidan ikki marta katta. Balandlik qaysi sondan katta bo‘lishi kerak (cm)?", "31/10",
            [r"$S=2h\cdot h=2h^2>19{,}22$.", r"$h^2>9{,}61$, $h>3{,}1$."], 223, "Trapetsiyaning yuzi 19,22 em? dan ortiq", accept=["3,1"]),
        ch(r"$x^2-4|x|+3=0$ tenglamaning ildizlari:",
           [r"$\pm1$; $\pm3$", r"$1$; $3$", r"$\pm2$", r"$-1$; $-3$"],
           [r"$|x|^2-4|x|+3=0$: $|x|=1$ yoki $|x|=3$.", r"$x=\pm1$, $x=\pm3$."], 224, "Tenglamaning haqiqiy ildizlarini toping"),
    ])

lesson(
    "Trigonometriya va progressiyalar",
    cards=[
        card("Qo‘shish formulalari",
             r"$\sin(\alpha\pm\beta)=\sin\alpha\cos\beta\pm\cos\alpha\sin\beta$; $\cos(\alpha\pm\beta)=\cos\alpha\cos\beta\mp\sin\alpha\sin\beta$; $\sin2\alpha=2\sin\alpha\cos\alpha$.",
             225, "Ko‘paytuvchilarga ajrating"),
        card("Progressiyalar",
             r"$a_n=a_1+(n-1)d$, $S_n=\frac{(a_1+a_n)n}2$; $b_n=b_1q^{n-1}$, $S_n=\frac{b_1(q^n-1)}{q-1}$; $|q|<1$ da $S=\frac{b_1}{1-q}$.",
             226, "Cheksiz kamayuvchi geometrik progressiya yig‘indisini toping"),
    ],
    examples=[
        ex("Yig‘indi sinusi",
           r"$\sin\alpha=0{,}6$, $\sin\beta=-0{,}28$, $0<\alpha<\frac\pi2$, $\pi<\beta<\frac{3\pi}2$. $\sin(\alpha+\beta)$ ni toping.",
           [r"$\cos\alpha=0{,}8$; III chorakda $\cos\beta=-\sqrt{1-0{,}0784}=-0{,}96$.",
            r"$\sin(\alpha+\beta)=0{,}6\cdot(-0{,}96)+0{,}8\cdot(-0{,}28)=-0{,}576-0{,}224=-0{,}8$."],
           r"$-0{,}8$", 225, "Hisoblang: 1) cos(o.— PB)"),
    ],
    qs=[
        num(r"Yuqoridagi shartlarda $\cos(\alpha-\beta)$ ni toping.", "-117/125",
            [r"$\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta$.", r"$0{,}8\cdot(-0{,}96)+0{,}6\cdot(-0{,}28)=-0{,}768-0{,}168=-0{,}936$."],
            225, "Hisoblang: 1) cos(o.— PB)", accept=["-0,936"]),
        ch(r"$\sin2\alpha-2\sin\alpha$ ni ko‘paytuvchilarga ajrating.",
           [r"$2\sin\alpha(\cos\alpha-1)$", r"$2\sin\alpha(1-\cos\alpha)$", r"$2\cos\alpha(\sin\alpha-1)$", r"$\sin\alpha(\cos\alpha-2)$"],
           [r"$\sin2\alpha=2\sin\alpha\cos\alpha$.", r"$2\sin\alpha\cos\alpha-2\sin\alpha=2\sin\alpha(\cos\alpha-1)$."], 225, "Ko‘paytuvchilarga ajrating"),
        ch(r"$P(1;0)$ nuqtani $A(0;1)$ nuqtaga o‘tkazadigan burish burchaklari:",
           [r"$\frac\pi2+2\pi k$, $k\in Z$", r"$\pi+2\pi k$, $k\in Z$", r"$-\frac\pi2+2\pi k$, $k\in Z$", r"$2\pi k$, $k\in Z$"],
           [r"$A(0;1)$ — birlik aylananing eng yuqori nuqtasi.", r"Unga $\frac\pi2$ burish va to‘liq aylanishlar qo‘shilgani olib keladi."],
           225, "nuqtani: 1) A(0; 1)"),
        ch(r"Qaysi biri katta: $(2\sqrt{0{,}5})^{0{,}3}$ yoki $(2\sqrt{0{,}5})^{0{,}37}$?",
           [r"$(2\sqrt{0{,}5})^{0{,}37}$", r"$(2\sqrt{0{,}5})^{0{,}3}$", "ular teng"],
           [r"$2\sqrt{0{,}5}=\sqrt2>1$.", r"Asos $1$ dan katta bo‘lsa, katta daraja katta qiymat beradi."], 224, "Ifodalarning qiymatlarini taqqoslang"),
        num(r"$\sqrt{x+3}=8$ tenglamani yeching.", "61",
            [r"Kvadratga ko‘taramiz: $x+3=64$.", r"$x=61$; tekshiruv: $\sqrt{64}=8$."], 227, "Tenglamani yeching: 1) vx 2=4"),
        num(r"Arifmetik progressiyada $a_1=2$, $a_{20}=120$. Dastlabki $20$ ta had yig‘indisini toping.", "1220",
            [r"$S_{20}=\frac{(a_1+a_{20})\cdot20}2$.", r"$(2+120)\cdot10=1220$."], 226, "120,n= 20 bo‘lsa, arifmetik progressiya"),
        num(r"Geometrik progressiyada $b_1=1$, $q=5$. Dastlabki $4$ ta had yig‘indisini toping.", "156",
            [r"$S_4=\frac{5^4-1}{5-1}$.", r"$\frac{624}4=156$."], 226, "geometrik progressiyaning n-hadini va dastlabki n ta hadi"),
        num(r"Geometrik progressiyada $b_4=-5000$, $q=-10$. $b_1$ ni toping.", "5",
            [r"$b_4=b_1q^3=b_1\cdot(-1000)$.", r"$b_1=\frac{-5000}{-1000}=5$."], 226, "Agar geometrik progressiya uchun"),
        num(r"$5, -1, \frac15, \dots$ cheksiz kamayuvchi geometrik progressiya yig‘indisini toping.", "25/6",
            [r"$q=-\frac15$.", r"$S=\frac5{1+\frac15}=\frac{25}6$."], 226, "Cheksiz kamayuvchi geometrik progressiya yig‘indisini toping"),
        num(r"Geometrik progressiyada $q=3$, $S_6=1820$. $b_1$ ni toping.", "5",
            [r"$S_6=\frac{b_1(3^6-1)}{3-1}=364b_1$.", r"$364b_1=1820$, $b_1=5$."], 227, "Geometrik progressiyada q- 3"),
    ])

finish()
