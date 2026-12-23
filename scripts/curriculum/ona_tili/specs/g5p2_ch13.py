"""5-sinf, 2-qism. Taqdimot va ijodiy matn."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g5-p2", 13, "Taqdimot va ijodiy matn",
      "grade5/g5p2-ch13-taqdimot-ijod.json", first=61)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Nusratjonning sinovi",
    ("Voqealar zanjiri", "Hikoyani maqsad, to‘siq, harakat va natija bo‘yicha qayta ayting. Nusratjon tanlovga intiladi, buyumlari sinadi, u yana mehnat qiladi.", 108, "Qanot qoqqan orzular"),
    ("Qahramon tilidan", "Hushtaklari singan bolaga nima degan bo‘lardingiz? Uning nomidan ustoziga ikki gap yozing. Voqea va hisni alohida ifodalang.", 110, "Hushtaklari sinib qolgan"),
    ("Xavotir sababi", "Nega kechikkanini eshitgan bola bobosini eslaydi?", ["Bobosi uning yutug‘ini ko‘rishni istagan.","Nusratjon bu umidni oqlamoqchi."], "U bobosining ko‘ngli qolishidan xavotirlangan.", 109, "Bobom mening yutug‘imni"),
    [
        ("Nusratjon qaysi tanlovga qiziqdi?", ["Yosh hunarmand","Yosh kitobxon","Yosh bastakor"], "Tanlov hunarmandchilikka oid.", 108, "Qanot qoqqan orzular"),
        ("Qaysi voqea to‘siq bo‘ldi?", ["Hushtaklar sindi.","Ustoz yordam berdi.","Bola o‘rin oldi."], "Singan buyumlarni qayta yasash kerak edi.", 110, "Hushtaklari sinib qolgan"),
        ("Nusratjon kimning umidini o‘yladi?", ["Bobosining","Notanish kishining","Hakamning"], "Bola bobosini tilga oladi.", 109, "Bobom mening yutug‘imni"),
        ("Ustozning yordami nimada ko‘rindi?", ["Bolani tanlovga olib bordi.","Buyumlarni o‘zi yasadi.","Tanlovni bekor qildi."], "Ravshan aka shogirdini olib yo‘lga chiqdi.", 109, "Bobom mening yutug‘imni"),
        ("Yakuniy natijani belgilang.", ["Birinchi o‘rin","Ikkinchi o‘rin","Ishtirok etolmadi"], "Nusratjon keyingi bosqichga ham yo‘llanma oldi.", 109, "Bobom mening yutug‘imni"),
    ])

practice(
    "Haftalik jadvaldan taqdimotga",
    ("Jadval tuzish", "Maqsadni yozing. Har kun uchun bajarib bo‘ladigan aniq vazifa belgilang. “Mashq qilaman” o‘rniga “Dushanba kuni ikki misra yodlayman” deb yozing.", 111, "Unga kunlik ishlaringizni"),
    ("Oltinchi qadam", "Orzu, imkoniyat, reja, oila tavsiyalari va haftalik jadvalni bir taqdimotga yig‘ing. Nusratjon singari ijodkorga xos fazilatni dalil bilan ayting.", 113, "1-5-bosqichlarda bajarib"),
    ("Muddatni rejalash", "Ko‘rgazmaga kechikmaslik uchun ishni qanday bo‘lasiz?", ["Avval topshirish kunini yozing.","Tayyorlash va tekshirishga alohida kun ajrating."], "Dushanba buyum yasayman, payshanba tekshiraman, juma topshiraman.", 112, "Musobaqaga kechikkanini"),
    [
        ("Qaysi yozuv kunlik vazifa?", ["Seshanba besh bet o‘qiyman.","Olim bo‘lmoqchiman.","Kitoblar ko‘p."], "Kun va bajariladigan ish aniq.", 111, "Unga kunlik ishlaringizni"),
        ("Oltinchi bosqichda nima tayyorlanadi?", ["Taqdimot","Yangi lug‘at","Tanlov nizomi"], "Avvalgi besh bosqich natijalari jamlanadi.", 113, "1-5-bosqichlarda bajarib"),
        ("Nusratjon ijodkorligiga nima dalil?", ["Loydan turli buyumlar yasashi","Kechikishi","Xavotir olishi"], "Buyum yaratish ijodkorlikni ko‘rsatadi.", 113, "1-5-bosqichlarda bajarib"),
        ("Kulolchilikda qaysi ish quritishdan keyin keladi?", ["Qurigan buyumni taroshlash","Loy qorish","Dastlabki shakl berish"], "Taroshlash uchun buyum qurigan bo‘ladi.", 113, "1-5-bosqichlarda bajarib"),
        ("Vazifaga muddat qo‘yish nimaga yordam beradi?", ["Kechikmaslikka","Maqsadni unutishga","Ishni yashirishga"], "Jadvalga qarab vaqtni taqsimlash mumkin.", 112, "Musobaqaga kechikkanini"),
    ])

practice(
    "Qurbaqalar musobaqasidan xulosa va nutq rejasi",
    ("Xulosa chiqarish", "Qurbaqalar minoraga chiqish uchun bellashadi. Biri boshqalarning ishonchsiz gaplariga chalg‘imay cho‘qqiga yetadi. Xulosa voqeadan kelib chiqsin.", 117, "G‘olib bo‘lishni istasangiz"),
    ("Yettinchi bosqich", "Nutq uchun to‘rtta band yozing. Orzungizni ayting, rejangizni tushuntiring, amal qiladigan qoidalarni sanang va haftalik jadvalni sharhlang.", 118, "Kelajakdagi orzularingiz"),
    ("Savol tuzish", "“Nusratjon hovliga chiqdi” gapida joyni so‘rang.", ["“Hovliga” yo‘nalishni bildiradi.","Uning o‘rniga so‘roq olmoshini qo‘ying."], "Nusratjon qayerga chiqdi?", 116, "Darak gaplarni so‘roq"),
    [
        ("“Ustozidan eshitdi”da shaxsni qanday so‘raysiz?", ["Kimdan?","Qachon?","Qancha?"], "Chiqish kelishigi saqlanadi.", 116, "Darak gaplarni so‘roq"),
        ("Qaysi xulosa hikoyaga mos?", ["Maqsadga intilishda davom eting.","Shubha eshitsangiz qayting.","Musobaqani boshlamang."], "G‘olib urinishni to‘xtatmagan.", 117, "G‘olib bo‘lishni istasangiz"),
        ("Musobaqada nima qilish kerak edi?", ["Minoraga birinchi chiqish","Suvga birinchi tushish","Tezroq suzish"], "Shart minora cho‘qqisiga yetish edi.", 118, "Kelajakdagi orzularingiz"),
        ("Nutqning dastlabki bandi qaysi?", ["Kelajakdagi orzu","Haftalik jadval","Tinglovchi bahosi"], "Rejani tushunish uchun maqsad avval aytiladi.", 118, "Kelajakdagi orzularingiz"),
        ("Haftalik jadvalni qaysi gap sharhlaydi?", ["Juma kuni o‘qiganlarimni takrorlayman.","Men kitobsevarman.","O‘qish foydali."], "Kun va vazifa bog‘langan.", 118, "Kelajakdagi orzularingiz"),
    ])

practice(
    "Loyihani taqdim etish va tinglovchi fikri",
    ("Ixcham taqdimot", "Maqsad, reja, qoidalar va haftalik ishni qisqa gaplarda tushuntiring. Bir fikrni takrorlash o‘rniga aniq misol qo‘shing.", 119, "loyihangizni taqdim eting"),
    ("Tinglovchi vazifasi", "Sinfdoshingiz nutqining ikki kuchli jihatini yozing. Bir kamchilikni aniq tavsiya bilan tushuntiring. Ishlatilgan kishilik olmoshlarini qayd eting.", 119, "yoqqan ikki jihatini"),
    ("Olmosh kimni bildiradi?", "“Men reja tuzdim. Biz uni oilada muhokama qildik.”", ["Yakka so‘zlovchini toping.","Keyin oila bilan bajarilgan ishni belgilang."], "Men so‘zlovchini, biz so‘zlovchi va uning oilasini bildiradi.", 119, "Qaysi kishilik olmoshlaridan"),
    [
        ("Qaysi ifoda ixcham?", ["Har kuni o‘n bet o‘qiyman.","Men, demak, men o‘qiyman.","O‘qish, ya’ni o‘qish kerak."], "Miqdor va amal bir gapda aytilgan.", 119, "loyihangizni taqdim eting"),
        ("Nechta yoqqan jihat aytiladi? Raqam yozing.", "2", "Topshiriqda ikkita jihat so‘raladi.", 119, "yoqqan ikki jihatini"),
        ("Qaysi tavsiya aniq?", ["Jadvalga mashq kunini kiriting.","Yaxshiroq qiling.","Boshqacha bo‘lsin."], "Nimani o‘zgartirish aytilgan.", 119, "yoqqan ikki jihatini"),
        ("So‘zlovchi va jamoasini bildiradigan olmoshni yozing.", "biz", "Birinchi shaxs ko‘plik shakli.", 119, "Qaysi kishilik olmoshlaridan"),
        ("Qaysi ish taqdimotni yakunlaydi?", ["Natijani sinfga tushuntirish","Daftar tanlash","Ilk orzuni o‘ylash"], "Tayyor material sinf bilan ulashiladi.", 119, "loyihangizni taqdim eting"),
    ])

practice(
    "Bolalik haqida matn rejasi",
    ("Maqolning vazifasi", "Maqol fikrni dalillaydi va ta’sirini oshiradi. Vaqtni qadrlash haqida yozsangiz, “Vaqting ketdi, naqding ketdi” maqoli mos keladi.", 120, "Maqollar fikrni boyitish"),
    ("Uch bosqich", "Avval bolalik, bugungi imkoniyat va kelajak haqida reja yozing. Keyin kirish jumlasini tanlang. So‘ng ikkinchi va uchinchi qismlarga boshlanma tuzing.", 121, "Matn uchun reja tuzib"),
    ("Qismlar orasida bog‘lanish", "Bugungi imkoniyatni kelajak bilan bog‘lang.", ["Bir mashg‘ulotni ayting.","U qaysi orzuga yordam berishini ko‘rsating."], "Bugun musiqa maktabida o‘qiyman. Kelajakda bastakor bo‘lmoqchiman.", 121, "ikkinchi va uchinchi"),
    [
        ("“Vaqting ketdi, naqding ketdi” qaysi mavzuga mos?", ["Vaqt qadri","Tabiat ranglari","Sayil joyi"], "Boy berilgan vaqt qadrli ekani ta’kidlanadi.", 120, "Maqollar fikrni boyitish"),
        ("Maqol nima uchun ishlatiladi?", ["Fikrni asoslash uchun","Satrlarni sanash uchun","Ismlarni almashtirish uchun"], "Maqol umumlashgan tajriba beradi.", 120, "Maqollar fikrni boyitish"),
        ("Matn uchun avval nima tuziladi?", "reja", "Reja qismlarni tartiblaydi.", 121, "Matn uchun reja tuzib"),
        ("Kelajak haqidagi qismga qaysi gap mos?", ["Olim bo‘lishni orzu qilaman.","Kecha qor yog‘di.","Hovlimiz keng."], "Orzu kelajakni ko‘rsatadi.", 121, "ikkinchi va uchinchi"),
        ("Bolalik xotirasini boshlovchi gapni tanlang.", ["Ilk maktab kunim yodimda.","Hujjatga imzo qo‘ying.","Suvni aralashtiring."], "Xotira shaxsiy voqeadan boshlanadi.", 121, "Matn uchun reja tuzib"),
    ])

sys.exit(finish())
