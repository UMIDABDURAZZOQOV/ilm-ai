"""Ona tili 7-sinf, 10-mavzu: Bobomning pensiyasi (PDF 94–103)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 10, "Bobomning pensiyasi", "grade7/g7-ch10-pensiya.json", first=18)

D = "ona-tili-7/"
qarindoshlar = pic(D + "p094-qarindoshlar.webp", 94, "66,321,552,645", raw=True)
byudjet = pic(D + "p097-oila-byudjeti.webp", 97, "24,368,513,761", raw=True)
bobo_buvi = pic(D + "p098-bobo-buvi.webp", 98, "110,206,508,468", raw=True)
xizmatlar = pic(D + "p102-xizmatlar.webp", 102, "147,311,491,524", raw=True)
ota_bola = pic(D + "p103-ota-bola.webp", 103, "42,174,238,384", raw=True)
navoiy = pic(D + "p103-navoiy.webp", 103, "301,454,519,751", raw=True)

# 18 ─ Qarindoshlik so‘zlari va otlarning lug‘aviy shakllari
lesson(
    "Qarindoshlik so‘zlari va otlarning lug‘aviy shakllari",
    figures=[qarindoshlar, byudjet, ota_bola],
    cards=[
        rule("Kichraytirish va erkalash shakllari",
             "Otlarning **-cha, -choq, -chak** qo‘shimchalarini olgan shakli — **kichraytirish** shakli; **-gina "
             "(-kina, -qina), -jon, -xon, -oy** qo‘shimchalarini olgan shakli — **erkalash** shakli. -gina erkalashdan "
             "tashqari **achinish** ma’nosini ham beradi: Bolaginam, keldingmi?",
             96, "Otlarning -cha, -choq, -chak kabi qo‘shimchalarni olgan shakli kichraytirish shakli"),
        rule("-gina yuklamasi va -gina qo‘shimchasi",
             "-gina **ayiruv-chegaralov yuklamasi** erkalash qo‘shimchasidan farq qiladi: 1) «faqat» so‘zi bilan "
             "almasha oladi; 2) egalik qo‘shimchasidan keyin keladi; 3) urg‘usiz bo‘ladi. Betobligimda "
             "bolam**gina** tepamda turdi (= faqat bolam).",
             96, "Betobligimda bolamgina tepamda turdi"),
        card("Qarindoshlik so‘zlari",
             "**farzand** — bir ota-onadan tug‘ilgan bola; **nevara (nabira)** — o‘g‘il yoki qizning farzandi; "
             "**evara** — nevaraning bolasi; **chevara** — evaraning farzandi; **shajara** — urug‘ vakillari va "
             "qarindoshlik darajasini ko‘rsatuvchi ro‘yxat; **oila** — er-xotin, bola-chaqalari va yaqin "
             "tug‘ishganlaridan iborat birga yashovchilar.",
             95, "Evaraning farzandi", figs=["p094-qarindoshlar", "p097-oila-byudjeti"]),
        card("Xesh-aqrabo",
             "**Xesh-aqrabo** — juft so‘z: **xesh** forscha, «qavm-qarindosh, yaqinlar»; **aqrabo** arabcha, "
             "«yaqinlar, yor-birodarlar». Imlo: qarindosh-urug‘, amakivachcha, xola, evara; -u/-yu yuklamasi "
             "chiziqcha bilan yoziladi: ota-yu ona, tog‘a-yu jiyan.",
             95, "xesh forsiy so‘z bo‘lib"),
        card("«Pand» va «mujmal»",
             "«Pand» so‘zining tub ildizi «yolg‘on, aldov»: **pand berib ketibdi** — aldab ketibdi; ikkinchi "
             "ma’nosi — dakki berish. «Mujmal» bugun «tushunarsiz, tayinsiz» ma’nosida, lekin tub ma’nosi — «qisqa, "
             "lo‘nda»; Alisher Navoiy asarlarida ham shunday (Eshqobil Shukur).",
             103, "aldab ketibdi", fig="p103-ota-bola"),
    ],
    examples=[
        ex("-lar qo‘shimchasining ma’nosi",
           "«Dadam bir juft chiroyli to‘tiqush olib keldilar.» Bu gapda -lar qanday ma’no bildiradi?",
           ["Dadam — bitta shaxs.", "Demak, -lar ko‘plikni emas, hurmatni bildiradi."],
           "hurmat ma’nosi", 96, "dadam bir juft chiroyli to‘tiqush olib keldilar"),
        ex("Erkalash shaklini topamiz",
           "«Voy, tentakkinam.» So‘zida qanday shakl yasovchi qo‘shimcha bor?",
           ["tentak + kina + m.", "-kina (-gina) — erkalash qo‘shimchasi."],
           "erkalash shakli (-kina)", 96, "Voy, tentakkinam"),
    ],
    qs=[
        ch("Qaysi qo‘shimcha otning kichraytirish shaklini yasaydi?",
           ["-choq", "-jon", "-xon", "-oy"],
           ["-cha, -choq, -chak — kichraytirish."],
           96, "-cha, -choq, -chak kabi qo‘shimchalarni olgan shakli kichraytirish shakli"),
        ch("Qaysi qo‘shimcha erkalash shaklini yasaydi?",
           ["-jon", "-cha", "-chak", "-choq"],
           ["-gina, -jon, -xon, -oy — erkalash."],
           96, "-jon, -xon, -oy kabi qo‘shimchalarni olgan shakli esa erkalash shakli"),
        ch("«Bolaginam, onaginang o‘rgilsin, keldingmi?» -gina erkalashdan tashqari qanday ma’no beradi?",
           ["achinish", "kichraytirish", "ko‘plik", "hurmat"],
           ["-gina achinish ma’nosi uchun ham xizmat qiladi."],
           96, "achinish ma‘nosi uchun ham xizmat qiladi"),
        ch("«Betobligimda bolamgina tepamda turdi.» -gina bu yerda nima?",
           ["ayiruv-chegaralov yuklamasi", "erkalash qo‘shimchasi", "kichraytirish qo‘shimchasi",
            "egalik qo‘shimchasi"],
           ["«faqat bolam» — yuklama."],
           96, "Betobligimda bolamgina tepamda turdi"),
        ch("-gina yuklamasini qaysi so‘z bilan almashtirish mumkin?",
           ["faqat", "hatto", "xuddi", "axir"],
           ["-gina yuklamasi «faqat» so‘zi bilan almasha oladi."],
           96, "faqat so‘zi bilan almasha olishi"),
        ch("«Nevara» kimga aytiladi?",
           ["o‘g‘il yoki qizning farzandiga (bobo-buviga nisbatan)", "nevaraning bolasiga",
            "evaraning farzandiga", "akaning xotiniga"],
           ["Nevara — o‘g‘il yoki qizning farzandi."],
           95, "O‘g‘il yoki qizning farzandi (bobo va buviga nisbatan)"),
        ch("«Evara» kimga aytiladi?",
           ["nevaraning bolasiga", "o‘g‘ilning farzandiga", "evaraning farzandiga", "xolaning qiziga"],
           ["Evara — nevaraning bolasi."],
           95, "Nevaraning bolasi (bobo va buviga nisbatan)"),
        ch("Qaysi biri to‘g‘ri yozilgan?",
           ["ota-yu ona", "otayu-ona", "ota yu ona", "otayuona"],
           ["-yu yuklamasi chiziqcha bilan yoziladi."],
           95, "otayu ona/ota-yu ona"),
        ch("«Xesh» so‘zi qaysi tildan olingan?",
           ["fors tilidan", "arab tilidan", "rus tilidan", "turk tilidan"],
           ["xesh — forsiy so‘z; aqrabo — arabcha."],
           95, "xesh forsiy so‘z bo‘lib"),
        ch("«Mujmal» so‘zining tub ma’nosi qaysi?",
           ["qisqa, lo‘nda", "tushunarsiz, tayinsiz", "aldov", "katta, uzun"],
           ["Bu so‘zning tub ildizi qisqa, lo‘nda ma’nolarida keladi."],
           103, "Alisher Navoiy asarlarida ham"),
    ],
)

# 19 ─ Ravishlar
lesson(
    "Ravishlar",
    figures=[bobo_buvi, xizmatlar, navoiy],
    cards=[
        rule("Ravish",
             "Harakat-holatning bajarilish **tarzi, payti, o‘rni, daraja-miqdori** kabi belgilarini bildiruvchi "
             "so‘zlar **ravishlar** deyiladi. Tuzilishiga ko‘ra: **sodda** (hamisha, doimo, ko‘p, oz), **qo‘shma** "
             "(bir talay, shu vaqt, biroz, har doim), **juft** (erta-kech, eson-omon, nari-beri), **takror** (oz-oz, "
             "tez-tez, sekin-sekin, ustma-ust).",
             99, "ularni ravishlar deymiz"),
        rule("Ravishning ma’no turlari",
             "**Holat**: jim, zo‘rg‘a, yayov. **Payt**: hamon, endi, kecha-kunduz. **O‘rin**: ichkarida, tashqarida, "
             "olg‘a. **Miqdor-daraja**: oz, picha, ancha. **Maqsad-sabab**: qasddan, ataylab, jo‘rttaga.",
             101, "Holat jim Payt hamon O‘rin ichkarida Miqdor-daraja oz Maqsad-sabab qasddan"),
        card("Ravish yasovchi qo‘shimchalar",
             "-cha, -lab, -larcha, -ona, -an, -chasiga qo‘shimchalari bilan ravish yasaladi: **yil**lab, "
             "**hafta**lab, **do‘st**ona, **ota**larcha, **taxmin**an, **vijdon**an, **ochiq**chasiga.",
             99, "-lab -larcha -ona -an -chasiga"),
        card("Keksalarning «maoshi»",
             "Yodgorning bobosi avtomobil zavodida muhandis, buvisi o‘qituvchi bo‘lgan. Ular yoshlikda o‘z vaqtida "
             "soliq to‘lab borgan — shu hisobdan pensiya jamg‘armasi shakllangan. Bobo 60, buvi 55 yoshda pensiyaga "
             "chiqqan; bobo 35 yil davomida 252 million so‘m soliq to‘lagan. Mehnat faoliyati qancha uzoq bo‘lsa, "
             "pensiya ham shuncha ko‘p bo‘ladi.",
             98, "Yodgorning bobosi 60 yoshda, buvisi esa 55 yoshda ishdan bo‘shab",
             figs=["p098-bobo-buvi", "p102-xizmatlar"]),
        card("«Mujmal» Navoiy asarida",
             "Alisher Navoiyning «Sab’ayi sayyor» dostonida «mujmal» so‘zi «qisqa» ma’nosida: «Dostonlarki aytdim "
             "mujmal, Manga yo‘q hech anda bahs-u jadal».",
             103, "Dostonlarki aytdim mujmal", fig="p103-navoiy"),
    ],
    examples=[
        ex("Ravishning ma’nosini aniqlaymiz",
           "«qasddan» ravishi harakatning qaysi belgisini bildiradi?",
           ["«Nima maqsadda?» so‘rog‘iga javob beradi.", "Darslik jadvalida maqsad-sabab ustunida."],
           "maqsad-sabab ravishi", 101, "Maqsad-sabab qasddan"),
        ex("Ravish yasaymiz",
           "«do‘st» so‘ziga qaysi qo‘shimcha qo‘shilib ravish yasaladi?",
           ["Qo‘shimchalar: -cha, -lab, -larcha, -ona, -an, -chasiga.", "do‘st + ona = do‘stona."],
           "do‘stona", 99, "-cha yil fidoyi vijdon ota hafta do‘st"),
    ],
    qs=[
        ch("Ravishlar nimani bildiradi?",
           ["harakat-holatning tarzi, payti, o‘rni, miqdorini", "predmetning nomini", "predmetning belgisini",
            "predmetning sonini"],
           ["Ravish — harakat belgisini bildiruvchi so‘z."],
           99, "ularni ravishlar deymiz"),
        ch("«erta-kech» tuzilishiga ko‘ra qaysi ravish?",
           ["juft", "takror", "qo‘shma", "sodda"],
           ["Ikki ma’noli so‘z juftlashgan — juft ravish."],
           99, "juft: erta-kech, eson-omon"),
        ch("«tez-tez» tuzilishiga ko‘ra qaysi ravish?",
           ["takror", "juft", "qo‘shma", "sodda"],
           ["Bir so‘z takrorlangan — takror ravish."],
           99, "takror: oz-oz, tez-tez, sekin-sekin"),
        ch("«har doim» tuzilishiga ko‘ra qaysi ravish?",
           ["qo‘shma", "sodda", "juft", "takror"],
           ["Ikki so‘zdan tuzilgan, ajratib yoziladi — qo‘shma."],
           99, "qo‘shma: bir talay, shu vaqt, biroz, har doim"),
        ch("«ichkarida» qaysi ma’noli ravish?",
           ["o‘rin", "payt", "holat", "miqdor-daraja"],
           ["Darslik jadvalida o‘rin ravishi."],
           101, "O‘rin ichkarida Miqdor-daraja oz"),
        ch("«hamon» qaysi ma’noli ravish?",
           ["payt", "o‘rin", "holat", "maqsad-sabab"],
           ["Darslik jadvalida payt ravishi."],
           101, "Payt hamon O‘rin ichkarida"),
        ch("«jim» qaysi ma’noli ravish?",
           ["holat", "payt", "o‘rin", "miqdor-daraja"],
           ["Darslik jadvalida holat ravishi."],
           101, "Holat jim Payt hamon"),
        txt("«yil» so‘ziga -lab qo‘shib ravish yasang.",
            "yillab", ["yil + lab = yillab."],
            99, "-cha yil fidoyi vijdon ota hafta"),
        ch("Matnga ko‘ra Yodgorning bobosi necha yoshda pensiyaga chiqqan?",
           ["60 yoshda", "55 yoshda", "65 yoshda", "50 yoshda"],
           ["Bobo 60 yoshda, buvi 55 yoshda."],
           98, "Yodgorning bobosi 60 yoshda"),
        ch("Pensiya miqdori nimaga bog‘liq?",
           ["mehnat faoliyati qancha uzoq bo‘lsa, shuncha ko‘p bo‘ladi", "yoshga bog‘liq emas",
            "faqat ota-onaga bog‘liq", "hammaga bir xil"],
           ["Mehnat faoliyati qanchalik uzoq bo‘lsa, pensiya miqdori ham ko‘p bo‘ladi."],
           98, "Kishining mehnat faoliyati qanchalik uzoq bo‘lsa"),
    ],
)

sys.exit(finish())
