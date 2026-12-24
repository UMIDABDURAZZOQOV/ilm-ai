"""10-sinf, 1-qism. Ibora, xotira va jamiyat."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g10-p1", 11, "Ibora, xotira va jamiyat",
      "grade10/g10-ch11-ibora-jamiyat.json", first=23)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Iborani uslubga moslash",
    ("Ibora va so‘z", "Ibora yaxlit ma’no beradi. «Bag‘ri tosh» shafqatsiz kishini obrazli baholaydi. Xolis axborot berishda hissiy ifoda o‘rniga aniq so‘z tanlanadi.", 10, "xamirdan qil sug‘urgandek"),
    ("Ijodiy sinov", "«Tirik murda» birikmasidagi zidlikni tushuntiring. O‘zingiz ham zid tushunchalarni qo‘shib ifoda yarating va bitta gapda uning ma’nosini oching.", 10, "bir-biriga zid tushunchalar"),
    ("Uslubni o‘zgartirish", "«Almisoqdan qolgan bino»ni betaraf ifodalang.", ["Ibora binoning yoshiga ishora qiladi.","Obrazni oddiy belgi bilan almashtiring."], "Juda eski bino.", 12, "Almisoqdan qolgan"),
    [
        ("«Bag‘ri tosh»ga mos so‘z qaysi?", ["shafqatsiz","bardoshli","chaqqon"], "Hissiz munosabat ifodalangan.", 10, "xamirdan qil sug‘urgandek"),
        ("Almisoqdan qolgan nimani anglatadi?", ["juda eski","yangi","og‘ir"], "Uzoq o‘tmish nazarda tutiladi.", 12, "Almisoqdan qolgan"),
        ("Zid tushunchalar juftini toping.", ["yolg‘on haqiqat","baland bino","eski daftar"], "Yolg‘on va haqiqat zid.", 10, "bir-biriga zid tushunchalar"),
        ("«Yodga olmoq»ni e bilan boshlangan bitta fe’lga almashtiring.", "eslamoq", "Xotiraga qaytarish nazarda tutiladi.", 10, "xamirdan qil sug‘urgandek"),
        ("Hisga boy bahoni toping.", ["bag‘ri tosh","uch o‘quvchi","bir kun"], "Ibora kishining xulqiga munosabat bildiradi.", 10, "xamirdan qil sug‘urgandek")
    ])

practice(
    "Ota-onaga muhabbatni qiyos va zidlik bilan ifodalash",
    ("Badiiy zidlik", "Antonimlar qarama-qarshi belgilarni yonma-yon keltiradi. O‘xshatish esa ikki narsa orasidagi umumiy belgiga tayanadi.", 22, "o‘zaro zid ma‘noli birliklar"),
    ("Xotira yozing", "Ota-ona yoki sizga g‘amxo‘rlik qilgan inson haqida kichik xotira yozing. Bir ishni tasvirlang, so‘ng uni obrazga qiyoslab, ikki zid so‘zni kiriting.", 20, "Ota-onaning inson hayotidagi o‘rni"),
    ("Bir fikr, ikki vosita", "Mehr yo‘l ko‘rsatganini qanday aytish mumkin?", ["Yo‘lni yoritadigan chiroqni tanlang.","Yorug‘ va qorong‘i so‘zlarini qo‘shing."], "Onamning mehri chiroqdek, qorong‘i yo‘limni yorug‘ qildi.", 20, "Nutqingizda antonimlarni qo‘llang"),
    [
        ("Namuna nimaga qiyoslaydi?", ["bulutga","tog‘ga","toshga"], "Yog‘in va o‘sish qiyosga asos bo‘lgan.", 20, "Ota-onaning inson hayotidagi o‘rni"),
        ("Yorug‘ so‘ziga qarama-qarshi so‘zni tanlang.", ["qorong‘i","ravshan","nurli"], "Yorug‘lik yo‘qligi anglashiladi.", 20, "Nutqingizda antonimlarni qo‘llang"),
        ("Qaysi juftlik antonim?", ["uzoq va yaqin","mehr va muhabbat","ota va ona"], "Masofa qarama-qarshi ifodalangan.", 22, "o‘zaro zid ma‘noli birliklar"),
        ("«Chiroqdek»da qiyos vositasi qaysi?", ["-dek","-dan","-ni"], "O‘xshashlik bildiradi.", 20, "Nutqingizda antonimlarni qo‘llang"),
        ("Qaysi gap g‘amxo‘rlikni voqea bilan ochadi?", ["Dadam darsimni tushuntirdi","Xona yorug‘","Kuz keldi"], "Yordam aniq harakat bilan tasvirlangan.", 20, "Ota-onaning inson hayotidagi o‘rni")
    ])

practice(
    "Jamiyatdan ayro inson haqida nutq va paronimlar",
    ("Paronimni tekshirish", "Talaffuzi yaqin so‘zlarning ma’nosi boshqa bo‘lishi mumkin. Yoqlamoq fikrni himoya qilish, yo‘qlamoq hol so‘rash uchun borish ma’nosida ishlatiladi.", 25, "paronimlarni yanglish qo‘llash"),
    ("Nutq tayyorlang", "Jamiyatdan chetda qolgan kishiga muloqot nega kerakligini ayting. Savol bilan boshlang, matndan bir dalil keltiring, tinglovchilarga minnatdorlik bildirib yakunlang.", 23, "Jamiyatdan ayro yashashning"),
    ("Bir tovush farqi", "«Bobomning holidan xabar olgani uni yoqlashga bordim»ni tahrirlang.", ["Maqsad himoya qilish emas, ko‘rib kelish.","Yo‘qlamoqni tanlang."], "Bobomni yo‘qlashga bordim.", 25, "paronimlarni yanglish qo‘llash"),
    [
        ("«Taklifni ...» birikmasiga qo‘llab-quvvatlash ma’nosida nima mos?", ["yoqladim","yo‘qladim","yodladim"], "Taklif himoya qilinadi.", 25, "paronimlarni yanglish qo‘llash"),
        ("Hol so‘rash uchun borishni bildiruvchi fe’lni -moq shaklida yozing.", "yo‘qlamoq", "Yo‘qlash xabar olishdir.", 25, "paronimlarni yanglish qo‘llash"),
        ("«Ayro»ga yaqin so‘z qaysi?", ["alohida","birgalikda","doimo"], "Ajralganlik ifodalangan.", 23, "Jamiyatdan ayro yashashning"),
        ("Jamiyat mavzusiga daxldor savol qaysi?", ["Suhbatdosh nega kerak?","Daraxt qachon gullaydi?","Kun necha soat?"], "Savol muloqotga qaratilgan.", 23, "Jamiyatdan ayro yashashning"),
        ("Nutq so‘ngida tinglovchilarga nima bildiriladi?", "tashakkur", "Tinglagani uchun rahmat aytiladi.", 26, "tinglovchilarga tashakkur")
    ])

practice(
    "Odatlarni taqqoslash va ma’nodosh tanlash",
    ("Ma’no va munosabat", "Sinonimlar yaqin ma’no bildirsa ham, bahosi yoki qo‘llanadigan uslubi farqlanishi mumkin. Xolis tasvirda salbiy bahoni asossiz qo‘shmang.", 29, "Sinonimlarning ma‘nosi yaqin"),
    ("Odat haqida fikr", "Matndagi yomg‘irli kunda yo‘lovchiga yordam berish odatini mahallangizdagi bir odatga qiyoslang. Avval faktni, keyin o‘z bahongizni yozing.", 28, "Turli jamiyatlarga xos odat"),
    ("Ohangni tekshirish", "«Haydovchi odob bilan tirjaydi»ni tahrirlang.", ["Odob bilan ijobiy munosabat berilgan.","Salbiy bo‘yoqli fe’lni almashtiring."], "Haydovchi odob bilan jilmaydi.", 29, "Jilmaymoq – tirjaymoq"),
    [
        ("Qaysi fe’lda salbiy bo‘yoq kuchli?", ["tirjaymoq","jilmaymoq","kulimsiramoq"], "Tirjaymoq ko‘pincha salbiy baho beradi.", 29, "Jilmaymoq – tirjaymoq"),
        ("Yordam qaysi vaziyatda berilgan?", ["yomg‘irda","qorda","jaziramada"], "Yo‘lovchini ivishdan asrash ko‘zlangan.", 28, "Turli jamiyatlarga xos odat"),
        ("«Bermoq»ning tantanali muqobili qaysi?", ["taqdim qilmoq","olmoq","kutmoq"], "Taqdim qilmoq uslubiy xoslangan.", 29, "Sinonimlarning ma‘nosi yaqin"),
        ("Izn so‘zining r bilan boshlanuvchi ma’nodoshini yozing.", "ruxsat", "Izn rozilikni bildiradi.", 29, "Sinonimlarning ma‘nosi yaqin"),
        ("Qaysi jumlada muallif bahosi bor?", ["Bu ajoyib odat","Avtobus to‘xtadi","Yomg‘ir yog‘di"], "Ajoyib ijobiy munosabat bildiradi.", 28, "Turli jamiyatlarga xos odat")
    ])

sys.exit(finish())
