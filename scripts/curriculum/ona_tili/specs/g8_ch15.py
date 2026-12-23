"""8-sinf, 1-qism. So‘z sehri va bog‘bon hikoyati."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 15, "So‘z sehri va bog‘bon hikoyati",
      "grade8/g8-ch15-soz-sehri.json", first=55)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Hukmnoma parchasida hayajon",
    ("Holat va harakat", "Qahramonning holatini uning gaplari va harakatidan ham bilish mumkin. Shoshilib, sekin-sekin kabi birliklar harakatning qanday kechganini bildiradi.", 95, "hayajon va entikish holatlari"),
    ("Uch gap", "Ayolning kelishi, qog‘ozni berishi va qushbegining uni ochishini uch gapga ajrating. Ayolning shoshilishi bilan qushbegining harakatini qiyoslang.", 97, "uch jumlada yozma bayon qiling"),
    ("So‘z tanlash", "«Ayol arzini aytdi»dagi arzni izohlang.", ["U kimga murojaat qilganini toping.","Vaziyatga mos ma’noni tanlang."], "Arz — murojaat, iltimos yoki shikoyat.", 95, "Ichkariga kirib arzingizni so‘zlang"),
    [
        ("Qaysi so‘z shoshilinch harakatni ko‘rsatadi?", ["shoshilib","sekin-sekin","ichkariga"], "Ish tez bajarilgan.", 95, "hayajon va entikish holatlari"),
        ("«Arzingizni so‘zlang» kimning gapi?", ["qushbegi","qo‘rboshi","Pirmat"], "Qushbegi ayolni ichkariga chorlaydi.", 95, "Ichkariga kirib arzingizni so‘zlang"),
        ("Ayol nima berdi?", ["buklangan qog‘oz","uzuk","qalam"], "Maktub qog‘ozda edi.", 95, "Ichkariga kirib arzingizni so‘zlang"),
        ("«Sekin-sekin» qaysi so‘roqqa javob?", ["qanday","qayerga","nechta"], "Harakat tarzi bildirilgan.", 95, "hayajon va entikish holatlari"),
        ("Bayonda qaysi voqea oldin?", ["ayolning kelishi","qog‘ozning ochilishi","maktubning o‘qilishi"], "Sababiy tartib saqlanadi.", 97, "uch jumlada yozma bayon qiling"),
    ])

practice(
    "Maktubning murojaat va maqsad qismlari",
    ("Xat tuzilishi", "Maktubda adresatga murojaat, hol-ahvol, asosiy maqsad va yakun ajratiladi. Murojaat so‘zlari yozuvchi bilan o‘quvchi o‘rtasidagi munosabatni bildiradi.", 96, "bizlar munda sog‘-sa-"),
    ("Lug‘at bilan o‘qish", "Yusufbek hoji maktubidan hurmat ifodalarini toping. «Munda»ni hozirgi shaklda ayting. Xatning maqsadini bir gapga jamlang.", 97, "Ko‘chma ma‘noda ishlatilgan"),
    ("Umid", "«Ko‘z tikkan orzu-havasimiz»da ko‘z tikmoqni sharhlang.", ["Mavhum tushunchaga qarash mumkinligini tekshiring.","Kutilgan natijani o‘ylang."], "Bu yerda ko‘z tikmoq umid bog‘lamoq ma’nosida.", 96, "ko‘z tikkan orzu-havasimiz"),
    [
        ("Munda qanday ma’noda?", ["bu yerda","u yerga","kecha"], "Xat yozilgan joy nazarda tutilgan.", 96, "bizlar munda sog‘-sa-"),
        ("Xat boshidagi hol-ahvol qaysi ifodada?", ["sog‘-salomatdirmiz","ko‘ndirishga","yozildi"], "Sog‘lik xabari berilmoqda.", 96, "bizlar munda sog‘-sa-"),
        ("Ko‘z tikkan birikmasi qaysi ma’noda?", ["ko‘chma","son","o‘rin"], "Orzuga umid bog‘langan.", 96, "ko‘z tikkan orzu-havasimiz"),
        ("Xatda kim yagona farzand?", "Otabek", "Otabekdan o‘zga farzand yo‘qligi aytiladi.", 96, "ko‘z tikkan orzu-havasimiz"),
        ("Hurmat bildiruvchi so‘zni tanlang.", ["izzatli","olis","kechagi"], "Izzat ehtiromni bildiradi.", 97, "Ko‘chma ma‘noda ishlatilgan"),
    ])

practice(
    "Behunar bog‘bonni ifodali o‘qish",
    ("Mazmuniy urg‘u", "Hikoyatda qahramonning muhim belgisiga urg‘u bering. «Behunar» so‘zi keyingi misralarda keltirilgan kamchiliklarni tushunishga yordam beradi.", 100, "Bog‘bone bor edi bas behunar"),
    ("Ifodali o‘qish", "Bog‘bonning payvand va parvarishdan bexabarligini bildirgan misralarni o‘qing. Takrorlangan ne oldidan qisqa to‘xtab, sanash ohangini saqlang.", 100, "Ne shajar payvand qilmoq"),
    ("Lug‘at sinovi", "Shajar so‘zining ma’nosini qanday tekshirasiz?", ["Payvand qilinadigan narsani o‘ylang.","So‘zni hozirgi muqobili bilan o‘qing."], "Shajar — daraxt. Daraxt payvand qilinadi.", 101, "Matndan 1-ustunga olingan"),
    [
        ("Shajar so‘zining ma’nosini yozing.", "daraxt", "Mevali daraxt nazarda tutilgan.", 100, "Ne shajar payvand qilmoq"),
        ("Behunar qanday ma’no beradi?", ["hunarsiz","hunarli","mohir"], "Be- yo‘qlikni bildiradi.", 100, "Bog‘bone bor edi bas behunar"),
        ("Muhim kamchilikni qaysi so‘z ta’kidlaydi?", ["behunar","edi","bor"], "Kasbini bilmaslik ta’kidlangan.", 100, "Bog‘bone bor edi bas behunar"),
        ("Bog‘bon bilmagan ish qaysi?", ["payvandlash","xat yozish","qo‘shiq aytish"], "Payvand misrada aytilgan.", 100, "Ne shajar payvand qilmoq"),
        ("Ne takrori nimani sanaydi?", ["bilmagan ishlarni","joy nomlarini","odamlarni"], "Kamchiliklar ketma-ket beriladi.", 100, "Ne shajar payvand qilmoq"),
    ])

practice(
    "Bog‘bon haqidagi hikoyatni nasrga aylantirish",
    ("Nasriy bayon", "She’riy tartibni odatiy gap tartibiga keltiring. Kim maslahat bergani, maslahat mazmuni va qahramonning munosabatini saqlang.", 101, "keyin nasriy bayon qilishga"),
    ("Hikoyat bahsi", "Bir bandni ifodali o‘qing. Sherigingiz uni nasrda aytsin. Ikkala bayonda do‘stlarning pandi saqlanganini tekshiring.", 100, "Pandlar deb ahli xush ahbob"),
    ("Pandni yangilash", "«Kim bu behosil ishingni tark tut»ni hozirgi nutqda ayting.", ["Behosil so‘zini natijasiz deb oching.","Tark tutni to‘xtat bilan almashtiring."], "Bu natijasiz ishingni to‘xtat.", 100, "Kim bu behosil ishingni tark tut"),
    [
        ("Ahbob kimlar?", ["do‘stlar","bog‘lar","mevalar"], "Qahramonga yaqin kishilar pand beradi.", 100, "Pandlar deb ahli xush ahbob"),
        ("Pandga yaqin so‘zni tanlang.", ["nasihat","hosil","ish"], "Pand yo‘l-yo‘riq beradi.", 100, "Pandlar deb ahli xush ahbob"),
        ("Behosilning zidi qaysi?", "hosilli", "Be- va -li zid belgi hosil qiladi.", 100, "Kim bu behosil ishingni tark tut"),
        ("Do‘stlar nimaga undadi?", ["foydali ishga","uyquga","bahsga"], "Hosilli ish tavsiya etiladi.", 100, "Kim bu behosil ishingni tark tut"),
        ("Nasrda qay biri majburiy?", ["mazmun izchilligi","qofiya","bir xil bo‘g‘in"], "Voqealar tartibi saqlanadi.", 101, "keyin nasriy bayon qilishga"),
    ])

sys.exit(finish())
