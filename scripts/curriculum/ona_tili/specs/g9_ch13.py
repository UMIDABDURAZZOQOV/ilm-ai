"""9-sinf, 1-qism. Yozma nutq va yil takrori."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g9-p1", 13, "Yozma nutq va yil takrori",
      "grade9/g9-ch13-yil-matn.json", first=32)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Undov so‘z va murojaat chegarasi",
    ("Undovni ajrating", "Mustaqil his bildirgan undov odatda vergul bilan ajratiladi. Ey kabi undov murojaatni kuchaytirib undalma bilan birga aytilsa, ular orasiga vergul qo‘yilmaydi.", 115, "undalmalar oldidan kelgan undovlardan"),
    ("Matn tahriri", "Uch gapli suhbat yozing. Birida hayrat, birida savol, yana birida ey bilan murojaat bo‘lsin. Har bir belgi nima uchun kerakligini izohlang.", 114, "Vergulning ishlatilish o‘rinlariga"),
    ("Ikki ohang", "«Voy qanday go‘zal» va «Ey do‘stim kel»ga belgi qo‘ying.", ["Voy mustaqil his bildiradi.","Ey do‘stim birgalikda murojaatdir."], "Voy, qanday go‘zal! Ey do‘stim, kel!", 115, "Voy, muncha ochilib ketibsan"),
    [
        ("Hayratni bildirgan undovni yozing.", "voy", "Voy hissiy munosabatni bildiradi.", 115, "Voy, muncha ochilib ketibsan"),
        ("«Ey do‘stim» ichida vergul kerakmi?", ["yo‘q","ha","ikki vergul"], "Ey murojaatni kuchaytiradi.", 115, "undalmalar oldidan kelgan undovlardan"),
        ("«Ey bolalar tinglang»da vergul qaysi so‘zdan so‘ng?", "bolalar", "Undalma tugagan.", 115, "undalmalar oldidan kelgan undovlardan"),
        ("«Sen keldingmi» oxiriga nima kerak?", ["so‘roq","vergul","tire"], "Savol berilgan.", 114, "Vergulning ishlatilish o‘rinlariga"),
        ("Kuchli hayrat gapini qaysi belgi yakunlaydi?", ["undov","qavs","vergul"], "Kuchli his undov bilan beriladi.", 115, "Voy, muncha ochilib ketibsan"),
    ])

practice(
    "Bir o‘gitning uch sintaktik shakli",
    ("Tasnif mezoni", "Grammatik asoslar orasida teng bog‘lovchi bo‘lsa bog‘langan, tobelantiruvchi vosita bo‘lsa ergashgan, faqat ohang bo‘lsa bog‘lovchisiz qo‘shma gap hosil bo‘ladi.", 118, "Qo‘shma gaplar necha turli"),
    ("Sabr haqida", "Sabr va natija haqidagi o‘gitni avval bog‘lovchisiz, keyin va bilan, so‘ng shart mayli bilan ifodalang. Qaysi shakl shartni aniqroq bildirganini ayting.", 119, "Sabrli bo‘l, murodingga yetasan"),
    ("Uch shakl", "«Sen intil, orzung ushaladi»ni o‘zgartiring.", ["Teng aloqa uchun va kiriting.","Shart uchun intilsang shaklini ishlating."], "Sen intil va orzung ushaladi. Sen intilsang, orzung ushaladi.", 118, "tuzilishiga ko‘ra turlarini"),
    [
        ("Bog‘lanishiga ko‘ra nechta asosiy tur bor? Raqam yozing.", "3", "Uch xil aloqa farqlanadi.", 118, "Qo‘shma gaplar necha turli"),
        ("«Sabrli bo‘l, murodingga yetasan»da qismlar qanday bog‘langan?", ["ohang bilan","va bilan","chunki bilan"], "Maxsus bog‘lovchi yo‘q.", 119, "Sabrli bo‘l, murodingga yetasan"),
        ("«Sen intilsang, orzung ushaladi» turi qaysi?", ["ergashgan","bog‘langan","bog‘lovchisiz"], "Shart mayli bor.", 118, "tuzilishiga ko‘ra turlarini"),
        ("Teng bog‘lovchini toping.", ["va","chunki","agar"], "Va qismlarni teng biriktiradi.", 118, "Qo‘shma gaplar necha turli"),
        ("«Sabrli bo‘lsang» nimani ochiq bildiradi?", ["shartni","vaqt miqdorini","joyni"], "Natija shartga bog‘liq.", 119, "Sabrli bo‘l, murodingga yetasan"),
    ])

practice(
    "Hikmatni mazmunan yetkazish",
    ("O‘zlashtirish", "Ko‘chirma gapni o‘zlashtirganda mazmun va so‘zlovchi saqlanadi. Kesim va olmoshlar hikoyachi nuqtayi nazariga moslanadi. Aynan nutqqa xos qo‘shtirnoq tushadi.", 120, "O‘zlashtirma gap deb qanday"),
    ("Hikmat bayoni", "Binoiy hikmatining inson yaxshiligi haqidagi qismini o‘z so‘zingiz bilan yetkazing. Muallif nomini saqlang. Keyin ikkala shakldagi tinish belgilarini qiyoslang.", 121, "Kishi yaxshiligi ishidan"),
    ("Shaxsni almashtirish", "«Men ertaga kelaman», — dedi Akmal. Mazmunini bayon qiling.", ["Men olmoshini Akmalga bog‘lang.","Kelaman shaklini kelishini deb o‘zgartiring."], "Akmal ertaga kelishini aytdi.", 121, "ularni o‘zlashtirma gaplarga aylantiring"),
    [
        ("Aynan keltirilgan nutq qanday gap?", ["ko‘chirma","o‘zlashtirma","atov"], "So‘zlar o‘zgarishsiz olingan.", 120, "O‘zlashtirma gap deb qanday"),
        ("«Akmal kelishini aytdi»da qo‘shtirnoq kerakmi?", ["yo‘q","ha","faqat fe’lga"], "Mazmun o‘zlashtirilgan.", 121, "ularni o‘zlashtirma gaplarga aylantiring"),
        ("«Men kelaman»ni Akmal aytsa, men kim?", "Akmal", "Olmosh so‘zlovchini bildiradi.", 121, "ularni o‘zlashtirma gaplarga aylantiring"),
        ("Binoiy hikmatida yaxshilik nimadan ma’lum?", ["ishidan","kiyimidan","yoshidan"], "Amal insonni ko‘rsatadi.", 121, "Kishi yaxshiligi ishidan"),
        ("Xabarni o‘zlashtirishga mos shakl qaysi?", ["yozishini aytdi","yozaman!","yozasanmi?"], "Fe’l aytdi bilan bog‘langan.", 121, "ularni o‘zlashtirma gaplarga aylantiring"),
    ])

practice(
    "Yakuniy matn. Faxr va dalil",
    ("Maqsadga mos matn", "Hikoya voqeani izchil beradi. Tasvir belgilarga e’tibor qaratadi. Muhokama fikrni asoslaydi. Bitta matnda bu usullar umumiy g‘oyaga xizmat qilishi mumkin.", 122, "Unda ifodalangan g‘oya haqida"),
    ("Yakuniy ijod", "«O‘zbek farzandi bo‘lganimdan faxrlanaman!» mavzusida bir voqeani hikoya qiling. Joyni tasvirlang. Nega bu voqea faxr uyg‘otganini asoslang. Ikki so‘z va ikki belgi tanlovingizni izohlang.", 123, "O‘zbek farzandi bo‘lganimdan faxrlanaman"),
    ("Kitob va tarix", "«Tarixiy kitoblar fikrimni boyitadi» degan hukmni asoslang.", ["O‘qiganingiz ta’sirini ayting.","Undan chiqqan harakatni ko‘rsating."], "Tarixiy kitoblar meni izlanishga undadi. Endi har bir shaharning o‘tmishini o‘rganaman.", 123, "Tarixiy kitoblarni ko‘p o‘qiyman"),
    [
        ("Voqealar ketma-ketligi qaysi turga xos?", ["hikoya","tasvir","lug‘at"], "Harakat rivoji muhim.", 122, "Unda ifodalangan g‘oya haqida"),
        ("Joy belgilari qaysi usulda yetakchi?", "tasvir", "Manzaraning xususiyatlari beriladi.", 122, "Unda ifodalangan g‘oya haqida"),
        ("Fikr va dalil qaysi turda markaziy?", ["muhokama","sanoq","ro‘yxat"], "Hukm asoslanadi.", 122, "Unda ifodalangan g‘oya haqida"),
        ("Tarixiy kitoblar qanday ta’sir ko‘rsatgan?", ["dunyoqarashni kengaytirgan","izlanishni to‘xtatgan","safarni taqiqlagan"], "Muallif ilhom olishini aytadi.", 123, "Tarixiy kitoblarni ko‘p o‘qiyman"),
        ("Sarlavha oxiridagi undov nima bildiradi?", ["kuchli faxrni","savolni","ikkilanishni"], "Muallif hissi ta’kidlangan.", 123, "O‘zbek farzandi bo‘lganimdan faxrlanaman"),
    ])

sys.exit(finish())
