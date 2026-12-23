"""Ona tili 7-sinf, 3-mavzu: Turon yo‘lbarsi (PDF 24–35)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 3, "Turon yo‘lbarsi", "grade7/g7-ch03-yolbars.json", first=4)

D = "ona-tili-7/"
yolbars1 = pic(D + "p024-yolbars.webp", 24, "0,605,595,842", raw=True)
xitoy = pic(D + "p025-chumchuqlarga-qiron.webp", 25, "43,108,519,493", raw=True)
sarlavha = pic(D + "p025-sarlavhalar.webp", 25, "44,550,521,760", raw=True)
juftlar = pic(D + "p026-olmosh-juftlari.webp", 26, "60,525,578,768", raw=True)
chumchuq = pic(D + "p027-chumchuqlar.webp", 27, "0,615,595,842", raw=True)
qizil_kitob = pic(D + "p028-qizil-kitob.webp", 28, "295,565,565,745", raw=True)
yolbars2 = pic(D + "p029-turon-yolbarsi.webp", 29, "0,500,595,842", raw=True)
xarita = pic(D + "p030-xarita.webp", 30, "1")
naqsh = pic(D + "p030-sherdor-naqshi.webp", 30, "0,605,595,842", raw=True)
ari = pic(D + "p031-ari.webp", 31, "3")
ekologiya1 = pic(D + "p032-ekologik-muammolar.webp", 32, "40,218,595,760", raw=True)
ekologiya2 = pic(D + "p033-ekologik-muammolar.webp", 33, "0,40,595,760", raw=True)
izlar = pic(D + "p034-uglerod-izi.webp", 34, "150,562,595,842", raw=True)
tangalar = pic(D + "p035-tangalar.webp", 35, "1")
paxta = pic(D + "p035-paxta-chanogi.webp", 35, "2")

# 4 ─ Olmoshlar
lesson(
    "Olmoshlar va ularning vazifasi",
    figures=[yolbars1, xitoy, sarlavha, juftlar, chumchuq, yolbars2, xarita, naqsh],
    cards=[
        rule("Olmosh",
             "**Olmoshlar** so‘z, so‘z birikmasi, gap va matnlarga ishora qiladi, ularning o‘rnida almashib keladi. "
             "Salimning sochlari sariq. **U** hecham o‘zbekka o‘xshamaydi (u — Salim o‘rnida). Asrora sahnaga "
             "chiqmadi. **Bu** Lola opaning jahlini chiqardi (bu — butun gapga ishora). Olmosh nutqiy qisqalik, "
             "ravonlik uchun va o‘rinsiz takrorning oldini oladi.",
             26, "Olmoshlar so‘z, so‘z birikmasi, gaplar va matnlarga ishora qiladi", fig="p026-olmosh-juftlari"),
        card("Chumchuqlarga qiron keltirgan Xitoy",
             "Biolog Chjou Szyan bug‘doyni asrash uchun chumchuq va kalamushlarni qirishni taklif qildi. «Katta "
             "sakrash» dasturida chumchuqlar charchatib o‘ldirildi. Natijada tabiat muvozanati buzildi: chigirtka va "
             "shilliqqurtlar ko‘payib, hosil kamaydi, ocharchilik boshlandi.",
             27, "biolog Chjou Szyan edi", figs=["p025-chumchuqlarga-qiron", "p025-sarlavhalar", "p027-chumchuqlar"]),
        card("Turon yo‘lbarsi (Nargis Qosimova)",
             "Yo‘lbars — Osiyo hayvoni, Afrikada yo‘lbars yo‘q. Turon yo‘lbarsi 200 kg li yirtqich bo‘lib, Amudaryodan "
             "suzib o‘tgan. Ov, to‘qaylarning kesilishi va Chor Rossiyasi qo‘shinlari ovi tufayli qirildi: oxirgi marta "
             "1957-yilda ko‘rilgan, 1970-yilda qirilib ketgan deb tan olingan.",
             30, "1970-yilda Turon yo‘lbarsi qirilib ketgan deya tan olingan",
             figs=["p024-yolbars", "p029-turon-yolbarsi", "p030-xarita"]),
        card("Yo‘lbars — san’atda",
             "Yo‘lbars kuch-qudrat va jasorat timsoli sifatida adabiyot, gilamdo‘zlik, me’morchilikda tasvirlangan. "
             "Samarqanddagi Sherdor madrasasida naqshinkor yo‘lbars tasvirini ko‘rish mumkin.",
             30, "Sherdor madrasasida ham naqshinkor bezaklar", fig="p030-sherdor-naqshi"),
    ],
    examples=[
        ex("Olmosh nimani almashtiradi?",
           "«Xitoy hukumati islohot o‘tkazdi. Ammo ularning foydasidan ziyoni ko‘proq bo‘ldi.» «ularning» nimani "
           "almashtirgan?",
           ["Oldingi gapda islohotlar haqida gap boradi.", "«ularning» — islohotlarning."],
           "islohotlarni", 27, "Ammo ularning foydasidan ziyoni ko‘proq bo‘ladi"),
    ],
    qs=[
        ch("Olmoshlar nimalarga ishora qiladi?",
           ["so‘z, so‘z birikmasi, gap va matnlarga", "faqat shaxslarga", "faqat narsalarga", "faqat harakatga"],
           ["Olmoshlar so‘z, birikma, gap va matnlarga ishora qiladi."],
           26, "Olmoshlar so‘z, so‘z birikmasi, gaplar va matnlarga ishora qiladi"),
        ch("«Salimning sochlari sariq, ko‘zlari ko‘k. U hecham o‘zbekka o‘xshamaydi.» «U» kimning o‘rnida?",
           ["Salim", "o‘zbek", "so‘zlovchi", "tinglovchi"],
           ["u olmoshi Salim o‘rnida qo‘llangan."],
           26, "u olmoshi Salim o‘rnida"),
        ch("«Asrora sahnaga chiqmadi. Bu Lola opaning jahlini chiqardi.» «Bu» nimaga ishora qiladi?",
           ["butun bir gapga", "Asroraga", "sahnaga", "Lola opaga"],
           ["bu olmoshi butun bir gapga ishora qilmoqda."],
           26, "bu olmoshi butun bir gapga ishora"),
        ch("Olmoshlarning qo‘llanishi nimaga xizmat qiladi?",
           ["nutqiy qisqalik, ravonlik, o‘rinsiz takrorning oldini olish", "gapni uzaytirish",
            "so‘zlarni takrorlash", "ma’noni noaniq qilish"],
           ["Olmosh nutqni qisqa, ravon qiladi, o‘rinsiz takrorning oldini oladi."],
           26, "nutqiy qisqalikka, ravonlikka va o‘rinsiz takrorlarning oldini olishga"),
        ch("Chumchuq va kalamushlarni qirishni kim taklif qilgan edi?",
           ["biolog Chjou Szyan", "dehqonlar", "chet el olimlari", "maktab o‘quvchilari"],
           ["Dastur hammuallifi — biolog Chjou Szyan."],
           27, "biolog Chjou Szyan edi"),
        ch("Chumchuqlarni qirishdan maqsad nima edi?",
           ["bug‘doyni asrab qolish", "chigirtkalarni ko‘paytirish", "qushlarni sotish", "o‘rmonni tozalash"],
           ["Millionlab odamni to‘ydiradigan bug‘doyni asrash ko‘zda tutilgan."],
           27, "millionlab odamlarni to‘ydirsa bo‘ladigan bug‘doyni asrab qolish"),
        ch("Yo‘lbars qaysi qit’a hayvoni?",
           ["Osiyo", "Afrika", "Amerika", "Avstraliya"],
           ["Yo‘lbars Osiyo qit’asi hayvonidir; Afrikada yo‘lbars yo‘q."],
           29, "Yo‘lbars Osiyo qit‘asi hayvonidir"),
        ch("Turon yo‘lbarsi qaysi yili qirilib ketgan deb tan olingan?",
           ["1970-yilda", "1906-yilda", "1957-yilda", "1883-yilda"],
           ["1970-yilda qirilib ketgan deya tan olingan."],
           30, "1970-yilda Turon yo‘lbarsi qirilib ketgan deya tan olingan"),
        ch("Turon yo‘lbarsining vazni qancha bo‘lgan?",
           ["200 kilogramm", "50 kilogramm", "500 kilogramm", "1 tonna"],
           ["Turon yo‘lbarsi 200 kilogramm vaznli yirtqich."],
           29, "Turon yo‘lbarsi 200 kilogramm vaznli yirik yirtqich"),
        ch("Chumchuqlarni qirishning oqibati qanday bo‘ldi?",
           ["tabiat muvozanati buzilib, ocharchilik boshlandi", "hosil ikki barobar oshdi",
            "chigirtkalar yo‘qoldi", "hech narsa o‘zgarmadi"],
           ["Erta quvonish va ocharchilik."],
           25, "Erta quvonish va ocharchilik"),
    ],
)

# 5 ─ Belgilash olmoshlari
lesson(
    "Belgilash olmoshlari",
    figures=[qizil_kitob, ari, ekologiya1, ekologiya2, izlar, tangalar, paxta],
    cards=[
        rule("Belgilash olmoshlari",
             "Shaxs-narsalarning qancha qismi haqida gap ketayotganini **belgilash olmoshlari** bildiradi. "
             "**Hamma, barcha, bari, jamiki, butun, yalpi** — jamni; **ba’zi, ayrim** — qismni ifodalaydi: Bu "
             "xatlarning hammasi sizga kelgan. — Bu xatlarning ba’zilari sizga kelgan.",
             28, "Hamma, barcha, bari, jamiki, butun, yalpi", fig="p028-qizil-kitob"),
        rule("Har bilan yasalganlar",
             "**Har, har bir, har kim, har nima, har qanday, har qaysi, har qancha** ham jamni bildiradi, biroq har bir "
             "uzvni ta’kidlab, **to‘pdan ajratib** ifodalaydi: She’rni har biringizdan so‘rayman. Ular **har** so‘ziga "
             "so‘roq so‘z, **bir** soni yoki **narsa** so‘zini qo‘shib hosil qilinadi.",
             28, "har bir uzvni ta‘kidlab, to‘pdan ajratib ifodalaydi"),
        card("Muammo-yechim matni",
             "Kirish — muammo bayoni; asosiy qism — takliflar va ularning natijasi (har biri yangi xatboshidan); "
             "yakun — shaxsiy fikrlar umumlashmasi. Xulosani boshlash uchun: umuman, xulosa qilib aytganda, "
             "umumlashtirganda.",
             34, "unda muammoning bayoni beriladi",
             figs=["p032-ekologik-muammolar", "p033-ekologik-muammolar", "p034-uglerod-izi", "p031-ari"]),
        card("«Aqcha»mi, «oqcha»?",
             "O‘tmishda pul birligi **aqcha** deyilgan, u kumushdan zarb qilingan. Kumush oq bo‘lgani uchun nom "
             "«oq» + «-cha»dan hosil bo‘lgan. **Chanoq** asli **idish** degani: paxta chanog‘i, miya chanog‘i "
             "(Eshqobil Shukur).",
             35, "kumushning rangi oq bo‘lganligi uchun", figs=["p035-tangalar", "p035-paxta-chanogi"]),
    ],
    examples=[
        ex("Jam va qism",
           "«Bu xatlarning hammasi sizga kelgan» gapidagi olmoshni qism ma’nosidagisiga almashtiring.",
           ["hamma — jamni bildiradi.", "Qism uchun ba’zi, ayrim olmoshlari ishlatiladi."],
           "Bu xatlarning ba’zilari sizga kelgan.", 28, "Bu xatlarning ba‘zilari sizga kelgan"),
    ],
    qs=[
        ch("Qaysi olmosh jamni bildiradi?",
           ["barcha", "ba’zi", "ayrim", "kim"],
           ["hamma, barcha, bari, jamiki, butun, yalpi — jamni bildiradi."],
           28, "Hamma, barcha, bari, jamiki, butun, yalpi"),
        ch("Qaysi olmosh qismni bildiradi?",
           ["ayrim", "hamma", "butun", "jamiki"],
           ["ba’zi, ayrim — qismni bildiradi."],
           28, "ba‘zi, ayrim olmoshlari esa qismni ifodalash uchun qo‘llanadi"),
        ch("«She’rni har biringizdan so‘rayman.» «har bir» qanday ma’no beradi?",
           ["jamni to‘pdan ajratib ifodalaydi", "qismni bildiradi", "so‘roqni bildiradi", "inkorni bildiradi"],
           ["har bir — jam, lekin har bir uzv alohida ta’kidlanadi."],
           28, "She‘rni har biringizdan so‘rayman"),
        ch("«har qanday» olmoshi qanday hosil qilingan?",
           ["har + so‘roq so‘z", "har + bir soni", "har + narsa so‘zi", "hamma + qanday"],
           ["qanday — so‘roq so‘z: har + qanday."],
           28, "1) so‘roq so‘zlarni; 2) bir sonini"),
        ch("Belgilash olmoshlari nimani ifodalash uchun ishlatiladi?",
           ["shaxs-narsalarning qancha qismi haqida gap ketayotganini", "so‘roqni", "shaxsni", "harakatni"],
           ["Belgilash olmoshi — jam yoki qism."],
           28, "Shaxs-narsalarning qancha qismi haqida gap ketayotganini"),
        ch("Gapni to‘ldiring: «1958-yil mart–aprel oylarida ... Xitoy bo‘ylab qariyb 2 milliard chumchuq yo‘q qilinadi.»",
           ["butun", "ba’zi", "ayrim", "kim"],
           ["butun Xitoy bo‘ylab — jam ma’nosi."],
           28, "Xitoy bo‘ylab qariyb 2 milliard chumchuq"),
        ch("Muammo-yechim matnining kirish qismida nima beriladi?",
           ["muammoning bayoni", "takliflar va natijalar", "shaxsiy xulosalar", "foydalanilgan adabiyotlar"],
           ["Kirish qismida muammoning bayoni beriladi."],
           34, "unda muammoning bayoni beriladi"),
        ch("Xulosani boshlash uchun qaysi jumla mos?",
           ["xulosa qilib aytganda", "dastlab", "shu sababdan", "usullardan biri shuki"],
           ["Xulosa uchun: umuman, xulosa qilib aytganda, umumlashtirganda."],
           34, "xulosa qilib aytganda, umumlashtirganda"),
        ch("«Aqcha» pul birligi nomi qanday hosil bo‘lgan?",
           ["«oq» so‘ziga «-cha» qo‘shilib — kumush oq bo‘lgani uchun", "«aqcha» — arabcha so‘z",
            "«aqil» so‘zidan", "«och» so‘zidan"],
           ["Kumush rangi oq bo‘lgani uchun «oq» + «-cha»."],
           35, "kumushning rangi oq bo‘lganligi uchun"),
        ch("«Chanoq» so‘zining asl ma’nosi qaysi?",
           ["idish", "paxta", "miya", "daraxt"],
           ["Qadimda mollar sug‘oriladigan idish chanoq deyilgan."],
           35, "Qadimda otlar va mollar sug‘oriladigan idishni"),
    ],
)

sys.exit(finish())
