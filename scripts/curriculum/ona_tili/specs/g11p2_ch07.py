"""11-sinf, 2-qism. Yillik takrorlash va suxandonlik."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g11-p2", 7, "Yillik takrorlash va suxandonlik",
      "grade11/g11p2-ch07-takror-suxandon.json", first=18)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Sa’diy hikoyatida fazilat va kamchilik",
    ("Timsol va xulosa", "Gul fazilatni, tikan kamchilikni eslatadi. Hikoyatdagi yakuniy qiyosni tushunish uchun avval suhbatdagi e’tirozni toping.", 91, "tikan birla gul"),
    ("Yil takrori", "Bir kamchilik va ko‘p fazilat haqidagi misralarni nasrga aylantiring. Hikmatni ko‘chirma gap shaklida yozing. Tinish belgilarini asoslang.", 91, "Birgina aybini ko‘rib"),
    ("Punktuatsiya", "«Oqil dedi» bilan «Yaxshilikni ol!»ni bog‘lang.", ["Muallif gapidan so‘ng ikki nuqta qo‘ying.","Undovni aynan nutq ichida saqlang."], "Oqil dedi: «Yaxshilikni ol!»", 92, "Berilgan tinish belgili"),
    [
        ("Suhbatdosh qaysi xatoni tanqid qildi?", ["faqat aybni ko‘rishni","ilm olishni","she’r o‘qishni"], "Fazilatlar e’tiborsiz qolgan.", 91, "Birgina aybini ko‘rib"),
        ("Fazilatga qiyoslangan o‘simlik timsolini yozing.", "gul", "Gulni tanlash tavsiya qilingan.", 91, "tikan birla gul"),
        ("Tikan nimani bildiradi?", ["kamchilik","quvonch","vaqt"], "Gul bilan qarshilantirilgan.", 91, "tikan birla gul"),
        ("Muallif gapidan keyingi belgi qaysi?", ["ikki nuqta","nuqta","qavs"], "Keyin aynan nutq keltirilgan.", 92, "Berilgan tinish belgili"),
        ("«Yaxshilikni ol!» maqsadiga ko‘ra qanday gap?", ["buyruq","so‘roq","darak"], "Ol fe’li undashni bildiradi.", 92, "Berilgan tinish belgili")
    ])

practice(
    "Suxandon mashqi. Hayotda sobitqadam bo‘laman",
    ("Hikoyadan nutqqa", "Timsolni hayotiy xulosaga bog‘lang. Burgutning behuda tortishuvga kuch sarflamay balandlashishi maqsaddan chalg‘imaslikka misol bo‘la oladi.", 93, "Burgut balandlagani"),
    ("Yakuniy chiqish", "«Hayotda sobitqadam bo‘laman» mavzusida qisqa nutq yozing. Bir hikmat, bitta shaxsiy reja va amaliy qadam keltiring. Pauza va urg‘ularni belgilab, ovoz chiqarib o‘qing.", 93, "O‘zingizni suxandon sifatida"),
    ("Hikmatni qo‘llash", "Yillar tez o‘tishi haqidagi fikrni rejaga bog‘lang.", ["Vaqt haqidagi xulosani ayting.","Bugundan boshlanadigan ishni belgilang."], "Yillar tez o‘tadi. Shuning uchun bugundan har kuni o‘n sahifa o‘qiyman.", 93, "Daqiqalar, kunlar sekin"),
    [
        ("Burgut nimaga kuch sarflamaydi?", ["qarg‘a bilan kurashishga","parvozga","balandlashishga"], "U yo‘lida davom etadi.", 93, "Burgut balandlagani"),
        ("Sobitqadamga yaqin so‘zni tanlang.", ["qat’iyatli","beqaror","loqayd"], "Qarorida mustahkam turish nazarda tutiladi.", 93, "O‘zingizni suxandon sifatida"),
        ("Hikmatda nimalar tez o‘tadi?", "yillar", "Kun va yillar qiyoslanadi.", 93, "Daqiqalar, kunlar sekin"),
        ("Nutqdagi to‘xtamni bir so‘z bilan yozing.", "pauza", "Mazmuniy qismlar ajratiladi.", 93, "O‘zingizni suxandon sifatida"),
        ("Aniq qadamni toping.", ["Har kuni o‘n sahifa o‘qiyman","Qachondir boshlayman","Ko‘ramiz"], "Vaqt va miqdor belgilangan.", 93, "Daqiqalar, kunlar sekin")
    ])

sys.exit(finish())
