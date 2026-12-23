"""Ona tili 9-sinf, 2-bo‘lim: Qo‘shma gaplar (PDF 17–25).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 2, "Qo‘shma gaplar", "grade9/g9-ch02-qoshma-gaplar.json", first=3)

# 3 ─ Sodda va qo‘shma gaplar
lesson(
    "Sodda va qo‘shma gaplar",
    cards=[
        rule("Sodda va qo‘shma gap",
             "**Bitta kesimlik belgisiga**, mazmun va ohang tugalligiga ega gap — **sodda gap**. **Ikki yoki undan "
             "ortiq sodda gapning** grammatik va mazmuniy munosabatidan tuzilgan, ohang tugalligiga ega butunlik — "
             "**qo‘shma gap**.",
             17, "Bitta kesimlik belgisiga, mazmuniy va ohang tugalligiga ega"),
        rule("Kesimlik — asosiy belgi",
             "Gap uchun muhim belgi — **kesimlik**. **Kesimning nechtaligi** gapni sodda yoki qo‘shma deb ajratishga "
             "asos bo‘ladi: «Men o‘quvchiman» — sodda; «Olim bo‘lsang, olam seniki» — qo‘shma.",
             17, "Gap uchun muhim belgi kesimlikdir"),
        card("Mutafakkir",
             "«Mutafakkir» so‘zining o‘zagi — **fikr**. Ammo har bir fikr yurita oladigan kishi mutafakkir emas: "
             "yuksak, teran fikr yuritib, el-yurtiga naf yetkazgan **siymolargina** shunday ataladi.",
             18, "siymolarnigina mutafakkir deyish mumkin"),
    ],
    examples=[
        ex("Kesimlarni sanaymiz",
           "«Olim bo‘lsang, olam seniki.» Gap sodda yoki qo‘shma?",
           ["1-kesim: bo‘lsang. 2-kesim: seniki.", "Ikki kesim — ikki sodda gap."],
           "qo‘shma gap", 17, "Olim bo‘lsang, olam seniki"),
        ex("Bitta kesim",
           "«Haqiqiy do‘stlarning sadoqati boshga ish tushganda bilinadi.»",
           ["Kesimlik belgisi faqat «bilinadi»da.", "«tushganda» — hol vazifasidagi shakl."],
           "sodda gap", 18, "Haqiqiy do‘stlarning sadoqati boshga ish tushganda bilinadi"),
    ],
    qs=[
        ch("Sodda gapda nechta kesimlik belgisi bo‘ladi?",
           ["bitta", "ikkita", "uchta", "kesim bo‘lmaydi"],
           ["Bitta."],
           17, "Bitta kesimlik belgisiga, mazmuniy va ohang tugalligiga ega"),
        ch("Qo‘shma gap nimadan tashkil topadi?",
           ["ikki yoki undan ortiq sodda gapdan", "bitta sodda gapdan", "so‘z birikmasidan", "undalmadan"],
           ["Ikki yoki undan ortiq sodda gapdan."],
           17, "ikki yoki undan ortiq sodda gapning o‘zaro grammatik"),
        ch("Gaplarni sodda va qo‘shmaga ajratishga nima asos bo‘ladi?",
           ["kesimning nechtaligi", "eganing borligi", "gapning uzunligi", "tinish belgisi"],
           ["Kesimlar soni."],
           17, "Kesimning nechtaligi gaplarni sodda va qo"),
        ch("«Men o‘quvchiman» qanday gap?",
           ["sodda gap", "qo‘shma gap", "so‘z-gap", "atov gap"],
           ["Bitta kesim — sodda."],
           17, "Men o‘quvchiman"),
        ch("«Olim bo‘lsang, olam seniki» qanday gap?",
           ["qo‘shma gap", "sodda gap", "so‘z-gap", "atov gap"],
           ["Ikki kesim — qo‘shma."],
           17, "Olim bo‘lsang, olam seniki"),
        ch("«G‘ayratlining yuragi qaynar, G‘ayratsizning yuragi o‘ynar.» Nechta sodda gapdan iborat?",
           ["ikkita", "bitta", "uchta", "to‘rtta"],
           ["Kesimlar: qaynar, o‘ynar."],
           18, "G‘ayratlining yuragi qaynar"),
        ch("«Sotiboldi ketdi.» qanday gap?",
           ["sodda gap", "qo‘shma gap", "atov gap", "undov gap"],
           ["Bitta kesim."],
           18, "Sotiboldi ketdi. Bemorning oldidan"),
        ch("«Har bir kitob xazina, lekin ular orasida bebaho xazinalar ham bor.» qanday gap?",
           ["qo‘shma gap", "sodda gap", "atov gap", "so‘z-gap"],
           ["Ikki kesim: xazina, bor; «lekin» bilan bog‘langan."],
           17, "Har bir kitob xazina, lekin ular orasida"),
        ch("«Mutafakkir» so‘zining o‘zagi nima?",
           ["fikr", "tafakkur", "mut", "kir"],
           ["O‘zagi — fikr."],
           18, "Mutafakkir so‘zining o‘zagi ham fikrdir"),
        ch("«Jaholat bilan g‘azab odamga ashaddiy dushmandir, bu ikkala dushman dastidan jon hamisha azob tortadi.» "
           "Kesimlar qaysi?",
           ["dushmandir, tortadi", "jaholat, g‘azab", "odamga, jon", "faqat tortadi"],
           ["Ikki kesim — qo‘shma gap."],
           18, "Jaholat bilan g‘azab odamga ashaddiy dushmandir"),
    ],
)

# 4 ─ Qo‘shma gap qismlari, bog‘lovchi vositalar va tasnifi
lesson(
    "Qo‘shma gap qismlari va bog‘lovchi vositalar",
    cards=[
        rule("Qo‘shma gap qismlari",
             "Qo‘shma gapni tashkil etgan sodda gaplar — **qo‘shma gap qismlari**. Ularni bog‘lovchi vositalar — "
             "**bog‘lovchi vositalar**.",
             19, "Qo‘shma gapni tashkil etgan sodda gaplar qo‘shma gap qismlari sanaladi"),
        rule("Bog‘lovchi vositalar",
             "1. **Bog‘lovchilar**: teng (va, hamda, ammo, lekin, biroq, yo, dam...dam) va ergashtiruvchi.\n"
             "2. **Bog‘lovchi vazifasidagi vositalar**: bo‘lsa, esa, deb; -u (-yu), -da, -ki yuklamalari; nisbiy "
             "so‘zlar; shuning uchun, shu sababli kabi ko‘makchili qurilmalar; shart mayli **-sa**.\n"
             "3. **Ohang**.",
             19, "Bog‘lovchi vazifasidagi vositalar: a) bo‘lsa, esa, deb"),
        rule("Qo‘shma gaplar tasnifi",
             "Bog‘lovchi vositasiga ko‘ra qo‘shma gaplar **uch guruh**: 1) **bog‘langan** (teng bog‘lovchilar); "
             "2) **ergashgan** (ergashtiruvchi vositalar); 3) **bog‘lovchisiz** (ohang).",
             21, "qo‘shma gaplar uch guruhga bo‘linadi"),
    ],
    examples=[
        ex("Vositani topamiz",
           "«Yaxshi fikr tiniq uslubni talab qiladi, uslub esa fikr libosidir.»",
           ["Ikki qism: «...talab qiladi» va «uslub ... libosidir».", "Bog‘lovchi vazifasida — «esa»."],
           "esa — bog‘lovchi vazifasidagi so‘z", 20, "uslub esa fikr libosidir"),
        ex("Faqat ohang",
           "«Kuz keldi, yig‘im-terim boshlandi.» Qismlar nima bilan bog‘langan?",
           ["Bog‘lovchi yo‘q.", "Qismlar ohang bilan bog‘langan — bog‘lovchisiz qo‘shma gap."],
           "ohang bilan", 21, "Kuz keldi, yig‘im-terim boshlandi"),
    ],
    qs=[
        ch("Qo‘shma gapni tashkil etgan sodda gaplar nima deyiladi?",
           ["qo‘shma gap qismlari", "gap bo‘laklari", "so‘z birikmalari", "kiritmalar"],
           ["Qo‘shma gap qismlari."],
           19, "Qo‘shma gapni tashkil etgan sodda gaplar qo‘shma gap qismlari sanaladi"),
        ch("Qaysi biri teng bog‘lovchi?",
           ["lekin", "chunki", "agar", "-sa"],
           ["«lekin» — teng (zidlov) bog‘lovchi."],
           19, "teng bog‘lovchilar (va, hamda, ammo, lekin, biroq"),
        ch("Qaysi yuklamalar bog‘lovchi vazifasida keladi?",
           ["-u (-yu), -da, -ki", "-mi, -chi", "-gina, -oq", "faqat -ku"],
           ["-u (-yu), -da, -ki."],
           19, "b) -u (-yu), -da, -ki yuklamalari"),
        ch("«Shuning uchun» qanday vosita?",
           ["ko‘makchili qurilma", "undov so‘z", "kiritma", "teng bog‘lovchi"],
           ["Ko‘makchili qurilma."],
           19, "shuning uchun, shu tufayli, shu sababli singari ko‘makchili qurilmalar"),
        ch("«Uslub esa fikr libosidir» qismida bog‘lovchi vazifasidagi so‘z qaysi?",
           ["esa", "uslub", "fikr", "libosidir"],
           ["«esa»."],
           20, "uslub esa fikr libosidir"),
        ch("«Haqiqiy olim o‘zining ilmi bilan maqtanmaydi, chunki u o‘zidan ham zo‘r olim borligini biladi.» "
           "Bog‘lovchi qaysi?",
           ["chunki", "bilan", "ham", "o‘zining"],
           ["«chunki» — ergashtiruvchi bog‘lovchi."],
           20, "maqtanmaydi, chunki u o‘zidan ham zo‘r"),
        ch("Bog‘lovchi vositalariga ko‘ra qo‘shma gaplar necha guruhga bo‘linadi?",
           ["uch", "ikki", "to‘rt", "besh"],
           ["Uch guruh."],
           21, "qo‘shma gaplar uch guruhga bo‘linadi"),
        ch("Qismlari teng bog‘lovchilar yordamida bog‘langan qo‘shma gap qaysi?",
           ["bog‘langan qo‘shma gap", "ergashgan qo‘shma gap", "bog‘lovchisiz qo‘shma gap", "sodda gap"],
           ["Bog‘langan qo‘shma gap."],
           23, "Qismlari teng bog‘lovchilar yordamida bog‘langan qo‘shma gaplar"),
        ch("Qismlari ergashtiruvchi bog‘lovchilar yordamida bog‘langan qo‘shma gap qaysi?",
           ["ergashgan qo‘shma gap", "bog‘langan qo‘shma gap", "bog‘lovchisiz qo‘shma gap", "atov gap"],
           ["Ergashgan qo‘shma gap."],
           23, "Qismlari ergashtiruvchi bog‘lovchilar yordamida"),
        ch("Qismlari faqat ohang yordamida bog‘langan qo‘shma gap qaysi?",
           ["bog‘lovchisiz qo‘shma gap", "bog‘langan qo‘shma gap", "ergashgan qo‘shma gap", "ko‘chirma gap"],
           ["Bog‘lovchisiz qo‘shma gap."],
           23, "Qismlari ohang yordamida bog‘langan qo‘shma gaplar"),
    ],
)

sys.exit(finish())
