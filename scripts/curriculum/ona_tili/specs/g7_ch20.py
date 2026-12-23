"""Ona tili 7-sinf, 20-mavzu: Mualliflik huquqi (PDF 190–199).

Rasm yo‘q: owner 2026-12-08 — Ona tiliga faqat dars uchun kerakli rasmlar.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 20, "Mualliflik huquqi", "grade7/g7-ch20-mualliflik.json", first=38)

# 38 ─ Mualliflik huquqi va atamalar
lesson(
    "Mualliflik huquqi va huquqiy atamalar",
    cards=[
        rule("Mualliflik huquqi",
             "Mualliflik huquqi **fan, adabiyot va san’at** asarlariga — maqsadi, qadr-qimmati va ifodalanish "
             "usulidan qat’i nazar — tatbiq etiladi. U g‘oya, prinsip, usul yoki konsepsiyaga emas, **ifoda "
             "shakliga** nisbatan qo‘llanadi. Shakl aynan ko‘chirilsa, huquq buzilgan hisoblanadi.",
             191, "balki ifoda shakliga nisbatan tatbiq etiladi"),
        rule("Huquq qancha amal qiladi?",
             "Mualliflik huquqi muallifning **butun hayoti davomida** va vafotidan keyin **yetmish yil** amal "
             "qiladi. Muallif vafotidan keyin birinchi marta e’lon qilingan asarda — e’lon qilinganidan keyin "
             "yetmish yil.",
             192, "Mualliflik huquqi muallifning butun hayoti davomida va"),
        card("Atamalar",
             "**Muallif** — ijodiy mehnati bilan asar yaratgan jismoniy shaxs. **Asar nusxasi** — asarning "
             "har qanday moddiy shakldagi ko‘chirmasi. **Ijrochi** — aktyor, xonanda, sozanda, raqqos, dirijyor. "
             "**Huquq egasi** — muallif yoki uning merosxo‘rlari.",
             193, "ijodiy mehnati bilan asar yaratgan jismoniy shaxs"),
        card("Mualliflik huquqi obyektlari",
             "Qonunning 6-moddasi: adabiy, drama va ssenariy asarlari; musiqa asarlari; audiovizual asarlar; "
             "rangtasvir, haykaltaroshlik, dizayn; arxitektura; **fotografiya**; xaritalar; barcha turdagi "
             "**EHM uchun dasturlar**.",
             194, "Quyidagilar mualliflik huquqi obyektlaridir"),
        card("Ijtimoiy tarmoqda",
             "Birovning yozgan gapi yoki olgan suratini **muallifini ko‘rsatmasdan** o‘z sahifangizda e’lon "
             "qilish ham mualliflik huquqini buzishga kirishi mumkin. Muallifni doim ko‘rsating.",
             191, "muallifini ko‘rsatmasdan e‘lon qilish"),
    ],
    examples=[
        ex("Huquq buzildimi?",
           "Do‘stingiz sizning she’ringizni o‘zining nomidan tanlovga yubordi. Bu nima?",
           ["She’r — adabiy asar, muallifi siz.", "Boshqa odam asarni o‘ziniki qilib ko‘rsatdi."],
           "Mualliflik huquqi buzilgan.", 191, "Biror ijodkor yaratgan asarni boshqa odam"),
        ex("Muddatni hisoblaymiz",
           "Muallif vafot etgach, asarining mualliflik huquqi necha yil amal qiladi?",
           ["Qoida: hayoti davomida va vafotidan keyin yetmish yil."],
           "70 yil", 192, "Mualliflik huquqi muallifning butun hayoti davomida va"),
    ],
    qs=[
        ch("Mualliflik huquqi nimaga nisbatan qo‘llanadi?",
           ["ifoda shakliga", "g‘oyaga", "usulga", "konsepsiyaga"],
           ["G‘oyaga emas, ifoda shakliga."],
           191, "balki ifoda shakliga nisbatan tatbiq etiladi"),
        ch("Muallif vafotidan keyin mualliflik huquqi necha yil amal qiladi?",
           ["70 yil", "10 yil", "25 yil", "100 yil"],
           ["Yetmish yil."],
           192, "Mualliflik huquqi muallifning butun hayoti davomida va"),
        ch("«Ijodiy mehnati bilan asar yaratgan jismoniy shaxs» — bu kim?",
           ["muallif", "ijrochi", "huquq egasi", "merosxo‘r"],
           ["Muallif."],
           193, "ijodiy mehnati bilan asar yaratgan jismoniy shaxs"),
        ch("Asarning har qanday moddiy shakldagi ko‘chirmasi nima deyiladi?",
           ["asar nusxasi", "ijro", "chop etish", "fonogramma"],
           ["Asar nusxasi."],
           192, "asarning har qanday moddiy shaklda tayyorlangan"),
        ch("Quyidagilardan kim ijrochi hisoblanadi?",
           ["xonanda", "kitob o‘quvchi", "tomoshabin", "do‘kon sotuvchisi"],
           ["Ijrochi: aktyor, xonanda, sozanda, raqqos."],
           192, "aktyor, xonanda, sozanda, raqqos"),
        ch("Qaysi biri mualliflik huquqi obyekti?",
           ["EHM uchun dastur", "g‘oya", "ish usuli", "prinsip"],
           ["EHM dasturlari — 6-moddada sanalgan."],
           194, "barcha turdagi EHM uchun dasturlar"),
        ch("Biror narsaning shakli aynan ko‘chirib olinsa, nima bo‘ladi?",
           ["mualliflik huquqi buziladi", "huquq yangidan paydo bo‘ladi", "hech narsa", "asar muallifi o‘zgaradi"],
           ["Shakl aynan ko‘chirilsa, huquq buzilgan hisoblanadi."],
           191, "Biror narsaning shakli aynan ko‘chirib"),
        ch("Mualliflik huquqiga nisbatan huquq egasi kim?",
           ["muallif yoki uning merosxo‘rlari", "har qanday o‘quvchi", "do‘kon", "ijtimoiy tarmoq"],
           ["Muallif yoki merosxo‘rlari."],
           193, "mualliflik huquqiga nisbatan muallif yoki uning"),
        ch("Mualliflik huquqi qaysi sohalardagi asarlarga tatbiq etiladi?",
           ["fan, adabiyot va san’at", "faqat adabiyot", "faqat musiqa", "faqat fan"],
           ["Fan, adabiyot va san’at asarlariga."],
           191, "Mualliflik huquqi ijodiy faoliyat natijasi bo‘lmish fan"),
        txt("Merosxo‘r so‘zi bilan bir qatorda keladigan «turdosh» atamasi qaysi birikmada keladi? "
            "(… huquqlar)",
            "turdosh", ["Mualliflik huquqi va turdosh huquqlar."],
            192, "Mualliflik huquqi va turdosh huquqlar sohasi"),
    ],
)

# 39 ─ Ko‘chirmachilik; inson va odam
lesson(
    "Ko‘chirmachilik — taraqqiyotga to‘siq",
    cards=[
        card("Parijdagi saboq",
             "Muallif Parijda o‘qiganda kurs ishining o‘z qismini internetdan **ko‘chirib** qo‘ydi. Nemis "
             "sherigi buni bilib, ko‘zi yoshlandi: «plagiat» uchun ikkalasi ham o‘qishdan haydalishi mumkin edi. "
             "Muallif uyalib, qismini o‘zi yozib tugatdi va ko‘chirmachilikning **dushmaniga** aylandi.",
             196, "ko‘chirmachilikning g‘irt o‘g‘rilik ekanini"),
        card("Plagiat",
             "**Plagiat** — ko‘chirmachilik: birovning asarini o‘ziniki qilib ko‘rsatish. Ilmiy ishda "
             "**foydalanilgan adabiyotlar ro‘yxati** (bibliografiya) albatta beriladi.",
             196, "plagiat” (ko‘chirmachilik) uchun"),
        rule("Qo‘shtirnoq va ?!",
             "Qo‘shtirnoq so‘zning **kinoya**, teskari ma’noda ishlatilganini ko‘rsatadi: men «yozgan» matn "
             "(aslida ko‘chirilgan). His-hayajonli so‘roqda **?!** qo‘yiladi: Jo‘natadigan kuni aytadimi?!",
             198, "undov belgisi so‘roq belgisi bilan birga qo‘llangan"),
        card("Inson, odam, kishi, shaxs, kimsa",
             "**Inson** — ulug‘vor so‘z: Inson — aziz. **Shaxs** — jamiyat bilan bog‘liq: tarixiy shaxs. "
             "**Kimsa** — ko‘pincha salbiy. «Insonim, insonimiz» deyish xato. «Tadbirga juda ko‘p **kishi** keldi» "
             "— to‘g‘ri.",
             199, "inson, odam, kishi, shaxs, kimsa"),
    ],
    examples=[
        ex("Qo‘shtirnoq nega kerak?",
           "«O‘rtog‘im men «yozgan» matnni olib...» — «yozgan» so‘zi nega qo‘shtirnoqda?",
           ["Matnni muallif o‘zi yozmagan, ko‘chirgan.", "So‘z teskari, kinoyali ma’noda."],
           "Kinoya: aslida u matnni yozmagan, ko‘chirgan.", 198, "ayrim so‘zlar nima uchun qo‘shtirnoqqa olinganini"),
        ex("So‘zni tanlaymiz",
           "«Alp Er To‘nga — tarixiy ...» gapiga inson, odam, shaxs so‘zlaridan qaysi biri mos?",
           ["Jamiyat va tarix bilan bog‘liq holat.", "Bu o‘rinda faqat bitta so‘z to‘g‘ri."],
           "shaxs", 199, "faqat shaxs so‘zini ishlatish mumkin"),
    ],
    qs=[
        ch("Matn muallifi qayerda o‘qigan?",
           ["Parijda", "Berlinda", "Toshkentda", "Londonda"],
           ["Parijdagi universitetda."],
           195, "Parijdagi universitetda o‘qiganimda"),
        ch("Kurs ishini muallif kim bilan birga yozishi kerak edi?",
           ["nemis o‘rtog‘i bilan", "fransuz domlasi bilan", "o‘zbek do‘sti bilan", "yolg‘iz o‘zi"],
           ["Bitta nemis o‘rtog‘i bilan."],
           195, "Men va bitta nemis o‘rtog‘im"),
        ch("«Plagiat» so‘zining ma’nosi qaysi?",
           ["ko‘chirmachilik", "tarjima", "bibliografiya", "kurs ishi"],
           ["Plagiat — ko‘chirmachilik."],
           196, "plagiat” (ko‘chirmachilik) uchun"),
        ch("Nemis talaba nima uchun ko‘ziga yosh oldi?",
           ["ko‘chirma uchun o‘qishdan haydalishdan qo‘rqdi", "baho past bo‘ldi", "kasal bo‘ldi",
            "uyini sog‘indi"],
           ["Plagiat uchun 5 yilgacha o‘qishga olishmasligi mumkin edi."],
           196, "bizni 5 yilgacha hech qayerga o‘qishga olishmaydi"),
        ch("Muallif oxirida nima qildi?",
           ["o‘z qismini o‘zi yozib tugatdi", "ishni topshirmadi", "o‘qishni tashladi", "yana ko‘chirdi"],
           ["Aytilgan vaqtgacha o‘z qismini yozib tugatdi."],
           197, "aytilgan vaqtgacha o‘z qismimni yozib tugatdim"),
        ch("Ilmiy ishda nima albatta bo‘lishi kerak?",
           ["foydalanilgan adabiyotlar ro‘yxati", "rasm", "she’r", "maqol"],
           ["Foydalanilgan adabiyotlar ro‘yxati — bibliografiya."],
           195, "foydalanilgan adabiyotlar ro‘yxatini kiritmabsan"),
        ch("«Jo‘natadigan kuni aytadimi?!» gapi oxirida nega ?! qo‘yilgan?",
           ["his-hayajonli so‘roq gap", "oddiy darak gap", "buyruq gap", "gap tugallanmagan"],
           ["So‘roq va hayajon birga — ?!"],
           198, "jo‘natadigan kuni aytadimi"),
        ch("Ko‘pincha salbiy ma’noda qo‘llanadigan so‘z qaysi?",
           ["kimsa", "inson", "shaxs", "kishi"],
           ["Kimsa salbiy ma’noda qo‘llanishi mumkin."],
           199, "kimsa so‘zi salbiy ma‘noda qo‘llanishi mumkin"),
        ch("«Tadbirga juda ko‘p ... keldi» gapiga eng mos so‘z qaysi?",
           ["kishi", "insonlar", "insonim", "kimsalar"],
           ["Eng mos so‘z — kishi; «ko‘p» ko‘plikni bildirib bo‘lgan."],
           199, "Bu jumlada eng mos so‘z kishidir"),
        ch("Qaysi shakl xato?",
           ["insonim", "kishim", "odamlar", "shaxslar"],
           ["Inson hech kimniki bo‘lmaydi: insonim deyish xato."],
           199, "inson hech kimniki bo‘lmaydi"),
    ],
)

sys.exit(finish())
