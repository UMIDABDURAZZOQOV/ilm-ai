"""Ona tili 10-sinf, VI bob: Tilim — boyligim (PDF 92–108)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 6, "Tilim — boyligim", "grade10/g10-ch06-tilim-boyligim.json", first=13)

# 13 ─ So‘z yasovchi qo‘shimchalar uslubiyati; shevaga xos so‘zlar
lesson(
    "So‘z yasovchi qo‘shimchalar va shevaga xos so‘zlar",
    cards=[
        rule("So‘z yasovchilar uslubiyati",
             "Bir asosdan turli qo‘shimcha bilan yasalgan **sinonimlar** ma’no **nozikligini** beradi: *mehnatkash — "
             "mehnatchi*, *jilvali — jilvakor — jilvagar*, *basavlat — sersavlat — savlatdor*. Shoirlar yangi so‘z "
             "yasaydi: *ko‘ngilzor, Quyoshiston*.",
             92, "So‘z yasovchi qo‘shimchalarda, asosan, sinonimlikda uslubiy ma‘no nozikligi ifodalanadi"),
        rule("Yasovchi qo‘shimcha xatosi",
             "Qo‘shimchani **yanglish** yoki **ortiqcha** qo‘llash xato: ~~yog‘lik osh~~ → **yog‘li osh**; "
             "~~befarosatsizlik~~ → **befarosatlik** yoki **farosatsizlik**.",
             93, "befarosatsizlik emas, befarosatlik yoki farosatsizlik"),
        rule("Shevaga xos so‘z",
             "Ma’lum **hududda** yashovchilar nutqiga xos so‘z — **dialektizm**: *kallapo‘sh* (Buxoro) — do‘ppi, "
             "*g‘o‘z* (Xorazm) — yong‘oq, *mishiq* (Farg‘ona) — mushuk. Badiiy asarda **mahalliy ruh** uchun ishlatiladi.",
             98, "Ma‘lum bir hududda yashovchi kishilar nutqiga xos so‘z shevaga xos so‘z deyiladi"),
        rule("Sheva — sinonim emas",
             "Bir so‘z shevalarda **turli ma’noda**: *lagan* — Toshkentda osh tovog‘i, Samarqandda kir tog‘orasi. "
             "Sheva so‘zini adabiy muqobiliga **sinonim sanamaslik** kerak.",
             98, "Sheva so‘zini uning adabiy tildagi muqobiliga sinonim sanamaslik lozim"),
    ],
    examples=[
        ex("Xatoni topish",
           "«Bu odamning befarosatsizligi hammani charchatdi» gapini tuzating.",
           ["be- va -siz ikkalasi ham inkor beradi.", "Bittasi yetarli."],
           "befarosatligi (yoki farosatsizligi)", 93, "befarosatsizlik emas, befarosatlik yoki farosatsizlik"),
        ex("Sheva so‘zi",
           "Xorazmlik «g‘o‘z» desa, nima nazarda tutiladi?",
           ["Bu Xorazm shevasiga xos so‘z.", "Adabiy tilda — yong‘oq."],
           "yong‘oq", 98, "g‘o‘z (Xorazm) - yong‘oq"),
    ],
    qs=[
        ch("So‘z yasovchi qo‘shimchalar sinonimlikda nimani ifodalaydi?",
           ["uslubiy ma’no nozikligini", "zamonni", "shaxs-sonni", "kelishikni"],
           ["Ma’no nozikligini."],
           92, "So‘z yasovchi qo‘shimchalarda, asosan, sinonimlikda uslubiy ma‘no nozikligi ifodalanadi"),
        ch("Qaysi birikma to‘g‘ri?",
           ["yog‘li osh", "yog‘lik osh", "yog‘chil osh", "yog‘dor osh"],
           ["-li qo‘shimchasi."],
           93, "yog‘lik osh emas, yog‘li osh"),
        ch("«Befarosatsizlik» so‘zidagi xato nima?",
           ["inkor qo‘shimchasi ortiqcha", "imlo xatosi yo‘q", "ko‘plik yo‘q", "bosh harf kerak"],
           ["be- yoki -siz — bittasi."],
           93, "Nutqda ba‘zan so‘z yasovchi qo‘shimchalarni yanglish va ortiqcha qo‘llash holatlari kuzatiladi"),
        ch("Shevaga xos so‘z fanda qanday ataladi?",
           ["dialektizm", "arxaizm", "varvarizm", "neologizm"],
           ["Dialektizm."],
           98, "Sheva so‘zi fanda dialektizm deb ham yuritiladi"),
        ch("«Kallapo‘sh» qaysi shevaga xos va nimani bildiradi?",
           ["Buxoro, do‘ppi", "Xorazm, yong‘oq", "Farg‘ona, mushuk", "Toshkent, tovoq"],
           ["Buxoro: do‘ppi."],
           98, "kallapo‘sh (Buxoro) - do‘ppi"),
        ch("Farg‘ona shevasida «mishiq» nima?",
           ["mushuk", "sichqon", "it", "qush"],
           ["Mushuk."],
           98, "mishiq (Farg‘ona) - mushuk"),
        ch("Badiiy asarda sheva so‘zlari nima uchun ishlatiladi?",
           ["mahalliy ruhni va qahramon nutqini aniq berish uchun", "imlo xatosi sababli",
            "rasmiylik uchun", "matnni qisqartirish uchun"],
           ["Mahalliy ruh."],
           98, "mahalliy ruhni aks ettirish, asar qahramoni nutqini aniq berish maqsadida"),
        ch("Samarqandda «lagan» qanday ma’noda?",
           ["kir yuviladigan tog‘ora", "osh suziladigan tovoq", "choynak", "qozon"],
           ["Kir tog‘orasi."],
           98, "Samarqandda kir yuviladigan tog‘ora"),
        ch("Sheva so‘zi adabiy muqobiliga sinonim hisoblanadimi?",
           ["yo‘q", "ha, doim", "faqat she’rda", "faqat Toshkentda"],
           ["Sinonim sanalmaydi."],
           98, "Sheva so‘zini uning adabiy tildagi muqobiliga sinonim sanamaslik lozim"),
        ch("Ayrim shevada «pashsha» qaysi so‘z o‘rnida ishlatiladi?",
           ["chivin", "ari", "kapalak", "chumoli"],
           ["Chivin."],
           99, "Biroq ayrim shevada u chivin"),
    ],
)

# 14 ─ Asos va qo‘shimchalar imlosi
lesson(
    "Asos va qo‘shimchalar imlosi",
    cards=[
        rule("Tovush o‘zgarishi",
             "Qo‘shimcha qo‘shilganda: *sayla — saylov, so‘ra — so‘roq, o‘qi — o‘quvchi*; **k → g**: *yurak — yuragim*; "
             "**q → g‘**: *qoshiq — qoshig‘i, yo‘q — yo‘g‘i*. **-ga, -gach, -guncha** k/q dan keyin **-ka/-qa**: "
             "*tokka, qishloqqacha*.",
             102, "tilak-tilaging, yurak-yuragim"),
        rule("Tovush tushishi",
             "*o‘rin — o‘rnim, qorin — qorni, burun — burning, o‘g‘il — o‘g‘ling, yarim — yarmi*; *ulug‘ — ulg‘ay*; "
             "*ikki — ikkov*; *men → meni, mening, meniki*.",
             102, "o‘rin-o‘rnim, qorin-qorni"),
        rule("Tovush ortishi",
             "*parvo — parvoyim*, *obro‘ — obro‘yim*, *avzo — avzoyi*; *u — unda, bunday*.",
             102, "obro‘yim, obro‘ying, obro‘yimiz, obro‘yingiz"),
        card("Tillar taqdiri",
             "Dunyoda ~**6809** til; har oyda **ikkitadan** til o‘lmoqda. YUNESKO **21-fevral**ni **Xalqaro ona tili "
             "kuni** deb e’lon qilgan. Til **ishlatilmasa** o‘ladi.",
             101, "21-fevralni Xalqaro ona tili kuni"),
        card("Til sandig‘i: Tom",
             "*Qulog‘i tom bitgan* iborasidagi **tom** — arabcha «to‘la, butun» (tom ma’noda). Uy tomi bilan "
             "aloqasi **yo‘q**.",
             104, "U arab tilidan kirgan tom so‘zi bo‘lib, asliyatda to‘la, to‘liq, butun"),
    ],
    examples=[
        ex("Qo‘shimcha bilan yozish",
           "qishloq + gacha = ?",
           ["q bilan tugagan so‘zga -gacha → -qacha.", "Natija: qishloqqacha."],
           "qishloqqacha", 102, "chopiqqa, qishloqqacha"),
        ex("Tovush tushishi",
           "burun + im = ?",
           ["Ikkinchi bo‘g‘indagi u tushadi.", "burn + im."],
           "burnim", 102, "burun-burning"),
    ],
    qs=[
        ch("«yurak» so‘ziga -im qo‘shilsa?",
           ["yuragim", "yurakim", "yurakkim", "yurgim"],
           ["k → g."],
           102, "tilak-tilaging, yurak-yuragim"),
        ch("«qoshiq» so‘ziga -i qo‘shilsa?",
           ["qoshig‘i", "qoshiqi", "qoshqi", "qoshig‘ii"],
           ["q → g‘."],
           102, "tayoq-tayog‘i, qoshiq-qoshig‘i"),
        ch("«tok» so‘ziga -ga qo‘shilsa?",
           ["tokka", "tokga", "tokqa", "toqqa"],
           ["-ga → -ka."],
           102, "tokka, yo‘lakkacha"),
        ch("«o‘g‘il» so‘ziga -ing qo‘shilsa?",
           ["o‘g‘ling", "o‘g‘iling", "o‘g‘lning", "o‘g‘ilng"],
           ["i tushadi."],
           102, "o‘g‘il-o‘g‘ling"),
        ch("«obro‘» so‘ziga -im qo‘shilsa?",
           ["obro‘yim", "obro‘im", "obro‘m", "obruyim"],
           ["y orttiriladi."],
           102, "obro‘yim, obro‘ying"),
        ch("«sayla» fe’lidan -v bilan qanday ot yasaladi?",
           ["saylov", "saylav", "saylaov", "saylo"],
           ["a → o."],
           102, "sayla-saylov, sina-sinov"),
        ch("«ikki» so‘ziga -ov qo‘shilsa?",
           ["ikkov", "ikkiov", "ikkiyov", "ikov"],
           ["i tushadi."],
           102, "ikki-ikkov, ikki-ikkala"),
        ch("Qo‘shimcha qo‘shilganda qanday fonetik hodisalar yuz beradi?",
           ["tovush o‘zgarishi, tushishi, ortishi", "faqat tovush ortishi", "hech qanday", "faqat urg‘u ko‘chishi"],
           ["Uch hodisa."],
           102, "Ayrim so‘zlarga qo‘shimcha qo‘shilishi natijasida tarkibida quyidagi fonetik hodisalar yuz beradi"),
        ch("Xalqaro ona tili kuni qachon nishonlanadi?",
           ["21-fevral", "21-oktyabr", "8-mart", "1-sentabr"],
           ["21-fevral."],
           101, "21-fevralni Xalqaro ona tili kuni"),
        ch("«Qulog‘i tom bitgan» iborasidagi «tom» nimani bildiradi?",
           ["to‘la, butunlay", "uyning tomi", "kitob jildi", "tovush"],
           ["Arabcha «to‘la»."],
           104, "U arab tilidan kirgan tom so‘zi bo‘lib, asliyatda to‘la, to‘liq, butun"),
    ],
)

sys.exit(finish())
