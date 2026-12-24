"""Ona tili 7-sinf, 11-mavzu: Fizika hayotni yengillashtiradi (PDF 104–113)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, pic, rule, start, txt  # noqa: E402

start("ona-uz-g7-p1", 11, "Fizika hayotni yengillashtiradi", "grade7/g7-ch11-fizika.json", first=20)

D = "ona-tili-7/"
pomidorlar = pic(D + "p104-pomidorlar.webp", 104, "375,409,531,562", raw=True)
pufak = pic(D + "p104-sovun-pufagi.webp", 104, "71,586,247,757", raw=True)
bolta = pic(D + "p105-bolta.webp", 105, "341,71,519,316", raw=True)
botqoq = pic(D + "p105-botqoq.webp", 105, "42,337,224,554", raw=True)
olim = pic(D + "p107-olim.webp", 107, "0,412,595,842", raw=True)
atom = pic(D + "p110-atom.webp", 110, "71,560,547,757", raw=True)
velosiped = pic(D + "p111-issiqlik.webp", 111, "55,122,500,389", raw=True)
safar = pic(D + "p112-tog-safari.webp", 112, "100,104,530,717", raw=True)
deformatsiya = pic(D + "p113-deformatsiya.webp", 113, "40,333,522,758", raw=True)

# 20 ─ Uyushiq bo‘laklar va tinish belgilari
lesson(
    "Uyushiq bo‘laklar va tinish belgilari",
    figures=[pomidorlar, pufak, bolta, botqoq, atom],
    cards=[
        rule("Uyushiq bo‘laklarning belgilari",
             "Uyushiq bo‘laklar: 1) **bir xil so‘roqqa** javob bo‘ladi; 2) **bir xil gap bo‘lagi** vazifasini "
             "bajaradi; 3) **sanash ohangi** bilan aytiladi. Ular vergul, **va, bilan, ham, -u, -yu** vositalari "
             "bilan bog‘lanadi: oyoq tagi, botqoq tubi; sayyoralar-u yulduzlar.",
             106, "Bir xil so‘roqqa javob bo‘ladi Bir xil gap bo‘lagi vazifasini bajaradi Sanash ohangi bilan aytiladi"),
        rule("Vergulning qo‘llanishi",
             "Vergul: 1) **uyushiq bo‘laklar** orasida; 2) **qo‘shma gap** tarkibidagi sodda gaplar orasida; "
             "3) **kirish so‘zlarni** ajratish uchun qo‘yiladi.",
             106, "qo‘shma gap tarkibidagi sodda gaplar orasida kirish so‘zlarni ajratish uchun"),
        card("Tire va -lar qo‘shimchasi",
             "Tire izohlash uchun qo‘yiladi: olamning asosi **–** fizik qonuniyatlarni o‘rganishimiz kerak "
             "(= asosi bo‘lgan). Uyushiq bo‘laklarda ko‘plik va kelishik qo‘shimchasi oxirgisiga qo‘shilishi "
             "mumkin: formula, gipoteza-yu, teorema**lar**ni.",
             110, "uchun avvalo uning asosi bo‘lgan fizik qonuniyatlarni o‘rganishimiz kerak", fig="p110-atom"),
        card("Fizika savol-javoblarda",
             "Pishgan pomidor og‘irroq — suvga solinsa cho‘kadi, xomi qalqib chiqadi. Sovun pufagidagi iliq havo "
             "yengil, sovigach pufak pastlaydi. Botqoqdan oyoqni tortishda atmosfera bosimini ham yengish kerak. "
             "Metall issiqlikni tez o‘tkazgani uchun yog‘ochdan sovuqroq tuyuladi.",
             105, "chunki ularning harorat o‘tkazuvchanligi turlicha",
             figs=["p104-pomidorlar", "p104-sovun-pufagi", "p105-bolta", "p105-botqoq"]),
    ],
    examples=[
        ex("Uyushiq bo‘laklarni topamiz",
           "«...inson nafaqat yopishqoq balchiq qarshiligini, balki atmosfera bosimini ham yengishi kerak.» "
           "Qaysi bo‘laklar uyushgan?",
           ["Ikkalasi ham «nimani?» so‘rog‘iga javob beradi.", "Ikkalasi ham «yengishi kerak»ka bog‘langan."],
           "balchiq qarshiligini, atmosfera bosimini — uyushiq to‘ldiruvchilar", 105,
           "nafaqat yopishqoq balchiq qarshiligini, balki atmosfera bosimini ham yengishi kerak"),
    ],
    qs=[
        ch("Uyushiq bo‘laklar qanday ohang bilan aytiladi?",
           ["sanash ohangi", "so‘roq ohangi", "undov ohangi", "buyruq ohangi"],
           ["Uyushiq bo‘laklar sanash ohangi bilan aytiladi."],
           106, "Sanash ohangi bilan aytiladi"),
        ch("Uyushiq bo‘laklar haqida qaysi fikr to‘g‘ri?",
           ["bir xil so‘roqqa javob beradi", "har xil so‘roqqa javob beradi", "doim ega bo‘ladi",
            "faqat bitta so‘zdan iborat"],
           ["Ular bir xil so‘roqqa javob bo‘ladi va bir xil vazifani bajaradi."],
           106, "Bir xil so‘roqqa javob bo‘ladi"),
        ch("Qaysi biri uyushiq bo‘laklarni bog‘lovchi vosita emas?",
           ["tire", "va", "bilan", "-yu"],
           ["Darslikdagi vositalar: vergul, bilan, ham, -u, -yu, va."],
           106, "(vergul) bilan ham -u, -yu va"),
        ch("Vergul qaysi o‘rinda qo‘yilmaydi?",
           ["ega bilan kesim orasida", "uyushiq bo‘laklar orasida", "qo‘shma gap qismlari orasida",
            "kirish so‘zdan keyin"],
           ["Vergul uyushiq bo‘laklar, qo‘shma gap qismlari orasida va kirish so‘zlarni ajratishda qo‘yiladi."],
           106, "uyushiq bo‘laklar orasida qo‘shma gap tarkibidagi sodda gaplar orasida"),
        ch("«sayyoralar-u yulduzlar» birikmasida uyushiq bo‘laklar qaysi vosita bilan bog‘langan?",
           ["-u yuklamasi", "va bog‘lovchisi", "vergul", "bilan ko‘makchisi"],
           ["-u chiziqcha bilan qo‘shilgan."],
           107, "sayyoralar-u yulduzlar, bulutlar-u vulqonlar"),
        ch("«...formula, gipoteza-yu, teoremalarni...» -lar qo‘shimchasi qaysi so‘zlarga tegishli?",
           ["uchala uyushiq bo‘lakka", "faqat «teorema»ga", "faqat «formula»ga", "hech biriga"],
           ["Qo‘shimcha oxirgi uyushiq bo‘lakka qo‘shilib, hammasiga tegishli bo‘ladi."],
           110, "biz qandaydir murakkab formula, gipoteza-yu, teoremalarni"),
        ch("Nega pishgan pomidorlar suvda idish tubiga cho‘kadi?",
           ["og‘irroq bo‘lgani uchun", "yengilroq bo‘lgani uchun", "rangi qizil bo‘lgani uchun",
            "suv iliq bo‘lgani uchun"],
           ["Og‘irlikdagi farq sabab pishganlari cho‘kadi."],
           104, "Og‘irlikdagi farqi sabab pishgan pomidorlar idish tubiga cho‘kadi"),
        ch("Nega metall yog‘ochga nisbatan sovuq tuyuladi?",
           ["harorat o‘tkazuvchanligi turlicha — metall issiqlikni tez o‘tkazadi", "metall har doim sovuqroq bo‘ladi",
            "yog‘och issiqlik chiqaradi", "metall og‘irroq"],
           ["Ularning harorat o‘tkazuvchanligi turlicha."],
           105, "chunki ularning harorat o‘tkazuvchanligi turlicha"),
    ],
)

# 21 ─ Ilmiy atamalar va ilmiy-ommabop matn
lesson(
    "Ilmiy atamalar va ilmiy-ommabop matn",
    figures=[olim, velosiped, safar, deformatsiya],
    cards=[
        rule("Fizik qoida: deformatsiya",
             "**Deformatsiya** deb tashqi kuch ta’sirida jismlar shakli va o‘lchamining o‘zgarishiga aytiladi: "
             "egilgan qoshiq, yuk ostida bukilgan taxta, yo‘l chetidagi o‘pirilish, urilgan mashina eshigi.",
             113, "Deformatsiya deb tashqi kuch ta‘sirida jismlar shakli va o‘lchamining o‘zgarishiga aytiladi",
             fig="p113-deformatsiya"),
        card("Ilmiy atamalar",
             "**formula** — qonun yoki hodisani ifodalovchi aniq, qisqa ta’rif, belgilar birikmasi; **gipoteza** — "
             "hali isbotlanmagan ilmiy taxmin, faraz; **teorema** — mantiqiy mushohada bilan isbotlanadigan "
             "tasdiq; **qonun** — hodisalar o‘rtasidagi barqaror bog‘lanish; **tizim** — o‘zaro bog‘liq narsalar "
             "majmui. **Kvant mexanikasi** — juda kichik zarralar qonuniyatini, **kosmologiya** — koinot tuzilishini "
             "o‘rganadi.",
             108, "hali tajribada sinalmagan, isbot qilinmagan ilmiy taxmin, faraz"),
        card("Ikki tuxum tajribasi",
             "Xom va qaynatilgan tuxumni aylantirib, to‘xtating: qaynatilgani shu zahoti to‘xtaydi, xomi esa "
             "to‘xtashni «istamaydi» — ichidagi suyuqlik aylanishda davom etadi. Bu — impuls momenti saqlanish "
             "qonuni. Fizika qiyin fan emas, u hayotimizni yengillashtiradi.",
             107, "Qaynatilgan tuxum shu zahoti to‘xtab qoladi", fig="p107-olim"),
        card("Cho‘l va tog‘ safari",
             "Cho‘lda tabiiy matodan qavat-qavat kiyim kiyish kerak: tabiiy tolalar orasidagi havo issiqlikni kam "
             "o‘tkazadi va tana qizib ketmaydi. Tog‘ safari uchun ham narsalarni fizik bilimlarga tayanib tanlash "
             "lozim.",
             111, "Tabiiy matolardan tikilgan kiyimlar orasidagi havo esa issiqlikni kam o‘tkazadi",
             figs=["p111-issiqlik", "p112-tog-safari"]),
    ],
    examples=[
        ex("Atamani izohlaymiz",
           "«Hali tajribada sinalmagan, isbot qilinmagan ilmiy taxmin» qaysi atamaning izohi?",
           ["Isbotlangan tasdiq — teorema.", "Isbotlanmagan taxmin — gipoteza."],
           "gipoteza", 108, "hali tajribada sinalmagan, isbot qilinmagan ilmiy taxmin, faraz"),
    ],
    qs=[
        ch("Deformatsiya nima?",
           ["tashqi kuch ta’sirida jism shakli va o‘lchamining o‘zgarishi", "jismning qizishi",
            "jismning harakat tezligi", "jismning og‘irligi"],
           ["Deformatsiya — shakl va o‘lchamning o‘zgarishi."],
           113, "Deformatsiya deb tashqi kuch ta‘sirida jismlar shakli"),
        ch("«Qat’iy mantiqiy mushohada bilan isbotlanadigan tasdiq» qaysi atama?",
           ["teorema", "gipoteza", "formula", "tizim"],
           ["Teorema isbotlanadi."],
           108, "qat‘iy mantiqiy mushohada bilan isbotlanadigan tasdiq"),
        ch("«Kosmologiya» nimani o‘rganadi?",
           ["koinotning tuzilishi va rivojlanishini", "juda kichik zarralarni", "tirik organizmlarni",
            "yer qatlamlarini"],
           ["Kosmologiya — koinot haqidagi fan."],
           108, "koinotning tuzilishi va rivojlanishini o‘rganuvchi fan"),
        ch("«Kvant mexanikasi» nimani o‘rganadi?",
           ["juda kichik o‘lchamli zarralar qonuniyatini", "koinot tuzilishini", "mashinalar tuzilishini",
            "ob-havoni"],
           ["Kvant mexanikasi — juda kichik zarralar haqida."],
           108, "fizikaning juda kichik o‘lchamli zarralar qonuniyatini o‘rganuvchi bo‘limi"),
        ch("«Qonun» atamasining izohi qaysi?",
           ["hodisalar o‘rtasidagi hamisha mavjud barqaror bog‘lanish", "isbotlanmagan taxmin",
            "belgilar birikmasi", "aylanish o‘qi"],
           ["Qonun — barqaror bog‘lanish, munosabat."],
           108, "hamisha mavjud bo‘lgan barqaror bog‘lanish, munosabat"),
        ch("Ikki tuxum tajribasida nima uchun xom tuxum darrov to‘xtamaydi?",
           ["ichidagi suyuqlik aylanishda davom etadi", "u og‘irroq", "qobig‘i qalinroq", "u sovuq"],
           ["Faqat qobig‘ini to‘xtatdingiz, ichidagi suyuqlik aylanmoqda."],
           107, "ichidagi suyuqlik hamon aylanishda davom etmoqda"),
        ch("Tajriba qaysi qonunni ko‘rsatadi?",
           ["impuls momenti saqlanish qonunini", "Arximed qonunini", "Om qonunini", "butun olam tortishish qonunini"],
           ["Bu ichki impuls momenti saqlanish qonunining namoyon bo‘lishi."],
           107, "Bu ichki impuls momenti saqlanish qonunining"),
        ch("Cho‘lda qanday kiyim kiyish ma’qul?",
           ["tabiiy matodan qavat-qavat kiyim", "sintetik yupqa kiyim", "faqat qora kiyim", "kiyimsiz yurish"],
           ["Tabiiy tolalar orasidagi havo issiqlikni kam o‘tkazadi."],
           111, "cho‘lda tabiiy matodan qavat-qavat kiyim kiyib yurish"),
        txt("Matn muallifi fizikani qanday fan deb ataydi? «Fizika hayotimizni ... fan» (bitta so‘z yozing)",
            "yengillashtiruvchi", ["u hayotimizni yengillashtiruvchi fandir."],
            108, "u hayotimizni yengillashtiruvchi fandir"),
    ],
)

sys.exit(finish())
