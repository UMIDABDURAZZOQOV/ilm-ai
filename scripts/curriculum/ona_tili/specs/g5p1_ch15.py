"""5-sinf, 1-qism. So‘z tarixi, istak, joy nomlari va takrorlash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p1", 15, "So‘z tarixi, istak, joy nomlari va takrorlash",
      "grade5/g5p1-ch15-soz-tarixi-joy-nomlari.json", first=71)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Oydin va botmoq. Izohdan lug‘atni tanish",
    ("Izohning vazifasi", "Oydin so‘zi yonida nurli, yorug‘, ravshan so‘zlari berilsa, bu sinonimlar qatoridir. So‘zning kelib chiqishi tushuntirilsa, etimologik lug‘atga xos maqola bo‘ladi.", 126, "nurli, yorug‘, charog‘on"),
    ("Ko‘chma ifodani oching", "Bosma lug‘atlar yangi so‘zlarni kech «hazm qiladi» deganda nima anglashiladi? Nashrlar oralig‘ida paydo bo‘lgan so‘zlar kitobga qachon kirishini ikki gap bilan tushuntiring. Yana bir mashq uchun ot so‘zini hayvon va ism ma’nolarida qo‘llang.", 127, "yangi so‘zlarni biroz kech"),
    ("Gap botadimi?", "«Ali akaning gapi menga botdi» jumlasida botdi nimani bildiradi?", ["Gap buyum emas, u suvga cho‘kmaydi.","Gapning kishiga ta’sirini ko‘rsatadigan fe’l tanlayman."], "Ali akaning gapi meni ranjitdi.", 127, "Ali akaning gapi menga botdi"),
    [
        ("«Oydin kecha»da oydin qanday ma’noda?", ["Oy nuri bilan yorishgan","Yomg‘irli","Shamolli"], "Oydin tun oy nuri bilan yorishgan bo‘ladi.", 126, "yorug‘. Oydin kecha"),
        ("Oydin, ravshan, yorug‘ qatori qaysi lug‘atga mos?", ["Sinonimlar lug‘atiga","Imlo lug‘atiga","Ismlar ro‘yxatiga"], "Qator ma’nodosh so‘zlardan tuzilgan.", 126, "nurli, yorug‘, charog‘on"),
        ("«Uning gapi menga botdi» jumlasida fe’l qanday ishlatilgan?", ["Ko‘chma ma’noda","Faqat jismning cho‘kishi ma’nosida","Harakat nomi sifatida"], "Botdi bu yerda xafa qilganini anglatadi.", 127, "Ali akaning gapi menga botdi"),
        ("Bosma lug‘at nima sababdan yangi so‘zni kech qayd qilishi mumkin?", ["Yangi nashr tayyorlashga vaqt ketadi.","Yangi so‘zlar yozilmaydi.","Lug‘atda faqat eski so‘zlar bo‘ladi."], "Har bir yangi so‘z uchun kitob darhol qayta bosilmaydi.", 127, "yangi so‘zlarni biroz kech"),
        ("«Oydin kecha» birikmasida sifatni yozing.", "oydin", "Qanday kecha? Oydin kecha.", 126, "yorug‘. Oydin kecha"),
    ])

practice(
    "Sharshara. So‘zga izoh, misol va tarix yozish",
    ("Uch qismli izoh", "So‘zni sharhlaganda ma’nosini ayting, gapda ishlating, so‘ng kelib chiqishi haqidagi ma’lumotni manbaga tayangan holda yozing. Taxminingizni dalil sifatida bermang.", 128, "balanddan shovullab tushadigan suv"),
    ("Tinglash rejasi", "«G‘aroyib so‘zlar» uchun kamina, muxbir, taklif va zimiston kabi tayanch so‘zlardan reja tuzing. Har biriga savol yozing. Juftingiz o‘qib bergan izohni tinglab, savolingizga javob bo‘lgan so‘zlarni qayd eting.", 129, "Kalit so‘zlar kamina"),
    ("Tovushdan nomga", "Sharshara so‘zini uch qismda izohlang.", ["Ma’nosi balanddan shovullab tushadigan suv. Misol tuzaman.","Matn shar-shar tovushini suvning oqishiga bog‘laydi."], "Sharshara — balanddan tushadigan suv. Biz sharsharani tomosha qildik. Darslikda bu nom suv tovushiga taqlid bilan izohlanadi.", 128, "tepadan sharillab tushganda"),
    [
        ("Balanddan shovullab tushadigan suv qanday ataladi?", "sharshara", "Izohdagi suv va balanddan tushish belgilari javobni ko‘rsatadi.", 128, "balanddan shovullab tushadigan suv"),
        ("Sharshara so‘zining nomlanishida nima asos bo‘lgan?", ["Suv tovushi","Suv rangi","Tog‘ balandligi"], "Shar-shar oqayotgan suv ovozini eslatadi.", 128, "tepadan sharillab tushganda"),
        ("Qaysi jumla so‘zning gapda ishlatilishiga misol bo‘ladi?", ["Sharshara yonida to‘xtadik.","Tovushga taqlid.","Izoh va ma’no."], "Sharshara so‘zi to‘liq gapda ishlatilgan.", 128, "balanddan shovullab tushadigan suv"),
        ("Zimiston haqida ma’lumot izlashga qaysi savol mos?", ["Bu so‘zning ma’nosi qanday o‘zgargan?","Tog‘ qayerda?","Bugun soat necha?"], "Savol so‘zning tarixi haqida.", 129, "Kalit so‘zlar kamina"),
        ("«Tushinavering» shaklini tuzatib yozing.", "tushunavering", "Tushun asosidagi u saqlanadi.", 129, "ular ishtirokida 5 ta gap"),
    ])

practice(
    "Sinonim, istak va oshxona imlo daftari",
    ("Almashtirib tekshirish", "«So‘z shu ma’noni anglatadi» gapida anglatadi o‘rniga bildiradi so‘zini qo‘ysak, mazmun saqlanadi. Sinonimni tanlashda gapning tasdiq yoki inkor shaklini saqlang.", 130, "sinonimini aniqlang"),
    ("Oshxona lug‘ati", "Oshxonadagi yigirmata idish, jihoz va mahsulot nomini yozing. Har birini imlo lug‘atidan tekshiring. Tuzatilgan so‘zlar ostiga chizing. Ulardan biri qatnashgan istak gap tuzing.", 131, "20 ta narsa (idish, jihoz va mahsulotlar)"),
    ("Savoldan istakka", "«Bugun jamoamiz yutarmikan?» jumlasini istak gapga aylantiring.", ["So‘roq ma’nosini istak bilan almashtiraman.","Qani edi birikmasini va -sa shaklini tanlayman."], "Qani edi bugun jamoamiz yutsa.", 131, "istak gapga aylantirib"),
    [
        ("«Anglatmaydi»ning mos sinonimi qaysi?", ["bildirmaydi","bildiradi","so‘raydi"], "Bildirmaydi inkor ma’nosini saqlaydi.", 130, "sinonimini aniqlang"),
        ("«Chiroyli kalima» birikmasida kalima o‘rniga qaysi so‘z tushadi?", ["so‘z","kitob","uy"], "Kalima so‘z ma’nosida ishlatilgan.", 130, "chiroyli, yorug‘ kalima"),
        ("Istak gapni tanlang.", ["Qani edi tong otsa.","Tong otdimi?","Tong otdi."], "Qani edi va -sa orzuni bildiradi.", 131, "istak gapga aylantirib"),
        ("Yigirmata nomning yozilishi qaysi manbadan tekshiriladi?", ["Imlo lug‘atidan","Ob-havo jadvalidan","Telefon ro‘yxatidan"], "Imlo lug‘ati me’yoriy yozuvni ko‘rsatadi.", 131, "20 ta narsa (idish, jihoz va mahsulotlar)"),
        ("«Koshki uyimizda katta oshxona bo‘lsa» gapidan -sa qo‘shimchali kesimni yozing.", "bo‘lsa", "Bo‘l + sa istak gap kesimi bo‘lib kelgan.", 131, "istak gapga aylantirib"),
    ])

practice(
    "Joy nomlari siri. Taxmin va manba",
    ("O‘xshash tovush chalg‘itishi mumkin", "Sariosiyo nomi eshitilganda Osiyo qit’asi yodga tushishi mumkin. Darslikda nom tarkibidagi osiyo «tegirmon» deb izohlanadi. Ovozdagi o‘xshashlikni manba bilan tekshiring.", 132, "sar- bosh va osiyo - tegirmon"),
    ("40–60 so‘zli izlanish", "Bir joy nomini tanlang. Dastlabki taxminingizni, lug‘at yoki kitobdagi izohni va xulosangizni yozing. Manba nomini kiriting. Tayyor matndagi so‘zlar sonini tekshiring.", 134, "Joy nomlari siri"),
    ("Ikki nomni qiyoslash", "Matndagi G‘azalkent va Chiroqchi talqinlari nimasi bilan o‘xshash?", ["G‘azalkent izohida hazar qabilasi eslatilgan.","Chiroqchi izohida ham muallif urug‘ nomiga tayangan."], "Muallif ikkala nomni ham hududda yashagan jamoa nomi bilan bog‘laydi.", 133, "Joy nomi urug‘ nomidan"),
    [
        ("Matnda Sariosiyo tarkibidagi osiyo nimani anglatadi?", "tegirmon", "Bu izohda osiyo qit’a nomi sifatida kelmagan.", 132, "sar- bosh va osiyo - tegirmon"),
        ("Chiroqchi haqidagi matnda muallif qaysi talqinni asoslaydi?", ["Urug‘ nomidan kelib chiqqanini","Chiroq sotilishini","Qishloqning yangi ekanini"], "Muallif muqobil fikrlarni qiyoslab urug‘ nomiga to‘xtaladi.", 133, "Joy nomi urug‘ nomidan"),
        ("«Toponim»ning izohi qaysi?", ["Joy nomi","Kitob nomi","O‘simlik turi"], "Toponim joyga berilgan maxsus nomdir.", 134, "ma‘lumot olingan kitob"),
        ("Ma’lumot olingan kitob yoki film qanday ataladi?", "manba", "Ma’lumotning qayerdan olinganini manba ko‘rsatadi.", 134, "ma‘lumot olingan kitob"),
        ("Qaysi hajm 40–60 so‘zli matn talabiga mos?", ["52 so‘z","34 so‘z","70 so‘z"], "52 belgilangan oraliqda.", 134, "Joy nomlari siri"),
    ])

practice(
    "Kitob bilan sayohat va milliy oshxona",
    ("Lavhalar orasidagi bog‘lanish", "Qizil kitobli qizga ism bering. Qiz kitobni oladi, o‘qiydi, o‘zini kemada tasavvur qiladi. Shu lavhalarga o‘z yakuningizni qo‘shing. Qaysi voqea xayolida yuz berganini ayting.", 137, "Qahramonga ism tanlang"),
    ("Mustaqil mutolaa", "«Milliy oshxonaga sayohat» matnida osh so‘zining avvalgi va hozirgi qo‘llanishini qiyoslang. «Osh ichmoq» iborasini eski ma’noga tayangan holda izohlang. Yana bir taom nomining matnda berilgan tarixini yozing.", 138, "suyuq ovqatlar ham nazarda"),
    ("Hikoyaga sarlavha", "Qiz kitob o‘qib, dengizlarni ko‘z oldiga keltiradi. Qanday nom tanlaymiz?", ["Asosiy buyum kitob. Asosiy voqea xayoliy dengiz safari.","Sarlavhada ikkala belgini birlashtiraman."], "Kitobdan boshlangan dengiz safari.", 137, "Rasm va hikoyaga nom bering"),
    [
        ("«Madina kitobni ochdi. U kemani ko‘z oldiga keltirdi» matnida u kim?", "Madina", "Olmosh avvalgi gapdagi qahramonni bildiradi.", 137, "Qahramonga ism tanlang"),
        ("Hikoya nomi qanday tanlansa mazmunli bo‘ladi?", ["Asosiy voqeani anglatsa","Faqat sonlardan tuzilsa","Voqeaga aloqasi bo‘lmasa"], "Sarlavha voqeani eslatishi kerak.", 137, "Rasm va hikoyaga nom bering"),
        ("Darslikka ko‘ra, osh so‘zi avval yana qanday ovqatga nisbatan ishlatilgan?", ["Suyuq ovqatga","Faqat mevaga","Faqat shirinlikka"], "Osh avvallari pishirilgan yeguliklarni umumiy ifodalagan.", 138, "suyuq ovqatlar ham nazarda"),
        ("Hozir osh so‘zi ko‘pincha qaysi taomni anglatadi?", "palov", "Matnda hozirgi keng tarqalgan ma’no palov deb izohlangan.", 138, "suyuq ovqatlar ham nazarda"),
        ("Matnda shashlik nomining eski shakli qanday berilgan?", "shishlik", "Darslikdagi izohda shishlik shakli keltirilgan.", 141, "shishlik shaklida"),
    ])

practice(
    "Bob takrori. Jumla tahriri va so‘z topish",
    ("Ishonch darajasi", "«Taxminimcha, siz aniq yutasiz» jumlasida taxmin bilan qat’iy ishonch yonma-yon kelgan. Taxmin aytmoqchi bo‘lsangiz, aniq so‘zini olib tashlang. Qat’iy ishonch uchun taxminimcha so‘zini tushiring.", 142, "Taxminimcha, siz bu o‘yinda aniq"),
    ("Bob lug‘ati", "Krossvorddagi izohni o‘qib so‘zni toping. Qiyin so‘zlarni imlo lug‘atidan tekshiring. Javoblarni alifbo tartibida yozing. Har biridan bittadan gap tuzing.", 145, "yangi so‘zlaringizni alifbo tartibida"),
    ("Takrorni tahrir qilamiz", "«U asta va sekin harakat qilardi» jumlasini ixchamlang.", ["Asta va sekin bu gapda bir xil ma’noni bildiradi.","Birini va bog‘lovchisi bilan birga olib tashlayman."], "U sekin harakat qilardi.", 142, "U asta va sekin"),
    [
        ("«Taxminimcha, siz aniq yutasiz» gapida taxminni saqlash uchun qaysi so‘zni tushirasiz?", "aniq", "Aniq qat’iy ishonchni bildiradi.", 142, "Taxminimcha, siz bu o‘yinda aniq"),
        ("Darslikdagi izohga ko‘ra sigirning bir yoshga to‘lgan bolasi nima deyiladi?", "tana", "Bir yoshgacha buzoq, bir yoshga to‘lgach tana deb ataladi.", 145, "Sigirning bir yoshga to‘lgan bolasi"),
        ("Darslikda mushukning bolasiga berilgan nomni yozing.", "xumpar", "Bobning hayvon bolalari haqidagi matnida shu nom berilgan.", 145, "Mushukning bolasi"),
        ("Alifbo tartibidagi qatorni tanlang.", ["biya, tana, xumpar","tana, biya, xumpar","xumpar, tana, biya"], "B harfi t dan, t esa x dan oldin turadi.", 145, "yangi so‘zlaringizni alifbo tartibida"),
        ("Ortiqcha takrorsiz jumla qaysi?", ["U asta yurdi.","U asta va sekin yurdi.","U sekin va asta yurdi."], "Asta so‘zining o‘zi yurish tarzini bildiradi.", 142, "U asta va sekin"),
    ])

sys.exit(finish())
