"""Ona tili 10-sinf, V bob: Ruhiy tarbiya (PDF 76–91)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 5, "Ruhiy tarbiya", "grade10/g10-ch05-ruhiy-tarbiya.json", first=11)

# 11 ─ Qo‘shma gaplar uslubiyati; gap bo‘laklari tartibi
lesson(
    "Qo‘shma gap uslubiyati va gap bo‘laklari tartibi",
    cards=[
        rule("Bir mazmun — har xil shakl",
             "Bir fikrni **sodda gap**, **bog‘langan**, **ergash gapli** yoki **bog‘lovchisiz** qo‘shma gap bilan "
             "berish mumkin: ular **ma’nodosh**. Shakl nutq maqsadiga qarab tanlanadi.",
             82, "bog‘langan, ergashgan hamda bog‘lovchisiz qo‘shma gaplar o‘zaro ma‘nodosh bo‘lishi mumkin"),
        rule("Ergash gapli qo‘shma gap ta’siri",
             "Fikr **ergash gapli** qo‘shma gap bilan berilsa, mazmun **ta’sirli, bo‘yoqdor** bo‘ladi: "
             "*Kimki zamon bilan hamnafas bo‘lsa, u boshqalardan bir qadam oldin yuradi.*",
             82, "Fikr ergash gapli qo‘shma gaplar bilan ifodalanganda esa mazmun ta‘sirli, bo‘yoqdor bo‘ladi"),
        rule("Gap bo‘laklari tartibi",
             "**Odatdagi** tartib: ega (aniqlovchisi bilan) **oldin**, kesim **oxirida**. **O‘zgargan** tartib — "
             "**inversiya**: so‘zni **ta’kidlash** va she’riyat talabi bilan; nasrdan ko‘ra **she’rda** ko‘p: "
             "*Ko‘pkariga kirganning / Halollik erur dardi.*",
             86, "O‘zgargan tartib (bu inversiya ham deyiladi)"),
        card("Til sandig‘i: Ayyuhannos",
             "Arabcha «**ey odamlar**». Jarchilar shu so‘z bilan murojaat qilgan; *ayyuhannos solmoq* — "
             "baqir-chaqir, dod-faryod ko‘tarmoq.",
             83, "Ayyuhannos so‘zi arab tilidan kirgan, asliyatda ey odamlar degan ma‘noni anglatadi"),
    ],
    examples=[
        ex("Shaklni aniqlash",
           "«Zamon bilan hamnafas bo‘ling, shunda boshqalardan bir qadam oldin yurasiz.» Bu qanday gap?",
           ["Ikki qism bor.", "Bog‘lovchi yo‘q, «shunda» — ravish."],
           "bog‘lovchisiz qo‘shma gap", 82, "shunda boshqlardan bir qadam oldin yurasiz. (bog‘lovchisiz qo‘shma gap)"),
        ex("Inversiyani tiklash",
           "«Ko‘pkariga kirganning halollik erur dardi» — odatdagi tartibda?",
           ["Ega: dardi (kirganning dardi).", "Kesim oxirga: halollik erur."],
           "Ko‘pkariga kirganning dardi halollik erur", 86, "Halollik erur dardi"),
    ],
    qs=[
        ch("Bir mazmunni har xil shaklda berish mumkinmi?",
           ["ha, ifoda shakllari har xil bo‘ladi", "yo‘q, faqat bitta shakl", "faqat she’rda", "faqat rasmiy uslubda"],
           ["Ha."],
           82, "Nutqda bir mazmunni har xil ifoda shakllari bilan berish mumkin"),
        ch("«Zamon bilan hamnafas bo‘lganlar boshqalardan bir qadam oldin yurishadi» — qanday gap?",
           ["sodda gap", "bog‘langan qo‘shma gap", "ergash gapli qo‘shma gap", "bog‘lovchisiz qo‘shma gap"],
           ["Bitta kesim."],
           82, "Zamon bilan hamnafas bo‘lganlar boshqalardan bir qadam oldin yurishadi. (sodda gap)"),
        ch("«Kimki zamon bilan hamnafas bo‘lsa, u boshqalardan bir qadam oldin yuradi» — qanday gap?",
           ["ergash gapli qo‘shma gap", "sodda gap", "bog‘langan qo‘shma gap", "bog‘lovchisiz qo‘shma gap"],
           ["Kimki… u — nisbiy so‘zli ergash gap."],
           82, "u boshqalardan bir qadam oldin yuradi. (ergash gapli qo‘shma gap)"),
        ch("«Zamon bilan hamnafas bo‘ling va boshqalardan bir qadam oldin yuring» — qanday gap?",
           ["bog‘langan qo‘shma gap", "ergash gapli qo‘shma gap", "sodda gap", "bog‘lovchisiz qo‘shma gap"],
           ["«va» — teng bog‘lovchi."],
           82, "bir qadam oldin yuring. (bog‘langan qo‘shma gap)"),
        ch("Qaysi qo‘shma gap bilan ifodalanganda mazmun ta’sirliroq bo‘ladi?",
           ["ergash gapli", "bog‘langan", "bog‘lovchisiz", "farqi yo‘q"],
           ["Ergash gapli."],
           82, "Fikr ergash gapli qo‘shma gaplar bilan ifodalanganda esa mazmun ta‘sirli, bo‘yoqdor bo‘ladi"),
        ch("Odatdagi tartibda kesim qayerda keladi?",
           ["gap oxirida", "gap boshida", "eganing oldida", "istalgan joyda"],
           ["Oxirida."],
           86, "Odatdagi tartibda ega (o‘z aniqlovchisi bilan) oldin, kesim gapning oxirida keladi"),
        ch("Gap bo‘laklarining o‘zgargan tartibi yana qanday ataladi?",
           ["inversiya", "tavtologiya", "ellipsis", "parallellik"],
           ["Inversiya."],
           86, "O‘zgargan tartib (bu inversiya ham deyiladi)"),
        ch("Inversiya ko‘proq qayerda uchraydi?",
           ["she’riyatda", "rasmiy hujjatda", "ilmiy maqolada", "lug‘atda"],
           ["She’riyatda."],
           86, "nasrga nisbatan ko‘proq she‘riyatda uchraydi"),
        ch("Gap bo‘laklari tartibi necha xil?",
           ["ikki xil: odatdagi va o‘zgargan", "bir xil", "uch xil", "to‘rt xil"],
           ["Ikki xil."],
           86, "Gap bo‘laklari tartibi ikki xil: a) odatdagi tartib; b) o‘zgargan tartib"),
        ch("«Ayyuhannos» so‘zi asli qanday ma’noda?",
           ["ey odamlar", "jim bo‘ling", "xayr", "assalomu alaykum"],
           ["Ey odamlar."],
           83, "asliyatda ey odamlar degan ma‘noni anglatadi"),
    ],
)

# 12 ─ Argo va jargonlar
lesson(
    "Argo va jargonlar",
    cards=[
        rule("Argo va jargon",
             "Ayrim **kasbiy yoki ijtimoiy guruhning** chegaralangan so‘zlari. Ko‘pchilikdan **ajralib turish**, "
             "fikrni **sir tutish** yoki qulaylik uchun ishlatiladi.",
             89, "ko‘pchilikdan ajralib turish, fikrni sir tutish maqsadida yoki qulaylik uchun qo‘llaniladi"),
        card("Jargon namunalari",
             "**Dasturchi**: fleshka → *flesh*, vinchestr → *vint*. **Yoshlar**: *ok* — juda yaxshi, *g‘isht* — xunuk, "
             "*uxlatmoq* — aldamoq. **O‘g‘rilar**: *stukach* — chaqimchi. **Artistlar**: *qistir-qistir* — pul, "
             "*sezon* — to‘y mavsumi.",
             89, "yoshlar jargoni (ok-juda yaxshi, g‘isht-xunuk, uxlatmoq-aldamoq)"),
        rule("Adabiy nutqda",
             "Jargon adabiy nutq **sofligini buzadi**: o‘rniga adabiy so‘z ishlatiladi — *yaxladingmi* → "
             "**yiqildingmi**, *shaytonsuv* → **aroq**, *sirkach* → **masxaraboz**.",
             90, "Yopdingmi yo yaxladingmi"),
    ],
    examples=[
        ex("Adabiy tilga o‘girish",
           "«Menga gapiryapsanmi, g‘irt sirkach ekansan-ku» — jargonni almashtiring.",
           ["sirkach — jargon.", "Adabiy muqobili: masxaraboz."],
           "g‘irt masxaraboz ekansan-ku", 90, "g‘irt sirkach ekansan-ku"),
        ex("Jargonni tanish",
           "«U meni uxlatdi» (yoshlar nutqida) nimani bildiradi?",
           ["uxlatmoq — yoshlar jargoni.", "Ma’nosi: aldamoq."],
           "U meni aldadi", 89, "uxlatmoq-aldamoq"),
    ],
    qs=[
        ch("Argo va jargon nima?",
           ["ayrim guruhning qo‘llanishi chegaralangan so‘zlari", "umumxalq so‘zlari", "ilmiy atamalar",
            "eskirgan so‘zlar"],
           ["Guruh leksikasi."],
           89, "ayrim professional yoki ijtimoiy guruhning qo‘llanishi chegaralangan leksika tarkibi"),
        ch("Jargon nima maqsadda ishlatiladi?",
           ["ajralib turish, sir tutish yoki qulaylik uchun", "rasmiylik uchun", "ilmiy aniqlik uchun",
            "imloni soddalashtirish uchun"],
           ["Ajralib turish, sir tutish."],
           89, "fikrni sir tutish maqsadida yoki qulaylik uchun qo‘llaniladi"),
        ch("Yoshlar jargonida «g‘isht» nimani bildiradi?",
           ["xunuk", "qattiq", "qimmat", "aqlli"],
           ["Xunuk."],
           89, "g‘isht-xunuk"),
        ch("Yoshlar jargonida «uxlatmoq» nimani bildiradi?",
           ["aldamoq", "tinchitmoq", "maqtamoq", "yengmoq"],
           ["Aldamoq."],
           89, "uxlatmoq-aldamoq"),
        ch("«Stukach» qaysi guruh jargoni?",
           ["o‘g‘rilar", "dasturchilar", "artistlar", "shifokorlar"],
           ["O‘g‘rilar jargoni: chaqimchi."],
           89, "o‘g‘rilar jargoni (stukach-chaqimchi"),
        ch("Artistlar jargonida «sezon» nimani bildiradi?",
           ["to‘y mavsumi", "yil fasli", "kino", "pul"],
           ["To‘y mavsumi."],
           89, "sezon-to‘y mavsumi"),
        ch("«Flesh», «vint» qaysi guruh jargoni?",
           ["dasturchilar", "o‘g‘rilar", "artistlar", "haydovchilar"],
           ["Dasturchilar."],
           89, "programmist jargoni (fleshka"),
        ch("«Yopdingmi yo yaxladingmi?» gapidagi «yaxladingmi» adabiy tilda qanday?",
           ["yiqildingmi", "muzladingmi", "uxladingmi", "topshirdingmi"],
           ["Imtihondan yiqildingmi."],
           90, "Topshirdingmi yo yiqildingmi"),
        ch("«Shaytonsuv» so‘zining adabiy muqobili?",
           ["aroq", "suv", "choy", "sharbat"],
           ["Aroq."],
           90, "aroqdan ichib olgach"),
        ch("«Sirkach» so‘zining adabiy muqobili?",
           ["masxaraboz", "sirk xodimi", "akrobat", "mehmon"],
           ["Masxaraboz."],
           90, "g‘irt masxaraboz ekansan-ku"),
    ],
)

sys.exit(finish())
