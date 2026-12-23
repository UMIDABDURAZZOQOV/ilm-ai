"""8-sinf, 1-qism. Talab vodiysi va nutq tanlovi."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g8-p1", 10, "Talab vodiysi va nutq tanlovi",
      "grade8/g8-ch10-talab-vodiysi.json", first=33)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Talab vodiysiga ilk qadam",
    ("Baytdan nasrga", "Misralarni birga o‘qing. Avval notanish so‘zning ma’nosini aniqlang, keyin so‘zlarni bugungi tartibga keltiring. Obrazga begona voqea qo‘shmang.", 38, "Istamak ran/ji ko‘ngulni"),
    ("Yo‘l boshida", "Navoiyning «Lison ut-tayr» asaridagi ilk baytni bo‘laklarga rioya qilib o‘qing. Talab yo‘lidagi kishiga nimalar yuzlanishini ikki gapda ayting.", 38, "Chun talab vo/diysig‘a"),
    ("Solik kim?", "«Solik» so‘zini yo‘l timsoli orqali tushuntiring.", ["Yo‘lning maqsadini aniqlang.","Shaxsni shu maqsad bilan nomlang."], "Solik — komillik sari intilayotgan kishi.", 39, "komillik sari harakat qilayotgan kishi"),
    [
        ("Parcha qaysi asardan?", ["Lison ut-tayr","Boburnoma","Qutadg‘u bilig"], "Talab vodiysi Navoiy dostonidan olingan.", 38, "Chun talab vo/diysig‘a"),
        ("«Ranj»ga yaqin ma’no qaysi?", ["azob","bayram","sayr"], "Istak yo‘lidagi qiynalish tasvirlanadi.", 38, "Istamak ran/ji ko‘ngulni"),
        ("Komillik yo‘lidagi kishini bir so‘z bilan yozing.", "solik", "Solik maqsad tomon boradi.", 39, "komillik sari harakat qilayotgan kishi"),
        ("«Yuz ming alam» nimani kuchaytiradi?", ["qiyinchilik ko‘pligini","yo‘l kengligini","vaqt qisqaligini"], "Son mashaqqatni bo‘rttiradi.", 38, "Chun talab vo/diysig‘a"),
        ("Nasriy bayonda nima saqlanadi?", ["bayt mazmuni","qofiya sharti","misra uzunligi"], "She’r fikri oddiy gap bilan beriladi.", 38, "Istamak ran/ji ko‘ngulni"),
    ])

practice(
    "Talab yo‘lida dur va g‘avvos",
    ("Davomni talqin qilish", "Takrorlangan maqsadni va o‘zgargan holatni toping. Dastlab mashaqqat kuchli. Izlanish zavqi ortgach, yo‘l yengillashadi.", 39, "Har nekim g‘ayri talabdur tashlamoq"),
    ("Dur izlovchi", "G‘avvos so‘zi uchun izoh yozing. Suvga sho‘ng‘ish va bilim izlash o‘rtasida o‘xshashlik topib, ikki gapli nasriy talqin tuzing.", 39, "suv tagida harakat qilish"),
    ("Qarama-qarshi holat", "Ranj va rohatni qanday bog‘lash mumkin?", ["Avval qiynalishni, keyin natijani belgilang.","Ularni vaqt tartibida ayting."], "Solik boshida qiynaladi, keyin izlanishdan rohat topadi.", 39, "Joning‘a yetkay talabning rohati"),
    [
        ("G‘avvos qayerda izlanadi?", ["suv ostida","tog‘ ustida","dalada"], "U suvga sho‘ng‘iydi.", 39, "suv tagida harakat qilish"),
        ("Maqsadga begona ishni shoir nima qilishga undaydi?", ["tashlashga","ko‘paytirishga","yashirishga"], "G‘ayri talab maqsaddan chalg‘itadi.", 39, "Har nekim g‘ayri talabdur tashlamoq"),
        ("Ranjga qarshi qo‘yilgan huzur ma’nosidagi so‘zni yozing.", "rohat", "Talabning rohati tilga olinadi.", 39, "Joning‘a yetkay talabning rohati"),
        ("G‘avvos izlagan gavharni uch harf bilan yozing.", "dur", "Dur qimmatli topilma timsolidir.", 39, "suv tagida harakat qilish"),
        ("Davomda qaysi o‘zgarish bor?", ["mashaqqat kamayadi","maqsad yo‘qoladi","yo‘l unutiladi"], "Shavq kuchayishi ishni osonlashtiradi.", 39, "Joning‘a yetkay talabning rohati"),
    ])

practice(
    "Ustoz mehri haqida bir daqiqa",
    ("O‘rinli ma’nodosh", "Ma’nodosh so‘zlar ifoda kuchi va uslubiga ko‘ra farqlanadi. Takrorni kamaytirganda yangi so‘zning gapga mosligini eshitib ko‘ring.", 40, "mehribon – mushfiq"),
    ("Tanlov minbari", "Ustozingizdan ko‘rgan bir yaxshilikni tanlang. Voqea, ta’sir va minnatdorlik tartibida bir daqiqa so‘zlang. Tinglovchi aytgan bir kamchilikni tuzatib qayta ayting.", 40, "Ustoz mehri – ota mehri"),
    ("Takrorni kamaytirish", "«Qadrli ustozim, sizning so‘zlaringiz menga qadrli»ni tahrir qiling.", ["Takrorni toping.","Ikkinchi so‘zni ma’nodoshi bilan almashtiring."], "Qadrli ustozim, sizning so‘zlaringiz menga aziz.", 40, "mehribon – mushfiq"),
    [
        ("Mehribonga ma’nodosh so‘zni tanlang.", ["mushfiq","dadil","sergap"], "Mushfiq g‘amxo‘rlikni bildiradi.", 40, "mehribon – mushfiq"),
        ("Qadrli so‘ziga a bilan boshlanuvchi ma’nodosh yozing.", "aziz", "Aziz qadrlash ma’nosini saqlaydi.", 40, "mehribon – mushfiq"),
        ("Ustoz mehrini qaysi dalil ochadi?", ["Darsdan keyin menga tushuntirdi","Xona keng edi","Yomg‘ir yog‘di"], "Yordam mehrni ko‘rsatadi.", 40, "Ustoz mehri – ota mehri"),
        ("Reja nima beradi?", ["fikr izchilligi","bir xil ovoz","majburiy qofiya"], "Voqeadan xulosaga o‘tish osonlashadi.", 40, "Ustoz mehri – ota mehri"),
        ("Tanlovdan keyin nima foydali?", ["xatoni tuzatib qayta gapirish","fikrni tekshirmaslik","hamma gapni cho‘zish"], "Tavsiya amalda sinab ko‘riladi.", 40, "Ko‘rsatilgan xatolaringizni yozib oling"),
    ])

practice(
    "Talab vodiysi davomida fil va chumoli",
    ("Qiyosning maqsadi", "Pashsha bilan fil hajman farqli. Maqsadiga berilgan yo‘lovchiga ikkalasi birdek tuyulishi uning qo‘rquvni yengganini ko‘rsatadi.", 42, "Ko‘rgosen pash/sha hamon"),
    ("Uch parcha", "Ilk mashaqqat, keyingi shavq va so‘nggi qat’iyatga bittadan misra tanlang. Ularni ketma-ket o‘qib, solik qanday o‘zgarganini ayting.", 43, "oldingi darslardagi qismi bilan taqqoslang"),
    ("Yo‘ldagi yirtqich", "Sher va palang nima uchun kichik jonzotga tenglashtiriladi?", ["Palangni yo‘lbars deb izohlang.","To‘siqqa solik ko‘zi bilan qarang."], "Maqsad oldida hatto yo‘lbars ham cho‘loq chumolidek ojiz ko‘rinadi.", 42, "Gar yo‘lungni /tutsa yuz"),
    [
        ("Palang qaysi hayvon?", ["yo‘lbars","tulki","fil"], "Lug‘aviy izoh yo‘lbarsdir.", 43, "cho‘loq chumoli"),
        ("«Mo‘ri lang» nimani anglatadi?", ["cho‘loq chumoli","ulkan fil","tezkor qush"], "Lang oqsoqlik belgisini beradi.", 43, "cho‘loq chumoli"),
        ("Filga qaysi hasharot teng ko‘rinadi?", "pashsha", "Baytda pashsha va fil yonma-yon keladi.", 42, "Ko‘rgosen pash/sha hamon"),
        ("Yuz sher tasviri nimani kuchaytiradi?", ["xatar ko‘lamini","vaqtni","meva miqdorini"], "Ko‘pligi xavfning kattaligini bildiradi.", 42, "Gar yo‘lungni /tutsa yuz"),
        ("Oldingi parchalar bilan umumiy g‘oya qaysi?", ["maqsadga intilish","hayvon boqish","sayohat narxi"], "Uchala parchada talab yo‘li tasvirlanadi.", 43, "oldingi darslardagi qismi bilan taqqoslang"),
    ])

sys.exit(finish())
