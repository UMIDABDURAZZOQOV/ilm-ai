"""Ona tili 1-sinf, 1-qism, 22–26-mavzular: Bo‘g‘in va bo‘g‘in ko‘chirish (PDF 59–70)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p1", 3, "Bo‘g‘in", "grade1/g1p1-ch03-bogin.json", first=7)

# 7 ─ Bo‘g‘in; ochiq va yopiq bo‘g‘in
lesson(
    "Bo‘g‘in. Ochiq va yopiq bo‘g‘in",
    cards=[
        rule("Bo‘g‘in",
             "Bo‘g‘inni **faqat unlilar** hosil qiladi. So‘zda **nechta unli** bo‘lsa, shuncha **bo‘g‘in**: "
             "*o-na*, *ki-to-bi-miz*, *mak-ta-bi-miz-ga*.",
             60, "So‘zning tarkibida nechta unli bo‘lsa, u shuncha bo‘g‘inga ajraladi"),
        rule("Ochiq bo‘g‘in",
             "**Unli** bilan tugaydi: *ta-la-ba*, *ki-*tob.",
             61, "Unli tovush bilan tugagan bo‘g‘in"),
        rule("Yopiq bo‘g‘in",
             "**Undosh** bilan tugaydi: *meh-nat-se-var* — *meh*, *nat*, *var*.",
             61, "Undosh tovush bilan tugagan bo‘g‘in"),
    ],
    examples=[
        ex("Bo‘g‘inlarni sanash",
           "«bolalar» so‘zida nechta bo‘g‘in bor?",
           ["Unlilar: o, a, a — uchta.", "bo-la-lar."],
           "3 ta", 60, "So‘zning tarkibida nechta unli bo‘lsa, u shuncha bo‘g‘inga ajraladi"),
    ],
    qs=[
        ch("Bo‘g‘inni qaysi tovushlar hosil qiladi?",
           ["unlilar", "undoshlar", "ng", "tutuq belgisi"],
           ["Faqat unlilar."],
           60, "Unli tovushlargina bo‘g‘in hosil qiladi"),
        ch("«ona» so‘zida nechta bo‘g‘in bor?",
           ["2 ta", "1 ta", "3 ta", "4 ta"],
           ["o-na."],
           60, "So‘zning tarkibida nechta unli bo‘lsa, u shuncha bo‘g‘inga ajraladi"),
        ch("«kitobimiz» so‘zi qanday bo‘g‘inlarga ajraladi?",
           ["ki-to-bi-miz", "kit-ob-im-iz", "ki-tob-i-miz", "kito-bimiz"],
           ["4 ta unli — 4 bo‘g‘in."],
           60, "So‘zning tarkibida nechta unli bo‘lsa, u shuncha bo‘g‘inga ajraladi"),
        ch("Ochiq bo‘g‘in nima bilan tugaydi?",
           ["unli bilan", "undosh bilan", "tutuq bilan", "chiziqcha bilan"],
           ["Unli."],
           61, "Unli tovush bilan tugagan bo‘g‘in"),
        ch("Yopiq bo‘g‘in nima bilan tugaydi?",
           ["undosh bilan", "unli bilan", "nuqta bilan", "vergul bilan"],
           ["Undosh."],
           61, "Undosh tovush bilan tugagan bo‘g‘in"),
        ch("Qaysi bo‘g‘in ochiq?",
           ["ta", "nat", "meh", "var"],
           ["ta — unli bilan tugaydi."],
           61, "Unli tovush bilan tugagan bo‘g‘in"),
    ],
)

# 8 ─ Bo‘g‘in ko‘chirish
lesson(
    "Bo‘g‘in ko‘chirish qoidalari",
    cards=[
        rule("Chiziqcha bilan",
             "Satrga so‘z sig‘masa, bo‘g‘in **chiziqcha (-)** qo‘yib keyingi satrga ko‘chiriladi.",
             65, "Bo‘g‘in satr oxiriga chiziqcha qo‘yib ko‘chiriladi"),
        rule("Bitta unli qolmaydi",
             "So‘zdagi **bitta unli harf** satrda yolg‘iz **qoldirilmaydi** va yolg‘iz ko‘chirilmaydi.",
             66, "so‘zdagi bitta unli harf satrda qoldirilmaydi"),
        rule("ch, sh, ng ajratilmaydi",
             "Bir tovushni bildiruvchi **ch, sh, ng** ko‘chirishda **ajratilmaydi**: *de-ngiz, ko‘-ngil, ish-chan*.",
             67, "bo‘g‘inga ko‘chirilganda bir-biridan ajratilmaydi"),
        rule("Tutuq va qo‘sh undosh",
             "Tutuq belgisi **birinchi bo‘g‘inda** qoladi: *ma’-no, san’-at*. Ketma-ket ikki **bir xil undosh** "
             "ajratiladi: *kat-ta, mil-lat, ham-ma*.",
             68, "tutuq belgisi birinchi bo‘g‘inda qoladi"),
    ],
    examples=[
        ex("Ko‘chirish",
           "«katta» so‘zini satrdan satrga qanday ko‘chiramiz?",
           ["Ikki t ketma-ket.", "Ular ajratiladi."],
           "kat-ta", 68, "kat-ta, var-rak, mil-lat, ham-ma"),
    ],
    qs=[
        ch("Bo‘g‘in ko‘chirilganda satr oxiriga nima qo‘yiladi?",
           ["chiziqcha (-)", "nuqta", "vergul", "so‘roq belgisi"],
           ["Chiziqcha."],
           65, "Bo‘g‘in satr oxiriga chiziqcha qo‘yib ko‘chiriladi"),
        ch("«ona» so‘zini «o-» va «na» qilib ko‘chirish mumkinmi?",
           ["yo‘q, bitta unli satrda qolmaydi", "ha", "faqat oxirida", "faqat boshida"],
           ["Bitta unli qoldirilmaydi."],
           66, "so‘zdagi bitta unli harf satrda qoldirilmaydi"),
        ch("«dengiz» qanday ko‘chiriladi?",
           ["de-ngiz", "den-giz", "deng-iz", "d-engiz"],
           ["ng ajratilmaydi."],
           67, "de-ngiz, ko‘-ngil, ish-chan"),
        ch("«ishchan» qanday ko‘chiriladi?",
           ["ish-chan", "is-hchan", "ishc-han", "i-shchan"],
           ["sh va ch ajratilmaydi."],
           67, "de-ngiz, ko‘-ngil, ish-chan"),
        ch("«san’at» qanday ko‘chiriladi?",
           ["san’-at", "san-’at", "sa-n’at", "s-an’at"],
           ["Tutuq birinchi bo‘g‘inda."],
           68, "tutuq belgisi birinchi bo‘g‘inda qoladi"),
        ch("«hamma» qanday ko‘chiriladi?",
           ["ham-ma", "hamm-a", "ha-mma", "h-amma"],
           ["Ikki m ajratiladi."],
           68, "kat-ta, var-rak, mil-lat, ham-ma"),
    ],
)

sys.exit(finish())
