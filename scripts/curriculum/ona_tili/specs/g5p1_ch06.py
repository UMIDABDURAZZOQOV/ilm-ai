"""5-sinf, 1-qism. Bog‘ tasviri va kichik bog‘bon hikoyasi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 6, "Bog‘ tasviri va kichik bog‘bon hikoyasi",
      "grade5/g5p1-ch06-bog-tasviri-kichik-bogbon.json", first=28)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Sakson bilan sirlashish. Tasvirni oddiy tilda ifodalash",
    ("Ifodani matnda tushuning", "Buvining «sakson bilan sirlashgani» uning sakson yoshlar atrofida ekanini obrazli bildiradi. Yoshni oddiy aytish ham mumkin. Muallifning ifodasi esa buvini mehr bilan tasvirlaydi.", 20, "Sakson bilan sirlashgan"),
    ("Ikki xil qo‘llanish", "Bog‘ haqidagi she’rda insonning ishini bildirgan so‘zlarni mevalarga nisbatan toping. Ulardan bittasini odam haqida gap tuzishda ishlating va ikkala ma’noni taqqoslang.", 22, "Ularni o‘z ma‘nosida qo‘llab"),
    ("Pista kuladimi?", "«Kular xandonpistalar» misrasidagi fe’lni izohlang.", ["Kulish insonga xos. Pistaning po‘chog‘i ochiladi.","Ochilgan po‘choqni shoir kulib turgan og‘izga o‘xshatadi."], "She’rda kulish ko‘chma ma’noda. «Ukam quvonib kuldi» gapida o‘z ma’nosida.", 22, "Kular xandonpistalar"),
    [
        ("«Sakson bilan sirlashgan» ifodasi nimani tasvirlaydi?", ["Buvining yoshini","Buvining kitoblari sonini","Cholg‘uning narxini"], "Sakson bu yerda inson umriga tegishli.", 20, "Sakson bilan sirlashgan"),
        ("«Kular xandonpistalar» misrasidagi fe’lni yozing.", "kular", "Kular so‘zi pistalarga odamga xos ishni ko‘chiradi.", 22, "Kular xandonpistalar"),
        ("Qaysi gapda kulmoq o‘z ma’nosida?", ["Bola latifani eshitib kuldi.","Quyosh kuldi.","Gullar kuldi."], "Bolaning kulishi haqiqiy harakat.", 22, "Ularni o‘z ma‘nosida qo‘llab"),
        ("«Bog‘ chiroyi ko‘zingni oladi» ifodasining mazmuni qaysi?", ["Bog‘ go‘zalligi diqqatni tortadi.","Bog‘ huvillab yotadi.","Bog‘ni ko‘rib bo‘lmaydi."], "Ibora go‘zallikning kuchli ta’sirini bildiradi.", 22, "Chiroyi ko‘zing olar"),
        ("«Xotiralarga cho‘mdim» ifodasini oddiy so‘zlar bilan ayting.", ["Eski voqealarni chuqur o‘yladim.","Suvga tushdim.","Daftarni yopdim."], "Cho‘mish bu yerda o‘yga berilishni bildiradi.", 21, "Ushbu birliklarni izohlari bilan moslab"),
    ])

practice(
    "Kichik bog‘bonning orzusi",
    ("Xislatni ishidan biling", "Bolakay dastlab tuvakka, keyin hovliga, so‘ng ko‘chadagi ariq bo‘yiga gul ekadi. Uning ishni bosqichma-bosqich kengaytirgani mehnatsevarligini ko‘rsatadi. Xislatni aytgach, uni tasdiqlaydigan voqeani keltiring.", 24, "mehnatsevar tabiat shaydosi"),
    ("Ikki munosabat", "Bolalar ko‘cha katta ekanini aytib, ish bitishiga shubha qilishdi. Qo‘shni otaxon esa bolaning hovlisini ko‘rgan edi. Otaxonning ishonchini o‘z so‘zingiz bilan izohlang. Bolaning ota-onasi bergan ikki yordamni yozing.", 24, "Ko‘chamizni ham gullarga burkashiga ishonaman"),
    ("Dalil izlaymiz", "«Bola boshqalarga quvonch ulashdi» fikrini qaysi voqea tasdiqlaydi?", ["Qizlar bayram uchun gul so‘rashganini eslayman.","Bola o‘zi parvarishlagan gullardan ularga guldastalar tayyorlab berdi."], "Uning boshqalarga guldasta yasab bergani saxiyligini ko‘rsatadi.", 23, "ajoyib guldastalar yasab beribdi"),
    [
        ("Bola gul urug‘ini avval qayerga ekdi?", ["Tuvakka","Ariq bo‘yiga","Ko‘cha o‘rtasiga"], "U onasi keltirgan tuvaklardan boshladi.", 23, "Tuvakka gul urug‘larini ekib"),
        ("Voqealarning to‘g‘ri tartibini tanlang.", ["Tuvak, hovli, ko‘cha","Ko‘cha, hovli, tuvak","Hovli, ko‘cha, tuvak"], "Bola kichik ishni avval uyda boshlab, keyin ko‘chaga olib chiqdi.", 24, "mehnatsevar tabiat shaydosi"),
        ("Otasi bolaning ishiga qanday ko‘maklashdi?", ["Belkurakchasini qayrab berdi.","Gullarni sotdi.","Ko‘chaga chiqishni taqiqladi."], "Ota ish qurolini o‘tkirlab berdi.", 24, "Dadasi uning belkurakchasini"),
        ("Otaxon nega bolaga ishondi?", ["Hovlini gulzorga aylantirganini bilardi.","Bolakay ishni tashlab ketgan edi.","Ko‘chada gul o‘smaydi deb o‘ylardi."], "Otaxon avvalgi natijaga tayangan.", 24, "Ko‘chamizni ham gullarga burkashiga ishonaman"),
        ("Bola mahalladosh qizlarga nima yasab berdi? Birlikdagi otni yozing.", "guldasta", "Bola o‘zi o‘stirgan gullarni birlashtirib guldastalar yasadi.", 23, "ajoyib guldastalar yasab beribdi"),
    ])

practice(
    "Gulzor haqida tasvir va uch qismli reja",
    ("Kichik sarlavhalar", "Har qismda nima o‘zgarganini toping. Avval bola gullarni ko‘paytirishni orzu qiladi. Keyin ekib, parvarishlaydi. Oxirida ariq bo‘yi chamanzorga aylanadi. Reja orzu, ish va natijani aks ettirsin.", 26, "Bolaning orzusi Ezgu amalning boshlanishi"),
    ("Hovlini tasvirlang", "Darvozadan kirgan odam nimalarni ko‘radi? Rang, hid va joylashuvdan foydalanib besh yoki olti gap yozing. Gulzor so‘zini takrorlamaslik uchun chamanzor so‘zini ham ishlating. Hikoyadan uch xulosa chiqaring.", 25, "kichik matn yozing"),
    ("Bel bog‘lash", "«Bolakay katta ishlarga bel bog‘ladi» jumlasini ikki xil tushunish mumkinmi?", ["Belga kamar bog‘lash aniq harakatdir.","Katta ishga bel bog‘lash shu ishni bajarishga qat’iy qaror qilishni bildiradi."], "Bolakay ko‘chani gulzorga aylantirishga ahd qildi.", 26, "Maqtovlardan ruhlangan kichik bog‘bon"),
    [
        ("«Jajji singlisi» birikmasiga ma’nodoshini tanlang.", ["kichkina singlisi","quvnoq singlisi","katta singlisi"], "Jajji so‘zi kichiklikni ifodalaydi.", 25, "ma‘nodoshlarini topib, ayting"),
        ("Qaysi so‘z gulzorga yaqin ma’noli?", ["chamanzor","yo‘lak","tuvak"], "Chamanzor gullar ko‘p o‘sgan joy.", 25, "ma‘nodoshlarini topib, ayting"),
        ("Bolaning urug‘ ekib parvarish qilishi qaysi qismga mos?", ["Ezgu amalning boshlanishi","Bolaning orzusi","Tayyor chamanzor"], "Urug‘ ekish orzuni amalga oshirishdagi birinchi ish.", 26, "Bolaning orzusi Ezgu amalning boshlanishi"),
        ("«Ishga bel bog‘ladi» qanday ma’noda?", ["Ko‘chma ma’noda","Bosh ma’noda","Faqat kiyim haqida"], "Iborada qat’iy niyat ifodalangan.", 26, "Maqtovlardan ruhlangan kichik bog‘bon"),
        ("Hikoyadan qanday xulosa chiqadi?", ["Kichik ish bilan ham ko‘chani obod qilish mumkin.","Gullar o‘zidan o‘zi ko‘payadi.","Faqat katta odamlar gul eka oladi."], "Bolaning tuvakdagi mehnati butun ko‘chaga foyda keltirgan.", 26, "Matndan olgan uchta xulosangizni yozing"),
    ])

sys.exit(finish())
