"""4-sinf, 1-qism: so‘z ma’nolari va so‘z tarkibiga oid mashqlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p1", 4, "So‘zlarning ma’nosi va tarkibi",
      "grade4/g4p1-ch04-sozlarning-manosi-va-tarkibi.json", first=13)

MA_NODOSH = "Ikki ustundagi ma‘nodosh so‘zlarni toping va juftlab ko‘chiring"
ZID = "Bir-biriga qarama- qarshi ma‘noli so‘zlar zid ma‘noli so‘zlar deyiladi"
SHAKLDOSH = "shakli bir xil, ma‘nosi esa har xil bo‘lgan so‘zlar"
TARKIB = "Berilgan so‘zlar yordamida so‘zlar hosil qiling"


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        if isinstance(answer, str):
            assessments.append(txt(prompt, answer, [feedback], page, quote))
        else:
            assessments.append(ch(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Ma’nodosh so‘zlarni gapga mos tanlash",
    ("Yaqin ma’no", "Ma’nodosh so‘zlar bir-biriga yaqin ma’noni bildiradi: barg va yaproq. Gapga mos ma’nodosh so‘z tanlang.", 42, MA_NODOSH),
    ("Gapni qayta o‘qing", "Bitta so‘zni almashtirganda gapdagi asosiy fikr va uslubga e’tibor bering. Ma’nodoshlar har doim bir xil ta’sir bermaydi.", 39, "ma‘nodosh so‘zlardan mosini qo‘yib"),
    ("Barg yoki yaproq", "«Kuzda daraxtning bargi sarg‘aydi» gapida «barg»ga yaqin ma’noli so‘z toping.",
     ["Barg daraxtning qismi.", "Yaproq ham shu ma’noda ishlatiladi."],
     "Kuzda daraxtning yaprog‘i sarg‘aydi.", 42, "Ko‘makchi Yaproq Parvoz qilmoq Ulkan"),
    [
        ("Qaysi so‘z «barg»ga ma’nodosh?", "yaproq", "Yaproq bargning yaqin ma’nodoshidir.", 42, MA_NODOSH),
        ("«Katta bino»dagi sifatni yaqin ma’noli so‘z bilan almashtiring.", ["ulkan bino", "past bino", "kichik bino"], "Ulkan katta hajmni bildiradi.", 42, "Parvoz qilmoq Ulkan Farqsiz"),
        ("«Yorug‘»ga yaqin ma’noli so‘z qaysi?", ["ravshan", "qorong‘i", "uzoqlik"], "Ravshan va yorug‘ ma’nosi yaqin.", 42, "Yorug‘ Yordamchi Ravshan"),
        ("«Osmon, samo, falak» qanday so‘zlar?", ["ma’nodosh", "zid ma’noli", "shakldosh"], "Ularning ma’nolari bir-biriga yaqin.", 43, "Osmon, samo, falak so‘zlarining ma‘no turini toping"),
        ("Qaysi qator ma’nodosh juftlik?", ["hid, is", "yaxshi, yomon", "kuz, ko‘z"], "Hid va is bir-biriga yaqin ma’noda ishlatiladi.", 43, "hid, is E) kuz, ko‘z"),
    ],
)

practice(
    "Zid ma’noli so‘zlar: maqol va taqqoslash",
    ("Qarama-qarshi ma’no", "Zid ma’noli so‘zlar bir belgining qarama-qarshi tomonlarini ifodalaydi: baland va past.", 44, ZID),
    ("Maqolda qarama-qarshilik", "Maqoldagi ikki holatni solishtiring. Qarama-qarshi so‘zlar muallifning asosiy fikrini ajratib ko‘rsatadi.", 45, "Zid ma‘noli so‘zlarni topib, tagiga chizing"),
    ("Gaplarni solishtirish", "«Terak baland. Bo‘tako‘z past» gaplaridagi zid ma’noli so‘zlarni yozing.",
     ["Baland va past o‘simliklarning bo‘yiga oid.", "Ular belgining ikki qarama-qarshi tomonini bildiradi."],
     "baland — past", 46, "Terak qayrag‘ochdan"),
    [
        ("«Novcha»ga zid ma’noli so‘z qaysi?", ["pakana", "baland", "uzun"], "Novcha baland bo‘yni, pakana past bo‘yni ifodalaydi.", 44, "baland-past, novcha-pakana"),
        ("«Ilm olishning erta-kechi yo‘q» maqolidagi zid so‘zlarning ikkinchisini asos shaklida yozing.", "kech", "Erta va kech vaqt bo‘yicha zid.", 45, "Ilm olishning erta-kechi yo‘q"),
        ("«Iliq so‘z — shakar, sovuq so‘z — zahar» maqolida qaysi sifatlar qarama-qarshi?", ["iliq, sovuq", "so‘z, shakar", "shakar, so‘z"], "Iliq va sovuq bu yerda gapning yoqimli yoki ranjituvchi ekanini ta’kidlaydi.", 47, "Iliq so‘z - shakar, sovuq so‘z - zahar"),
        ("«Yaxshilik qilolmasang, yomonlik ham qilma» maqoli nimani tavsiya qiladi?", ["boshqalarga ziyon yetkazmaslikni", "hech qachon gapirmaslikni", "hamma narsani solishtirishni"], "Maqol yaxshilikni qadrlab, yomonlikdan qaytaradi.", 47, "Yaxshilik qilolmasang, yomonlik ham qilma"),
        ("«Maydon keng, yo‘lak …» gapida kengga zid sifatni qo‘ying.", "tor", "Keng va tor enning zid tomonlarini bildiradi.", 38, "katta - ... saxiy - ... baland - ... to‘g‘ri - ... obod - ... keng"),
    ],
)

practice(
    "Shakldosh so‘zlarni gap ichida farqlash",
    ("Bir shakl, ikki ma’no", "Shakldosh so‘zlarning yozilishi bir xil, ma’nosi har xil bo‘ladi: yoz — fasl, yoz — yozish buyrug‘i.", 48, SHAKLDOSH),
    ("Savol va gap yordam beradi", "So‘zning oldi-ketidagi gap bo‘laklarini o‘qing. Qanday so‘roqqa javob ekanini aniqlang.", 49, "shakldosh so‘zlarga savol bering"),
    ("Qo‘y so‘zining ikki ma’nosi", "«Qo‘y o‘tlayapti» va «Qalamni stolga qo‘y» gaplaridagi bir xil shaklni izohlang.",
     ["Birinchi qo‘y hayvon nomi.", "Ikkinchi qo‘y biror narsani joyiga qo‘yish buyrug‘i."],
     "qo‘y — ot; qo‘y — fe’l", 49, "Soz, oq, taxt, tush, qo‘y, yoz"),
    [
        ("«Yoz keldi» gapidagi yoz nimani bildiradi?", ["faslni", "harakat buyrug‘ini", "ta’mni"], "Yoz narsa yoki vaqt nomi bo‘lib kelgan.", 49, "Soz, oq, taxt, tush, qo‘y, yoz"),
        ("«Savolni daftarga yoz»dagi yoz qaysi turkumga kiradi?", ["fe’l", "ot", "son"], "Bu yerda yoz buyruqni ifodalaydi.", 49, "Soz, oq, taxt, tush, qo‘y, yoz"),
        ("Qaysi gapda qo‘y hayvon nomi?", ["Qo‘y dalada yuribdi.", "Daftarni joyiga qo‘y.", "Qalamni shu yerga qo‘y."], "Birinchi gapda qo‘y nima? so‘rog‘iga javob beradi.", 49, "Soz, oq, taxt, tush, qo‘y, yoz"),
        ("«Oq qog‘oz» birikmasida oq nimani bildiradi?", ["rangni", "oqish harakatini", "miqdorni"], "Oq qog‘ozning rangini bildirgan sifat.", 49, "Soz, oq, taxt, tush, qo‘y, yoz"),
        ("Shakldosh so‘zning qaysi ma’noda kelganini qanday bilamiz?", ["gapni o‘qib, so‘roq beramiz", "faqat harflarini sanaymiz", "faqat birinchi harfga qaraymiz"], "Gapdagi boshqa so‘zlar qaysi ma’no tanlanganini ko‘rsatadi.", 49, "shakldosh so‘zlarga savol bering"),
    ],
)

practice(
    "So‘z tarkibi: asosdan yangi so‘z yasash va uni gapda ishlatish",
    ("Asos va yasovchi", "Asos so‘zning asosiy ma’nosini ifodalaydi. Yasovchi qo‘shimcha ma’noni o‘zgartirib yangi so‘z hosil qiladi: hid — hidli.", 50, "kimyoviy modda ajratib chiqarib, hidli iz qoldiradi"),
    ("Gapga joylashtiring", "Asosdan yangi so‘z yasang, unga savol bering va mazmuni mos gapda ishlating.", 51, TARKIB),
    ("Hid va hidli", "«Hid» va «hidli iz»dagi har bir so‘zga savol bering.",
     ["Hid — nima? savoliga javob beradi.", "Hidli — qanday? savoliga javob beradi."],
     "hid — ot; hid + -li — sifat", 50, "hidli iz qoldiradi"),
    [
        ("«Hidli» so‘zining asosi qaysi?", "hid", "Hidli — hid asosidan yasalgan.", 50, "hidli iz qoldiradi"),
        ("«Gul» so‘zidan -chi bilan qaysi so‘z yasaladi?", "gulchi", "Gul + -chi gul bilan shug‘ullanuvchi shaxsni bildiradi.", 51, TARKIB),
        ("«Atlas ko‘ylak tikdi» gapiga mos yasama shaxs oti qaysi?", ["tikuvchi", "tikuvchidan", "atlasni"], "Tikuvchi — ishni bajaruvchi shaxs.", 51, "Tikdi, yangi, tikuvchi, ko‘ylak, atlas"),
        ("«Hidli iz»dagi sifatni qaysi qo‘shimcha yasagan?", ["-li", "-ni", "-da"], "-li hid borligini bildirgan sifat yasagan.", 50, "hidli iz qoldiradi"),
        ("Aralash berilgan so‘zlardan tuzilgan to‘liq gapni toping.", ["Xalqimiz halol mehnatni qadrlaydi.", "Halol qadrlaydi xalqimiz mehnatni.", "Mehnat xalqimiz halol."], "Xalqimiz — ega, qadrlaydi — kesim. Halol so‘zi mehnatga bog‘langan.", 51, "Halol, xalqimiz, mehnatni, qadrlaydi"),
    ],
)

sys.exit(finish())
