"""5-sinf, 2-qism. Mutolaa sharhi va qahramonga maktub."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 16, "Mutolaa sharhi va qahramonga maktub",
      "grade5/g5p2-ch16-mutolaa-sharhi.json", first=73)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Kitobni tengdoshga tanitish",
    ("Qahramon nutqi", "Qahramonning aynan keltirilgan so‘zi qo‘shtirnoqqa olinadi. Kim aytganini muallif gapi bildiradi.", 144, "Ko‘chirma gap o‘zgalarning"),
    ("To‘rtinchi qadam", "Asar nomi, muallifi, muqovasi, nashri va hajmini qayd eting. Tengdoshni qiziqtiruvchi bir lavhani tanlab, qisqa tavsiya yozing. Mutolaani davom ettiring.", 145, "boshqa tengdoshlaringizga"),
    ("Tavsiyani boyitish", "“Yangi kitob”ni do‘stingizga qanday tanitasiz?", ["Muallif va sarlavhani ayting.","Voqeadan qiziqtiruvchi savol tuzing."], "Ulug‘bek Mustafoning “Yangi kitob” hikoyasini o‘qing. Nilufar nega dugonasidan ranjidi?", 143, "Muqovada nima aks etgani"),
    [
        ("Qahramonning aynan keltirilgan so‘zi nima deyiladi?", ["Ko‘chirma gap","Reja","Xulosa"], "So‘zlovchi nutqi o‘zgartirmay beriladi.", 144, "Ko‘chirma gap o‘zgalarning"),
        ("Aynan keltirilgan gap qaysi belgi ichiga olinadi?", ["Qo‘shtirnoq","Qavs","Ikki vergul"], "Qo‘shtirnoq nutq chegarasini bildiradi.", 144, "Ko‘chirma gap o‘zgalarning"),
        ("Nashr yilini nimadan bilasiz?", ["Kitobning nashr ma’lumotidan","Qahramon yoshidan","O‘qish vaqtidan"], "Kitob chiqqan yil nashr ma’lumotida yoziladi.", 143, "Muqovada nima aks etgani"),
        ("Tavsiyaning maqsadi nima?", ["Mutolaaga qiziqtirish","Kitobni yashirish","Hamma sahifani ko‘chirish"], "Tengdosh asarga qiziqishi kerak.", 145, "boshqa tengdoshlaringizga"),
        ("“Nilufar, meni kechir”da kimga murojaat qilingan?", ["Nilufarga","Sevinchga","Dildora opaga"], "Undalma suhbatdosh nomini bildiradi.", 144, "Ko‘chirma gap o‘zgalarning"),
    ])

practice(
    "Kitob “tabiblari” va mutolaa sharhi",
    ("Ko‘chma nom", "Restavrator shikastlangan kitobni tiklaydi. Muallif uning ishini davolashga o‘xshatib, uni kitob “tabibi” deb ataydi.", 146, "nodir kasb sohiblari"),
    ("Beshinchi qadam", "Guruhda sharh jadvali oching. Qahramonlar, hayajonli lavhalar, taassurot, saboq, tavsiya, lug‘at va qahramonga maktub uchun joy ajrating.", 148, "Asardan olingan hayotiy saboq"),
    ("Kalit so‘z", "“Issiqlik energiyasi” va “maxsus apparat” iboralariga qarab kichik sarlavha tanlang.", ["Ikkala ibora ham ta’mir jarayoniga tegishli.","Usulni ajratib ko‘rsating."], "Issiqlik yordamida kitobni tiklash.", 147, "issiqlik energiyasi"),
    [
        ("Kitob “tabibi” kim?", ["Restavrator","Sotuvchi","Kitobxon"], "Restavrator zarar ko‘rgan asarni tiklaydi.", 146, "nodir kasb sohiblari"),
        ("“Tabib” qanday ma’noda ishlatilgan?", ["Ko‘chma","O‘z ma’nosida","Son ma’nosida"], "Kitobni tiklash davolashga o‘xshatiladi.", 146, "nodir kasb sohiblari"),
        ("Matnda issiqlik usuli ko‘proq qaysi kitob uchun berilgan?", ["Toshbosma","Elektron","Ovozli"], "Toshbosma sahifalari haqida so‘z boradi.", 147, "issiqlik energiyasi"),
        ("“Men kitobni ehtiyot qilishni o‘rgandim” qaysi ustunga mos?", ["Hayotiy saboq","Muallif ismi","Nashr yili"], "O‘quvchi o‘rganganini aytgan.", 148, "Asardan olingan hayotiy saboq"),
        ("“Restavrator”ning izohini qayerga yozasiz?", ["Lug‘atga","Muqovaga","Nashr sanasiga"], "Notanish so‘zlar izohi lug‘atga kiradi.", 148, "Asardan olingan hayotiy saboq"),
    ])

practice(
    "Kalit so‘zdan kichik sarlavhaga",
    ("Kichik sarlavha", "Matnning bir qismiga nom tanlaganda shu qismni boshqalaridan ajratadigan kalit so‘zlarni izlang. “Kitob” umumiy, “tabiiy eritma” esa usulni bildiradi.", 149, "kichik sarlavhalarni"),
    ("Qiyoslash", "Restavrator va jarroh ishida aniqlik hamda ehtiyotkorlik nega kerakligini ikki gap bilan tushuntiring. Restavratorga o‘zingiz ham bir o‘xshatish toping.", 149, "aynan jarrohlarga"),
    ("Ko‘prik obrazi", "Kitobni tiklovchilar qanday qilib ikki davrni bog‘laydi?", ["Qadimgi qo‘lyozmada o‘tmish bilimlari bor.","Tiklangan kitobni keyingi avlod o‘qiy oladi."], "Ular o‘tmish merosini kelajak avlodga yetkazadi.", 149, "o‘rtasidagi ko‘prik"),
    [
        ("“Eritma, suv, qog‘oz” kalitlariga qaysi sarlavha mos?", ["Tabiiy eritma bilan tiklash","Kitob savdosi","Muallif hayoti"], "Eritma usulni ajratib turadi.", 149, "kichik sarlavhalarni"),
        ("“Harorat, apparat” qaysi jarayonga ishora qiladi?", ["Issiqlik bilan tiklash","She’r yodlash","Kitob tanlash"], "Harorat issiqlikka tegishli.", 149, "kichik sarlavhalarni"),
        ("“Ko‘prik” bu yerda nimani bildiradi?", ["Davrlar bog‘lanishini","Daryo kengligini","Kitob vaznini"], "Meros avlodlarni bog‘laydi.", 149, "o‘rtasidagi ko‘prik"),
        ("Jarrohga qiyoslashga mos belgi qaysi?", ["Nozik ishda aniqlik","Bir xil ish joyi","Bir xil kiyim"], "Qiyos vazifadagi o‘xshashlikka tayangan.", 149, "aynan jarrohlarga"),
        ("Tanlangan sarlavhani nima bilan asoslash mumkin?", ["Parchadagi kalit so‘zlar bilan","Varaq rangi bilan","Satrlar soni bilan"], "Sarlavha mazmunni ifodalaydi.", 149, "kichik sarlavhalarni"),
    ])

practice(
    "Takror fikrlar va jonli tasvir",
    ("Umumlashtirish", "Bir xil mazmundagi fikrlarni bitta aniq gapga birlashtiring. Alohida tafsilotni saqlang. Bu sharhni ixcham qiladi.", 150, "takror fikrlarni umumlashtiring"),
    ("Oltinchi qadam", "Kitobni tiklash haqidagi matndan uch xulosa yozing. Guruh sharhidagi takrorlarni birlashtiring. Tanlangan qahramon yoki voqeani chizing va taqlid so‘z bilan tasvirlang.", 150, "olgan 3 ta xulosangizni"),
    ("Ikki belgi", "“Eshik qars etdi, chiroq yilt etdi”ni tahlil qiling.", ["Qars quloq bilan eshitiladi.","Yilt ko‘z bilan seziladi."], "Qars tovushga, yilt holatga taqliddir.", 151, "Taqlid so‘zlar ishtirokida"),
    [
        ("“U mehribon. U boshqalarga mehr ko‘rsatadi”ni ixchamlang.", ["U mehribon.","U jahldor.","U kutdi."], "Ikki gap bir fikrni takrorlagan.", 150, "takror fikrlarni umumlashtiring"),
        ("Matndan nechta xulosa so‘raladi? Raqam yozing.", "3", "Uchta alohida xulosa yoziladi.", 150, "olgan 3 ta xulosangizni"),
        ("Ovozga taqlidni tanlang.", ["qars","yilt","yal-yal"], "Qars eshitiladigan tovush.", 151, "Taqlid so‘zlar ishtirokida"),
        ("“Yulduz ... etdi”da yorug‘likni qaysi so‘z ifodalaydi?", ["yilt","qars","miyov"], "Yilt bir lahza ko‘rinishni bildiradi.", 151, "Taqlid so‘zlar ishtirokida"),
        ("Sharh uchun nimani chizish mos?", ["Asardagi voqeani","Tasodifiy bezakni","Bet raqamini"], "Tasvir asar mazmuniga bog‘lanadi.", 150, "takror fikrlarni umumlashtiring"),
    ])

practice(
    "Qahramonga maktub va kitob sarguzashti",
    ("Kalit so‘zlar bilan hikoya", "Boshlanishda kim va qayerda ekanini ayting. So‘ng nima bo‘lganini va voqea qanday tugaganini yozing. Sarlavha asosiy voqeaga mos bo‘lsin.", 153, "Har bir holat uchun"),
    ("Yettinchi qadam", "Sharhdagi so‘z va gap xatolarini tuzating. Qahramonga murojaat qilib, uning bir qarorini eslating va maslahat bering. Mutolaani davom ettiring.", 152, "asar qahramonlaridan biriga"),
    ("Ijodiy yakun", "Kutubxonadan ko‘chaga chiqqan kitob haqida o‘z yakuningizni tuzing.", ["Qahramonning istagini belgilang.","Istak qanday amalga oshganini ayting."], "Kitob o‘quvchi izlardi. Uni topgan bola ertakni do‘stlariga o‘qib berdi.", 153, "voqea nima bilan tugaganini"),
    [
        ("Qahramonga xatni qanday boshlash mumkin?", ["Aziz Sevinch!","Mundarija","Nashr yili"], "Xat murojaatdan boshlanishi mumkin.", 152, "asar qahramonlaridan biriga"),
        ("Qaysi tavsiya Sevinchga mos?", ["Varaqlarni asra.","Sahifani yirt.","Kitobni yashir."], "Maslahat hikoyadagi muammoga tegishli.", 152, "asar qahramonlaridan biriga"),
        ("“Kutubxona, kitob” juftligi nimani bildiradi?", ["Joy va qahramonni","Vaqt va sonni","Sabab va bahoni"], "Kutubxona joy, kitob hikoya qahramoni.", 153, "Har bir holat uchun"),
        ("Yakun qaysi savolga javob beradi?", ["Natija nima bo‘ldi?","Avval kim bor edi?","Voqea qayerda boshlandi?"], "Yakun oqibatni ko‘rsatadi.", 153, "voqea nima bilan tugaganini"),
        ("Mushuk ovoziga taqlidni to‘g‘ri yozing.", "miyov", "Adabiy yozuvda miyov shakli ishlatiladi.", 152, "asar qahramonlaridan biriga"),
    ])

sys.exit(finish())
