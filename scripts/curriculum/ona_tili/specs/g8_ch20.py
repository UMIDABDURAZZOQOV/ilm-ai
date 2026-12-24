"""8-sinf, 1-qism. Ilmiy bayon va sintaktik tahlil."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 20, "Ilmiy bayon va sintaktik tahlil",
      "grade8/g8-ch20-bayon-tahlil.json", first=74)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Daraxt haqida ilmiy insho yozamiz",
    ("Dalil va atama", "Ilmiy inshoda tushuncha aniq nomlanadi. Fikrni kuzatish yoki tekshirish mumkin bo‘lgan dalil bilan asoslang.", 28, "ilmiy dalil va tushunchalardan"),
    ("Reja", "Daraxtning qismlarini sanang. Har bir qismning vazifasini izohlang. Xulosada qismlar qanday bog‘langanini ko‘rsating.", 29, "ilmiy insho uchun reja tuzing"),
    ("Badiiy ifodadan aniq bayonga", "«Ildiz chanqoq daraxtga suv tutadi» jumlasini ilmiy uslubga moslang.", ["Jonlantirishni toping. Suv tutish insonga xos harakatdir.","Ildizning vazifasini aniq fe’l bilan ayting."], "Ildiz tuproqdan suv shimadi.", 29, "ilmiy insho uchun reja tuzing"),
    [
        ("Qaysi jumla ilmiy inshoga mos?", ["Bargda fotosintez sodir bo‘ladi.","Barglar quyoshga kuldi.","Daraxt kuzni quchoqladi."], "Birinchi gapdagi jarayon atama bilan nomlangan.", 28, "ilmiy dalil va tushunchalardan"),
        ("«Bargda fotosintez sodir bo‘ladi» gapida jarayonni nomlagan atamani yozing.", "fotosintez", "Fotosintez biologiyaga oid atamadir.", 28, "ilmiy dalil va tushunchalardan"),
        ("«Ildizning vazifasi» bandiga qaysi ma’lumot kiradi?", ["Ildiz o‘simlikni tuproqqa biriktiradi.","Meva kuzda pishadi.","Gullar rang-barang bo‘ladi."], "Dalil bevosita ildizga tegishli bo‘lishi kerak.", 29, "ilmiy insho uchun reja tuzing"),
        ("Qaysi ifoda kuzatish natijasini aniq beradi?", ["Nihol bir haftada ikki santimetr o‘sdi.","Nihol rosa o‘sdi.","Nihol osmonga intildi."], "Muddat va o‘sish miqdori berilgan.", 28, "ilmiy dalil va tushunchalardan"),
        ("Ildiz, tana va barg haqida yozilgan inshoga qaysi sarlavha mos?", ["Daraxt qismlari va ularning vazifalari","Bog‘dagi bir kun","Mevalarning ta’mi"], "Sarlavha uchala bandni qamraydi.", 29, "ilmiy insho uchun reja tuzing")
    ])

practice(
    "Oqilona javob hikoyasida ega va kesim",
    ("Gapning asosini topish", "Avval gapda nima xabar qilinayotganini bildiruvchi kesimni toping. Kesimga kim yoki nima so‘rog‘ini berib egani aniqlang.", 78, "Egalarni aniqlang"),
    ("Sodda gap", "«Navoiy tilini ko‘rsatdi» gapida bitta grammatik asos bor. Tilini so‘zi nimani so‘rog‘iga javob bo‘lib, harakat obyektini bildiradi.", 77, "Shogirdlar o‘ylab-o‘ylab"),
    ("Harakat egasi", "«Shogirdlar javobni izladilar» gapining asosini ajrating.", ["Nima qildilar? Izladilar.","Kimlar izladilar? Shogirdlar."], "Shogirdlar izladilar.", 77, "Shogirdlar o‘ylab-o‘ylab"),
    [
        ("«Shogird siyohdonni ag‘dardi» gapida ega qaysi?", ["Shogird","siyohdonni","ag‘dardi"], "Kim ag‘dardi? Shogird.", 77, "Shogirdlar o‘ylab-o‘ylab"),
        ("«Navoiy tilini ko‘rsatdi» gapining kesimini yozing.", "ko‘rsatdi", "Nima qildi so‘rog‘iga ko‘rsatdi javob beradi.", 77, "Shogirdlar o‘ylab-o‘ylab"),
        ("«Shogirdlar sababini so‘radilar» gapida sababini qaysi bo‘lak?", ["To‘ldiruvchi","Ega","Kesim"], "Nimani so‘radilar? Sababini.", 77, "Shogirdlar o‘ylab-o‘ylab"),
        ("«Odamlar hukmdorni tushunmaydilar» gapining asosi qaysi?", ["Odamlar tushunmaydilar","Hukmdorni tushunmaydilar","Odamlar hukmdorni"], "Hukmdorni so‘zi harakatning obyektini bildiradi.", 78, "Egalarni aniqlang"),
        ("«Husayn qaytib ketdi» gapida nechta grammatik asos bor?", ["Bitta","Ikkita","Uchta"], "Qaytib ketdi birgalikda bitta kesim vazifasida kelgan.", 77, "Shogirdlar o‘ylab-o‘ylab")
    ])

practice(
    "Ulug‘bekning shogirdi va ikkinchi darajali bo‘laklar",
    ("Bog‘lanishga qarab ajratish", "Aniqlovchi otning belgisini yoki kimga qarashliligini, to‘ldiruvchi harakatning obyektini, hol esa harakatning vaqti, joyi yoki tarzini bildiradi.", 106, "matndan to‘ldiruvchilarni"),
    ("So‘roq berish", "«Ulug‘bekning shogirdi onasinikiga bordi» gapida kimning shogirdi va qayerga bordi so‘roqlari turli hokim so‘zlardan beriladi.", 105, "Ulug‘bek buni bilar"),
    ("Gapni kengaytirish", "«Ulug‘bek shogirdini ko‘rdi» gapiga payt holi va sifatlovchi qo‘shing.", ["Qachon ko‘rdi? Kecha.","Qanday shogirdini? Sevimli shogirdini."], "Kecha Ulug‘bek sevimli shogirdini ko‘rdi.", 105, "Ulug‘bek buni bilar"),
    [
        ("«Ulug‘bek buni bilar» gapida to‘ldiruvchini yozing.", "buni", "Nimani bilar? Buni.", 105, "Ulug‘bek buni bilar"),
        ("«Ulug‘bekning shogirdi keldi» gapida Ulug‘bekning qaysi bo‘lak?", ["Qaratqich aniqlovchi","Payt holi","To‘ldiruvchi"], "Kimning shogirdi so‘rog‘i qarashlilikni ko‘rsatadi.", 105, "Ulug‘bek buni bilar"),
        ("«Ali Qushchi onasinikiga bordi» gapida onasinikiga nima bildiradi?", ["Harakat yo‘nalgan joyni","Harakat vaqtini","Harakat egasini"], "Qayerga bordi so‘rog‘iga o‘rin holi javob beradi.", 105, "Ulug‘bek buni bilar"),
        ("«Farobiydan so‘radilar» gapida kimdan so‘rog‘iga javob qaysi bo‘lak?", ["Vositali to‘ldiruvchi","O‘rin holi","Aniqlovchi"], "Savol murojaat qilingan shaxsni anglatadi.", 106, "matndan to‘ldiruvchilarni"),
        ("«Bir kuni Ali Qushchi kasal bo‘ldi» gapida payt holini toping.", ["Bir kuni","Ali Qushchi","kasal bo‘ldi"], "Bir kuni birikmasi qachon so‘rog‘iga javob beradi.", 105, "Ulug‘bek buni bilar")
    ])

sys.exit(finish())
