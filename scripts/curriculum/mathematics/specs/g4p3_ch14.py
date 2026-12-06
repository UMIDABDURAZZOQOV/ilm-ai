"""Matematika 4-sinf, 3-qism. 99-mavzu, PDF 88–90."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, num, pic, start


def picture(page, name, pixels):
    box = ",".join(f"{value * 72 / 150:g}" for value in pixels)
    return pic(f"matematika-4-p3/p{page:03d}-{name}.webp", page, box, raw=True)


start("math-uz-g4-p3", 14, "Kasrlarni natural songa ko‘paytirish",
      "grade4/g4p3-ch14-kasrlarni-natural-songa-kopaytirish.json", first=29)

masks = picture(88, "teatr-niqoblari", (481, 109, 798, 317))
tickets = picture(88, "chipta-taxlamlari", (123, 399, 780, 475))
shows = picture(89, "teatr-chiptalari-sxemasi", (92, 701, 807, 1112))
curtain = picture(90, "sahna-pardasi", (626, 327, 809, 506))
multiply_quote = "O‘rganilgan qoida yordamida ko‘paytirishni bajaring."
lesson(
    "Kasrlarni natural songa ko‘paytirish",
    figures=[masks, tickets, shows, curtain],
    cards=[
        card("Bir xil kasrlarni takroran qo‘shing", r"$\frac25\times2=\frac25+\frac25=\frac45$.",
             88, "Ko‘p martali qo‘shishni eslang.", fig=masks["id"]),
        card("Suratni ko‘paytiring",
             r"Kasrni natural songa ko‘paytirganda maxraj o‘zgarmaydi. Masalan, $\frac23\times4=\frac83=2\frac23$.",
             88, "suratni shu songa ko‘paytirish kerak.", fig=curtain["id"]),
    ],
    examples=[
        ex("Ko‘ylaklar uchun tasma", r"Bitta raqqosa ko‘ylagiga $\frac58$ m sariq tasma kerak. 10 ta ko‘ylakka necha metr kerak?",
           [r"Suratni 10 ga ko‘paytiring. $\frac58\times10=\frac{50}{8}$.", r"$\frac{50}{8}=6\frac28$ m."],
           r"$6\frac28$ m", 89, "Bitta raqqosaning ko‘ylagiga sariq tasma kerak."),
    ],
    qs=[
        num("Rasmdagi 5 ta taxlamning har birida 5 tadan chipta bor. Jami nechta chipta qolgan?",
            "25", [r"$5+5+5+5+5=5\times5=25$ ta."],
            88, "Agar 5 ta taxlam chiqqan bo‘lsa, nechta chipta qolgan?", fig=tickets["id"]),
        ch(r"$\frac3{11}\times3$ ning javobini tanlang.",
           [r"$\frac9{11}$", r"$\frac9{33}$", r"$\frac6{11}$"],
           [r"$\frac3{11}+\frac3{11}+\frac3{11}=\frac9{11}$."],
           88, "Mustaqil hisoblang."),
        num(r"$\frac57\times8=?$", "5 5/7",
            [r"Suratni 8 ga ko‘paytiring. $\frac{5\times8}{7}=\frac{40}7=5\frac57$."], 88, multiply_quote),
        num(r"$\frac8{20}\times14=?$", "5 12/20",
            [r"$\frac{8\times14}{20}=\frac{112}{20}$.", r"$\frac{112}{20}=5\frac{12}{20}$."], 88, multiply_quote),
        num(r"Konsertda $\frac23$ soatdan uch bo‘lim, $\frac13$ soatdan ikki tanaffus bor. Konsert necha soat davom etadi?",
            "2 2/3", [r"Bo‘limlar $\frac23\times3=2$ soat. Tanaffuslar $\frac13\times2=\frac23$ soat.",
                      r"Jami $2\frac23$ soat."], 89, "konsert qancha vaqt davom etadi?"),
        num("Sxemaga qarang. Balet, opera va teatrga jami nechta chipta sotilgan?",
            "510", [r"Operaga $176-12=164$ ta. Balet va operaga jami $176+164=340$ ta.",
                    r"Teatrga $340\div2=170$ ta. Jami $340+170=510$ ta."],
            89, "Sxema bo‘yicha masala tuzing va uni yeching.", fig=shows["id"]),
        ch("Sahna eni 24 m, balandligi 17 m. Parda matosining umumiy eni sahna enidan ikki marta uzun. Matoning yuzi qancha?",
           ["816 m²", "408 m²", "1 632 m²"],
           [r"Matoning eni $24\times2=48$ m.", r"Yuzi $48\times17=816$ m²."],
           90, "pardaga ketadigan matoning yuzini toping."),
        num("Spektakl 90 daqiqa. Birinchi bo‘lim bilan tanaffus 60 daqiqa, ikkinchi bo‘lim bilan tanaffus 50 daqiqa. Tanaffus necha daqiqa?",
            "20", ["Ikki vaqtni qo‘shganda tanaffus ikki marta sanaladi.", "$60+50-90=20$ daqiqa."],
            90, "Antrakt necha minut davom etadi?"),
        ch(r"Jamoada 96 kishi bor. $\frac34$ qismi «Uyqudagi go‘zal»da, $\frac56$ qismi «Qarsildoq»da qatnashadi. Qaysi baletda ko‘proq va necha marta?",
           [r"«Qarsildoq»da, $\frac{10}9$ marta", r"«Qarsildoq»da, $\frac98$ marta",
            r"«Uyqudagi go‘zal»da, $\frac{10}9$ marta"],
           [r"«Uyqudagi go‘zal»da $96\div4\times3=72$ kishi, «Qarsildoq»da $96\div6\times5=80$ kishi.",
            r"$80\div72=\frac{10}{9}$."], 90, "Qaysi spektaklda ko‘p va necha marta ko‘p odam qatnashadi?"),
    ],
)

raise SystemExit(finish())
