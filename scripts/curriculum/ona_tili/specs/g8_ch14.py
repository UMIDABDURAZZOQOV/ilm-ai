"""8-sinf, 1-qism. Majoz, lug‘at va masal."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 14, "Majoz, lug‘at va masal",
      "grade8/g8-ch14-majoz-masal.json", first=50)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Haqiqat va majozda ramzlarni ochish",
    ("Ramz va voqea", "Majoziy matnda ko‘rinadigan narsa boshqa tushunchani ham anglatadi. Oq va qora sichqonning tinimsiz kemirishi kecha va kunduzning o‘tishini eslatadi.", 82, "Ular nimaning ramzi ekanligini ayting"),
    ("Qisqa bayon", "Kishining xavfni ko‘rishi, asalga chalg‘ishi va oqibatni uch gapda ifodalang. Keyin obrazlar o‘rniga ular anglatgan tushunchalarni qo‘yib qayta so‘zlang.", 82, "Matnning har bir xatboshisi"),
    ("Parda obrazi", "«Jaholat pardasi aql nurini to‘sadi»ni oddiy bayon qiling.", ["Jaholatni ilmsizlik bilan almashtiring.","To‘siq oqibatini tushuntiring."], "Ilmsizlik kishiga to‘g‘ri fikrlashga xalaqit beradi.", 82, "Jaholat pardasi aql nurini"),
    [
        ("Oq va qora sichqon nimani eslatadi?", ["kunduz va kechani","ikkita daraxtni","ikki do‘stni"], "Ranglar kun almashuvini eslatadi.", 82, "Ular nimaning ramzi ekanligini ayting"),
        ("Jaholatning i bilan boshlanuvchi ma’nodoshini yozing.", "ilmsizlik", "Bilim yetishmasligi nazarda tutiladi.", 82, "Jaholat pardasi aql nurini"),
        ("Kishi nimaga chalg‘idi?", ["asalga","daraxt mevasiga","suvga"], "Shirinlik xavfni unuttirdi.", 82, "Ular nimaning ramzi ekanligini ayting"),
        ("Qaysi ifoda majoziy?", ["aql nuri","quyosh nuri","chiroq nuri"], "Aql yorug‘lik manbayi sifatida tasvirlangan.", 82, "Jaholat pardasi aql nurini"),
        ("Qisqartirishda nima qolishi shart?", ["sabab va oqibat","har bir sifat","barcha takror"], "Voqea izchilligi shular bilan saqlanadi.", 82, "Matnning har bir xatboshisi"),
    ])

practice(
    "Navoiy qiyosida so‘z ma’nosi",
    ("Ma’no darajasi", "Bir-biriga yaqin so‘zlarda belgi yoki harakat darajasi farqlanishi mumkin. Navoiy bezanmakni yasanmoqning kuchaytirilgan ko‘rinishi sifatida izohlaydi.", 85, "Yasanmoq, bezanmak ne hojat"),
    ("So‘z va dalil", "Parchadagi ikki fe’lni bugungi shaklda yozing. Ular birga kelgan baytni toping. Muallif o‘z fikrini qanday dalillaganini izohlang.", 85, "Alisher Navoiy, «Muhokamat ul-lug‘atayn»"),
    ("Qabog‘", "Ko‘z va qosh orasidagi uzv nomini bugungi shaklda yozing.", ["Uzvni a’zo deb tushuning.","Oxirgi tovushni zamonaviy imloga moslang."], "Qovoq. Bu yerda tana a’zosi nazarda tutilgan.", 85, "ko‘z va qoshlari orasinki"),
    [
        ("Qaysi fe’l kuchliroq ma’noda izohlangan?", ["bezanmak","yasanmoq","ko‘rmoq"], "Muallif uni mubolag‘a deb izohlaydi.", 85, "Yasanmoq, bezanmak ne hojat"),
        ("Bezanmakning bugungi shaklini yozing.", "bezanmoq", "Harakat nomi -moq bilan tugaydi.", 85, "Yasanmoq, bezanmak ne hojat"),
        ("Qovoq bu parchada nima?", ["tana a’zosi","poliz ekini","idish"], "Ko‘z va qosh konteksti aniqlik beradi.", 85, "ko‘z va qoshlari orasinki"),
        ("Muallif qanday dalil ishlatadi?", ["bayt","jadval","xarita"], "So‘zlarning nazmdagi qo‘llanishi ko‘rsatiladi.", 85, "Alisher Navoiy, «Muhokamat ul-lug‘atayn»"),
        ("Parcha qaysi asardan?", ["Muhokamat ul-lug‘atayn","Majolis un-nafois","Yulduzli tunlar"], "Bu asarda tillar qiyoslanadi.", 85, "Alisher Navoiy, «Muhokamat ul-lug‘atayn»"),
    ])

practice(
    "So‘z mavjlanganda. Ustoz va shogird",
    ("Aniqlovchini almashtirish", "Aniqlovchi otning belgisini yoki kimga qarashliligini bildiradi. Ma’nodosh tanlaganda u bog‘langan ot va matndagi hurmat ohangini saqlang.", 91, "aniqlovchi vazifasida kelgan so‘zlarni"),
    ("Ustozlar zanjiri", "Sayid Sharif, Xoja Fazlulloh va Navoiy nomlarini ustozdan shogirdga qarab joylang. Matndagi «farzand» murojaati nimani anglatishini ayting.", 90, "Faqir ikki yil alarning qoshida"),
    ("Qaratqich", "«Sayid Sharifning shogirdi»da aniqlovchini toping.", ["Shogirdi so‘zidan kimning deb so‘rang.","Shaxs nomini to‘liq oling."], "Sayid Sharifning — qaratqich aniqlovchi.", 90, "Sayid Sharifning shogirdi erdi"),
    [
        ("Xoja Fazlulloh kimning shogirdi edi?", ["Sayid Sharifning","Navoiyning","Boburning"], "Matnda Sayid Sharif ustoz sifatida ko‘rsatilgan.", 90, "Sayid Sharifning shogirdi erdi"),
        ("Navoiy necha yil saboq olgan? Raqam yozing.", "2", "Faqir ikki yil deb hikoya qiladi.", 90, "Faqir ikki yil alarning qoshida"),
        ("«Farzand» murojaati nimani ifodalaydi?", ["mehrni","g‘azabni","befarqlikni"], "Iltifot sababli shunday murojaat qilingan.", 90, "Faqir ikki yil alarning qoshida"),
        ("«Ulug‘ ustoz»da aniqlovchini yozing.", "ulug‘", "Qanday ustoz so‘raladi.", 91, "aniqlovchi vazifasida kelgan so‘zlarni"),
        ("«Ulug‘ ustoz»ga mos almashuv qaysi?", ["buyuk ustoz","olis ustoz","yosh ustoz"], "Buyuk baho ma’nosini saqlaydi.", 91, "aniqlovchi vazifasida kelgan so‘zlarni"),
    ])

practice(
    "Zag‘cha va qarg‘alar haqida yozma bayon",
    ("Xarakterga dalil", "Tashqi qiyofa ko‘rinishni, ichki qiyofa fe’l-atvorni bildiradi. Qahramonning xulqini uning tanlovi bilan asoslang.", 92, "ichki qiyofasini yozma tasvirlang"),
    ("Mustaqil bayon", "Zag‘chaning o‘z qavmidan ketishi, qarg‘alarga murojaati va oqibatni yozing. Oxirida unga baho berib, ikkita muqobil sarlavha taklif qiling.", 92, "hodisaning sabablarini yozma bayon qiling"),
    ("Belgidan xulosaga", "Zag‘chaning bo‘ydorligi kibrini isbotlaydimi?", ["Bo‘yni tashqi belgi sifatida ajrating.","Uning o‘z qavmiga munosabatini tekshiring."], "Kibrni bo‘yi emas, o‘z qavmini mensimasligi ko‘rsatadi.", 91, "o‘z urug‘idan jirkanib"),
    [
        ("Zag‘cha kimlarga qo‘shilmoqchi?", ["qarg‘alarga","tovuslarga","kaptarlarga"], "U qarg‘alar oldiga bordi.", 91, "o‘z urug‘idan jirkanib"),
        ("Tashqi belgi qaysi?", ["bo‘ydorlik","kibr","sadoqat"], "Bo‘y ko‘zga ko‘rinadi.", 92, "ichki qiyofasini yozma tasvirlang"),
        ("Qarg‘alarga nima yot tuyuldi?", ["turqi va ovozi","uyi va bog‘i","ovqati"], "Zag‘cha ularga o‘xshamas edi.", 91, "o‘z urug‘idan jirkanib"),
        ("Mensimaslik qanday xususiyatni ochadi?", ["kibrni","kamtarlikni","saxiylikni"], "U o‘zini yuqori qo‘ygan.", 92, "ichki qiyofasini yozma tasvirlang"),
        ("Mazmunga mos sarlavha qaysi?", ["Kibr oqibati","Bahor nafasi","Mehnat quvonchi"], "Sarlavha xulq va natijani bog‘laydi.", 92, "hodisaning sabablarini yozma bayon qiling"),
    ])

practice(
    "Zag‘cha va tovus qarorlarini qiyoslash",
    ("Bahoni tekshirish", "Qahramonlar o‘xshash qaror qilgandek ko‘rinsa, har birining sababini alohida toping. Dalilga zid bahoni qayta yozing.", 92, "Tovusning javobini qanday baholaysiz"),
    ("Ikki ustun", "Zag‘cha va tovusning tashqi ko‘rinishga munosabatini qiyoslang. Bayoningizdagi umumiy hukmni tekshiring. Har qushning niyatiga bittadan dalil qo‘shing.", 92, "TOVUSNING GO‘ZALLIGI O‘ZIGA DUSHMAN"),
    ("Shoshma xulosa", "«Tovus chiroyni tushunmaydi» degan bahoni tekshiring.", ["Patlarga qiziqish oqibatini toping.","Tovus nimani afzal ko‘rganini ayting."], "Tovus go‘zallikni anglaydi, ammo omonlikni ustun qo‘yadi.", 92, "bu patlar mening jonimdan aziz emas"),
    [
        ("Tovus nimani yulayotgan edi?", ["patlarini","barglarni","gullarni"], "U yaltiroq patlardan voz kechadi.", 92, "TOVUSNING GO‘ZALLIGI O‘ZIGA DUSHMAN"),
        ("Bunga nima sabab?", ["ovlanish xavfi","sovuq havo","ochlik"], "Odamlar patlar uchun uni ovlashadi.", 92, "bu patlar mening jonimdan aziz emas"),
        ("Tovus nimani afzal ko‘radi?", ["omonlikni","maqtovni","shuhratni"], "Jon patlardan azizroq.", 92, "bu patlar mening jonimdan aziz emas"),
        ("Ikki qushni qiyoslashda nima muhim?", ["qaror sababi","harflar soni","faqat rang"], "Niyatlar turlicha.", 92, "Tovusning javobini qanday baholaysiz"),
        ("Hikoya muallifi kim?", ["Jaloliddin Rumiy","Ezop","Navoiy"], "Tovus hikoyati «Masnaviy»dan.", 92, "TOVUSNING GO‘ZALLIGI O‘ZIGA DUSHMAN"),
    ])

sys.exit(finish())
