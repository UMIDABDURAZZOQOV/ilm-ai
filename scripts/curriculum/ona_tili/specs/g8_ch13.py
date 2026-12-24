"""8-sinf, 1-qism. So‘z bo‘yog‘i va sodda gap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 13, "So‘z bo‘yog‘i va sodda gap",
      "grade8/g8-ch13-boyoq-sodda-gap.json", first=45)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Yulduzli tunlar parchasida ohang",
    ("Ohangdan holatga", "Ovoz balandligi va murojaat shakli qahramonning holatini anglatishi mumkin. Choshnagirning ovozini pasaytirishi qo‘rquvini bildiradi.", 74, "ovozini qo‘rquv bilan pasaytirib"),
    ("Kontekst lug‘ati", "«Yulduzli tunlar»dan ko‘z va ilik haqidagi gaplarni o‘qing. Ikki a’zoning o‘rnini izohlang. Nizo nimaga olib kelishini yozing.", 75, "Ilik o‘z o‘rnida aziz"),
    ("Ilik nima?", "Ko‘z bilan yonma-yon kelgan ilikni izohlang.", ["Ikkisi ham tana a’zosi ekanini hisobga oling.","Qadimgi ma’noni sinang."], "Bu o‘rinda ilik qo‘l ma’nosida kelgan.", 75, "Ilik o‘z o‘rnida aziz"),
    [
        ("Choshnagir ovozini nega pasaytirdi?", ["qo‘rquvdan","quvonchdan","uyqudan"], "Hikoyachi qo‘rquvni bevosita bildiradi.", 74, "ovozini qo‘rquv bilan pasaytirib"),
        ("Ilikning shu parchadagi ma’nosini yozing.", "qo‘l", "Qo‘l va ko‘z qiyoslanadi.", 75, "Ilik o‘z o‘rnida aziz"),
        ("Mo‘tabarga yaqin so‘z qaysi?", ["aziz","begona","olis"], "Har ikki a’zo qadrlanadi.", 75, "Ilik o‘z o‘rnida aziz"),
        ("Nizodan kim jabr ko‘radi?", ["ikkala tomon","faqat ko‘z","hech kim"], "Ular bir-biriga bog‘liq.", 75, "Ilik o‘z o‘rnida aziz"),
        ("«Hazrati oliy» qanday munosabat bildiradi?", ["hurmat","beparvolik","masxara"], "Bu ehtiromli murojaatdir.", 74, "OHANGLARGA YO‘G‘RILGAN SO‘ZLAR"),
    ])

practice(
    "So‘z bo‘yog‘i va qarama-qarshi fikr",
    ("So‘zdagi baho", "Ijobiy bo‘yoq ma’qullashni, salbiy bo‘yoq qoralashni anglatadi. Betaraf nomda bunday baho sezilmaydi. Antonimlarda esa ma’nolar zid bo‘ladi.", 75, "ijobiy bo‘yoqli so‘zlar"),
    ("Ikki qarash", "Televizor haqida bir foyda va bir zarar yozing. Baholovchi birliklarni belgilang. Qachon tomosha qilish foydali bo‘lishini xulosada asoslang.", 75, "televizor tomosha qilish foydali yoki zararli"),
    ("Zid baho", "«Foydali odat»ni zid ma’noga aylantiring.", ["Otni o‘zgartirmang.","Sifatning antonimini tanlang."], "Zararli odat.", 75, "ajratib ko‘rsatilgan so‘zlarning antonimini"),
    [
        ("Ijobiy bo‘yoqli so‘zni toping.", ["diyonatli","mug‘ombir","stol"], "Diyonat ma’qullanadigan fazilatdir.", 75, "ijobiy bo‘yoqli so‘zlar"),
        ("Salbiy baho qaysi so‘zda?", ["mug‘ombir","to‘g‘riso‘z","ekran"], "Ayyorlik qoralanmoqda.", 75, "ijobiy bo‘yoqli so‘zlar"),
        ("Betaraf nomni tanlang.", ["televizor","beaql","sadoqatli"], "Buyumning nomi baho bermaydi.", 75, "ijobiy bo‘yoqli so‘zlar"),
        ("Foyda so‘zining antonimini yozing.", "zarar", "Biri naf, ikkinchisi ziyon bildiradi.", 75, "ajratib ko‘rsatilgan so‘zlarning antonimini"),
        ("Bahsni qaysi dalil muvozanatlaydi?", ["Ko‘rsatuv o‘rgatadi, ammo ortiqcha vaqt olishi mumkin","Hammasi yomon","Hammasi yaxshi"], "Ikkala jihat hisobga olindi.", 75, "televizor tomosha qilish foydali yoki zararli"),
    ])

practice(
    "Hikmatdagi ega va kesim",
    ("Ot kesimni tekshirish", "Ega ham, kesim ham bosh kelishikdagi ot bilan ifodalansa va bog‘lama bo‘lmasa, ular orasiga odatda tire qo‘yiladi. Aniqlovchilarni bosh so‘z bilan o‘qing.", 78, "Kerakli o‘rinlarga tire qo‘yib"),
    ("Tahlil tartibi", "Olimlar haqidagi gapda avval nima deyilayotganini aniqlang, keyin kimlar haqida aytilganini toping. Uyushgan egalar tagiga chizing.", 78, "Gaplarni o‘qing. Egalarni aniqlang"),
    ("Tushgan belgi", "«Olimlar davlatning kuchi» gapini tahrir qiling.", ["Ega olimlar, kesim kuchi.","Bog‘lama yo‘q."], "Olimlar — davlatning kuchi.", 78, "Kerakli o‘rinlarga tire qo‘yib"),
    [
        ("«Olimlar izlandi»da egani yozing.", "olimlar", "Kimlar izlandi? Olimlar.", 78, "Gaplarni o‘qing. Egalarni aniqlang"),
        ("«Bilim — kuch»da kesimni yozing.", "kuch", "Bilim haqida hukm aytilgan.", 78, "Kerakli o‘rinlarga tire qo‘yib"),
        ("«Kitob bilim manbayi»da kitobdan keyin nima kerak?", ["tire","vergul","nuqta"], "Ot kesim bog‘lamasiz kelgan.", 78, "Kerakli o‘rinlarga tire qo‘yib"),
        ("«Dono hukmdor tinglaydi»da ega qaysi?", ["hukmdor","dono","tinglaydi"], "Dono egani aniqlaydi.", 78, "Gaplarni o‘qing. Egalarni aniqlang"),
        ("Qaysi gapda fe’l kesim bor?", ["Adib yozdi","Adib — ijodkor","Kitob — do‘st"], "Yozdi tuslangan fe’l.", 78, "Kerakli o‘rinlarga tire qo‘yib"),
    ])

practice(
    "Maqol asosida sintaktik sinov",
    ("Gapning asosi", "Avval kesimni to‘liq ajrating. Unga kim yoki nima so‘rog‘ini berib egani toping. Ega va kesimni izohlovchi bo‘laklarni alohida belgilang.", 79, "Yolg‘iz ... o‘rmon bo‘lmas"),
    ("Mustaqil sinov", "«Haq ishni ... qo‘llar» va «Yolg‘iz ... o‘rmon bo‘lmas» gaplariga xalq va daraxt so‘zlarini joylang. Ikkala gapning asosini yozing.", 79, "NAZORAT ISHI VA TAHLILI"),
    ("So‘roqlar", "«Haq ishni xalq qo‘llar» gapining asosini toping.", ["Nima qilar? Qo‘llar.","Kim qo‘llar? Xalq."], "Xalq qo‘llar.", 79, "Haq ishni ... qo‘llar"),
    [
        ("«Yolg‘iz ... o‘rmon bo‘lmas»ga mos so‘zni yozing.", "daraxt", "Bitta daraxt o‘rmon hosil qilmaydi.", 79, "Yolg‘iz ... o‘rmon bo‘lmas"),
        ("«Haq ishni xalq qo‘llar»da egani yozing.", "xalq", "Xalq ishni bajaradi.", 79, "Haq ishni ... qo‘llar"),
        ("«Haq ishni xalq qo‘llar»da kesimni toping.", ["qo‘llar","ishni","haq"], "Qo‘llar harakatni bildiradi.", 79, "Haq ishni ... qo‘llar"),
        ("«Haq ishni xalq qo‘llar» tuzilishiga ko‘ra qanday?", ["sodda","qo‘shma","atov"], "Bitta grammatik asos bor.", 79, "Haq ishni ... qo‘llar"),
        ("«Yolg‘iz» qaysi so‘zni aniqlagan?", ["daraxt","o‘rmon","bo‘lmas"], "Yolg‘iz daraxt birikmasi hosil bo‘ladi.", 79, "Yolg‘iz ... o‘rmon bo‘lmas"),
    ])

practice(
    "Egani so‘z tartibiga qarab belgilash xatosi",
    ("Birinchi so‘z doim ega bo‘lmaydi", "Ega kesim bildirgan belgi yoki harakat egasini ko‘rsatadi. -ni qo‘shimchali so‘z harakatning obyektini bildirganda uni egaga chiqarib bo‘lmaydi.", 78, "Gaplarni o‘qing. Egalarni aniqlang"),
    ("Tekshiruv", "Oldingi ikki maqolni qayta yozing. Kesimdan egaga so‘roq bering. So‘z tartibini o‘zgartirib, ega o‘zgargan yoki o‘zgarmaganini izohlang.", 79, "NAZORAT ISHI VA TAHLILI"),
    ("Dalil bilan tuzatish", "«Ishni xalq qo‘llar» gapida ishni ega deyishdi.", ["Nimani qo‘llar? Ishni.","Kim qo‘llar? Xalq."], "Ega xalq. Ishni so‘zi tushum kelishigida.", 79, "Haq ishni ... qo‘llar"),
    [
        ("Ishni so‘zining kelishigi qaysi?", ["tushum","bosh","chiqish"], "-ni tushum belgisidir.", 79, "Haq ishni ... qo‘llar"),
        ("«Kitobni bola oldi»da egani yozing.", "bola", "Kim oldi? Bola.", 78, "Gaplarni o‘qing. Egalarni aniqlang"),
        ("«Bolani ustoz chaqirdi»da kim harakat qilgan?", "ustoz", "Chaqirgan shaxs ustoz.", 78, "Gaplarni o‘qing. Egalarni aniqlang"),
        ("«Xalq ishni qo‘llar»da ega o‘zgardimi?", ["yo‘q","ha","ega yo‘qoldi"], "Bajaruvchi avvalgidek xalq.", 79, "Haq ishni ... qo‘llar"),
        ("Xatoni qaysi yo‘l bilan tekshirasiz?", ["kesimdan so‘roq berib","birinchi so‘zni olib","harflarni sanab"], "So‘roq so‘zlar munosabatini ko‘rsatadi.", 78, "Gaplarni o‘qing. Egalarni aniqlang"),
    ])

sys.exit(finish())
