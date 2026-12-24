"""5-sinf, 2-qism. Milliy qadriyatlar va qo‘shnichilik."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 6, "Milliy qadriyatlar va qo‘shnichilik",
      "grade5/g5p2-ch06-qoshnichilik.json", first=30)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Hashar, hol so‘rash va alla",
    ("Suhbat odobi", "Bemorni ko‘rganda hol so‘raymiz, ishlayotgan kishiga kuch tilaymiz. Taom ulashgan qo‘shniga minnatdorlik bildiramiz.", 5, "bemorning holidan xabar olish"),
    ("Alladagi mehr", "Ona bolasiga “shirin jonim” deydi. Shu ifoda o‘rniga boshqa mehrli so‘z qo‘yib, ikki misra alla tuzing.", 7, "Shirin jonim, alla"),
    ("Hasharda", "Ishlayotgan qo‘shniga qanday murojaat qilasiz?", ["Avval salom bering.","Kuch tilab, yordam taklif qiling."], "Assalomu alaykum. Hormang! Sizga yordam beraymi?", 6, "Hormang, Po‘lat ota"),
    [
        ("“Hormang!”ga mos javob qaysi?", ["Bor bo‘ling!","Osh bo‘lsin!","Yo‘l bo‘lsin!"], "Ishlayotgan odam yaxshi tilak bilan javob qaytaradi.", 6, "Hormang, Po‘lat ota"),
        ("Bemorni ruhlantiradigan gapni belgilang.", ["Tezda sog‘ayib ketasiz.","Ishni tez tugating.","Sayohatga tayyormisiz?"], "Sog‘ayishga umid berish taskin beradi.", 5, "bemorning holidan xabar olish"),
        ("“Minnatdorman” o‘rnida qaysi so‘zni aytish mumkin?", ["Tashakkur","Marhamat","Hormang"], "Ikkalasi ham rahmat aytishni bildiradi.", 6, "Hormang, Po‘lat ota"),
        ("Alladagi “shirin jonim” qanday munosabat ifodalaydi?", ["Erkalash","Tanbeh","Hayrat"], "Ona farzandiga mehr bilan murojaat qilmoqda.", 7, "Shirin jonim, alla"),
        ("Qo‘shniga taom uzatganda qaysi tilak mos?", ["Osh bo‘lsin!","Oq yo‘l!","Tezroq tuzaling!"], "Tilak taom yeyishga bog‘liq.", 6, "Hormang, Po‘lat ota"),
    ])

practice(
    "“Hayitlik”dagi qizil ip va yangi ko‘ylak",
    ("Tafsilotdan ma’no topish", "Komilaning onasi yangi ko‘ylak olib berolmagach, qiziga yangi ip bog‘lashni taklif qiladi. Kichik tafsilot ham qahramonning holatini ochadi.", 8, "kichkina barmog‘iga qizil ip"),
    ("Lug‘at tuzing", "Bayramga atalgan sovg‘a hayitlik deyiladi. Ohorli libos hali kiyilmagan kiyimdir. Har ikkala so‘zni bir gapda qo‘llang.", 9, "tutilmagan, yangi, kiyilmagan"),
    ("Maqsadni aniqlash", "“Nega ip bog‘lading?” bilan “Ipni ko‘rsat.” farqi nimada?", ["Birinchisida sabab so‘ralgan.","Ikkinchisida ishni bajarish so‘ralgan."], "Birinchisi so‘roq, ikkinchisi buyruq gap.", 10, "Gapning ifoda maqsadiga"),
    [
        ("Ip Komila uchun nimaning o‘rnini bosdi?", ["Yangi ko‘ylakning","Do‘ppining","Hayit taomining"], "Onasi yangi ipni yangi kiyimga tenglashtirgan.", 8, "kichkina barmog‘iga qizil ip"),
        ("“Ohorli”ga mos izohni tanlang.", ["Hali kiyilmagan","Ko‘p yuvilgan","Yamab qo‘yilgan"], "Ohorli libos yangiligini saqlagan.", 9, "tutilmagan, yangi, kiyilmagan"),
        ("Hayit munosabati bilan beriladigan sovg‘a nima deyiladi?", "hayitlik", "Hayitlik bayram sovg‘asidir.", 9, "tutilmagan, yangi, kiyilmagan"),
        ("“Yangi do‘ppisini ko‘z-ko‘z qildi” gapidagi ibora nimani anglatadi?", ["Namoyish etdi","Yashirib qo‘ydi","Almashtirdi"], "Do‘ppisini boshqalarga ataylab ko‘rsatdi.", 10, "Gapning ifoda maqsadiga"),
        ("“Qani edi dadam tezroq kelsa!” qanday gap?", ["Istak gap","So‘roq gap","Buyruq gap"], "“Qani edi” orzuni ifodalaydi.", 10, "Gapning ifoda maqsadiga"),
    ])

practice(
    "Qahramon fazilatiga dalil topish",
    ("Fazilat va dalil", "Qahramonning fazilatini aytgach, shu fikrni tasdiqlovchi ishini ko‘rsating. Voqea joyining o‘zi fazilatga dalil bo‘la olmaydi.", 12, "Shunday xulosaga kelishingizga"),
    ("Ikki ustun", "Otasi qo‘shni qiz o‘ksinmasin deb unga ko‘ylak oldi. Bir ustunga shu voqeani, ikkinchisiga oilangizdagi bayram odatini yozing.", 11, "qo‘shni qizga ko‘ylak"),
    ("Bir shakl, ikki ma’no", "“Quyma temir” va “Suvni quyma”da qanday farq bor?", ["Birinchisi buyumning tayyorlanish usulini bildiradi.","Ikkinchisi harakatni taqiqlaydi."], "Bu shakldoshlar ma’nosi gapdan bilinadi.", 11, "Quyma - quyish yo‘li"),
    [
        ("Otaning g‘amxo‘rligiga qaysi ish dalil?", ["Komilaga ko‘ylak olgani","Ko‘chadan kelgani","Do‘konga kirgani"], "Sovg‘a qo‘shni qizning ko‘nglini ko‘tardi.", 11, "qo‘shni qizga ko‘ylak"),
        ("Hikoyaning asosiy fikri qaysi?", ["Qo‘shniga mehr ko‘rsatish","Kiyim tikishni o‘rganish","Bayram tarixini sanash"], "Asosiy voqea qo‘shnilar munosabatini ochadi.", 12, "Shunday xulosaga kelishingizga"),
        ("Qaysi gapda “quyma” taqiqni bildiradi?", ["Sutni yerga quyma.","Bu quyma buyum.","Quyma temir og‘ir."], "Fe’ldagi -ma bo‘lishsizlikni bildiradi.", 11, "Quyma - quyish yo‘li"),
        ("“U uzoqni ko‘zlar”da “ko‘zlar” nimani bildiradi?", ["Harakatni","Tana a’zolarini","Rangni"], "Bu o‘rinda ko‘zlamoq fe’li ishlatilgan.", 11, "Quyma - quyish yo‘li"),
        ("Qaysi javobda baho dalil bilan berilgan?", ["Ona kuyinchak, u qo‘shniga yordam berishni taklif etdi.","Ona kuyinchak edi.","Bayram kuni edi."], "Birinchi fikrni onaning taklifi asoslaydi.", 12, "Shunday xulosaga kelishingizga"),
    ])

practice(
    "Qo‘shni haqqi haqida gap tuzish",
    ("Gap chegarasi", "Tugallangan fikr oxiriga maqsadga mos belgi qo‘yiladi. Keyingi gap bosh harf bilan boshlanadi.", 13, "Gaplarning chegarasini aniqlang"),
    ("Fikrni davom ettiring", "“Chunki”dan so‘ng sabab, “shuning uchun”dan so‘ng natija keladi. Nonni qadrlash haqida ikkala usulda yozing.", 13, "Non - aziz ne‘mat"),
    ("Ikki gap", "“Oyimlar somsa yopdilar men qo‘shniga olib chiqdim”ni tahrirlang.", ["Birinchi xabar “yopdilar”da tugaydi.","“Men”ni bosh harf bilan boshlang."], "Oyimlar somsa yopdilar. Men qo‘shniga olib chiqdim.", 14, "oyimlar (hurmat)"),
    [
        ("“Qo‘shnimiz keldi biz salom berdik”da nuqta avval qaysi so‘zdan keyin keladi?", "keldi", "Birinchi voqea shu yerda tugaydi.", 13, "Gaplarning chegarasini aniqlang"),
        ("“Qo‘shningiz tuzaldimi” oxiriga nima qo‘yiladi?", ["So‘roq belgisi","Nuqta","Vergul"], "Savolga javob kutilmoqda.", 13, "Gaplarning chegarasini aniqlang"),
        ("“Nonni qadrlaymiz, chunki ...”ga mos davomni toping.", ["u aziz ne’mat","biz uni isrof qilmaymiz","uni asraylik"], "Nonning azizligi sababni tushuntiradi.", 13, "Non - aziz ne‘mat"),
        ("Natijani qaysi birlik bilan boshlash mumkin?", ["shuning uchun","chunki","negaki"], "Qolgan ikkisi sababni kiritadi.", 13, "Non - aziz ne‘mat"),
        ("Bir kishiga nisbatan “oyimlar” deyilsa, -lar nimani bildiradi?", ["Hurmatni","Taxminni","Navni"], "Ona ehtirom bilan tilga olindi.", 14, "oyimlar (hurmat)"),
    ])

sys.exit(finish())
