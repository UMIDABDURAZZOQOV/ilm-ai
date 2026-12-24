"""6-sinf, 1-qism. Hikmat, sayohat va peshlavhalar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 10, "Hikmat, sayohat va peshlavhalar",
      "grade6/g6-ch10-hikmat-sayohat.json", first=46)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Hadis va sharhni farqlash",
    ("Aynan yoki mazmunan", "Ko‘chirma gap birovning so‘zlarini aynan beradi. O‘zlashtirma gap o‘sha fikrni so‘zlovchining o‘z iboralari bilan yetkazadi. Shaxs shakli moslashadi.", 143, "Birovning aynan keltirilgan"),
    ("Sharhga tayaning", "Darslik sharhida “hasad” ayni parchada havas ma’nosida tushuntirilgan. Birovdagi bilimga havas qilish va uning yutug‘i yo‘qolishini istash o‘rtasidagi farqni yozing.", 144, "havas qilish ma‘nosida"),
    ("O‘zlashtirib aytish", "“Men bilimimni ulashaman”, dedi ustoz. Mazmunini muallif tilidan ayting.", ["Men so‘zi ustozni anglatadi.","Fe’l shaklini moslang."], "Ustoz o‘z bilimini ulashishini aytdi.", 143, "Birovning aynan keltirilgan"),
    [
        ("Aynan keltirilgan nutq nima?", ["Ko‘chirma gap","Sarlavha","Xatboshi"], "Birovning so‘zlari saqlanadi.", 143, "Birovning aynan keltirilgan"),
        ("“O‘qiyman”, dedi Aziz. Muallif gapini toping.", ["dedi Aziz","O‘qiyman","Aziz o‘qiyman"], "Bu qism so‘zlovchini ko‘rsatadi.", 143, "Birovning aynan keltirilgan"),
        ("Sharhda g‘ibta qanday izohlangan?", ["Havas qilish","Unutish","Arazlash"], "Boshqa kishidek yutuqqa erishishni istash nazarda tutiladi.", 144, "havas qilish ma‘nosida"),
        ("So‘zning ayni ma’nosini qanday aniqlaymiz?", ["Atrofidagi gaplardan","Harf sonidan","Bet raqamidan"], "Matn ma’noni aniqlashtiradi.", 145, "qanday ma‘nolari bor"),
        ("Havasga mos gapni belgilang.", ["Men ham shunday bilimli bo‘laman.","U bilganini unutsin.","Uning yutug‘i yo‘qolsin."], "Birinchi gap o‘zi ham o‘rganishni istashni bildiradi.", 144, "havas qilish ma‘nosida"),
    ])

practice(
    "Buxoriy haqidagi hikoya va ilm sharhi",
    ("Xulosani dalillash", "Buxoriyning xotirasi kuchli degan fikrga uning eshitganlarini yoddan aytib bergani dalil bo‘ladi. Sharhda voqeadan keyin o‘z izohingizni qo‘shing.", 147, "hammasini yoddan"),
    ("Ism va taxallus", "Taxallus ijodkor asarlarida ishlatadigan nomdir. Adabiyot darsligidan ikki ijodkorning ismi va taxallusini yozing. Ilm haqidagi fikrni ko‘chirma gapda keltirib, sharhlang.", 148, "qaysi biri taxallus"),
    ("Hikmatni sharhlash", "“Ilm moldan yaxshidir” fikrini hayotiy misol bilan oching.", ["Bilim qachon yordam berganini eslang.","Tajriba bilan bog‘lang."], "O‘qishni bilgan kishi notanish yo‘l belgisini tushunadi. Bilim unga yordam beradi.", 148, "Ilm moldan yaxshidir"),
    [
        ("Buxoriyning xotirasiga nima dalil?", ["Yoddan aytib bergani","Kitob soni","Do‘stlarining ismi"], "Amal qobiliyatni ko‘rsatadi.", 147, "hammasini yoddan"),
        ("“Yoddan aytib berdi” birikmasida asosiy harakat qaysi?", ["Aytish","Chizish","Terish"], "Gap og‘zaki bayon qilish haqida.", 147, "hammasini yoddan"),
        ("Ijodkor o‘ziga tanlagan adabiy nom nima?", "taxallus", "Taxallus ijodiy nomdir.", 148, "qaysi biri taxallus"),
        ("“Hukm chiqarmoq” fikr yuritish haqida bo‘lsa, qaysi izoh mos?", ["Xulosaga kelmoq","Sayr qilmoq","Yoddan o‘qimoq"], "Masala yuzasidan fikrga kelish nazarda tutiladi.", 146, "ko‘p ma‘noli so‘zlarning"),
        ("Qaysi gap sharhga misol?", ["Bilim kerak paytda yo‘l ko‘rsatadi.","Satrda uch so‘z bor.","Kitob qalin."], "Hikmat mazmuni izohlangan.", 148, "Ilm moldan yaxshidir"),
    ])

practice(
    "Gidning sayohat jadvali",
    ("Jadvaldagi ma’lumot", "Shahar nomi, viloyati, transport, mashhur joylar va taniqli shaxslarni alohida ustunlarga yozing. Shaxsiy bahoni faktlardan alohida ko‘rsating.", 152, "Borish mumkin bo‘lgan"),
    ("Gid nutqi", "Samarqand, Buxoro yoki Xivani tanlang. Mehmonlarga murojaat qiling, diqqatga sazovor joyni taniting va guruh uchun ikki tartib qoidasini ayting.", 151, "Diqqatga sazovor joylar"),
    ("Bahoni asoslang", "“Buxoro menga yoqdi”ni qanday batafsil aytasiz?", ["Besh ballik baho bering.","Taassurotga sabab bo‘lgan obidani ayting."], "Men Buxoroga besh ball berdim. Minorayi Kalonning balandligi meni hayratga soldi.", 150, "1 balldan 5 ballgacha"),
    [
        ("Eng yuqori baho necha ball? Raqam yozing.", "5", "Mezon bir balldan besh ballgacha.", 150, "1 balldan 5 ballgacha"),
        ("“Poyezd” qaysi ustunga mos?", ["Transport","Mashhur shaxs","Obida"], "Poyezd borish vositasidir.", 152, "Borish mumkin bo‘lgan"),
        ("Gidning tinglovchisi kim?", ["Sayyoh","Muharrir","Hakam"], "Gid sayohat ishtirokchilariga yo‘l ko‘rsatadi.", 151, "Diqqatga sazovor joylar"),
        ("Guruh tartibiga mos gap qaysi?", ["Belgilangan vaqtda yig‘ilaylik.","Minora baland.","Shahar qadimiy."], "Yig‘ilish tartibi aytilgan.", 151, "Diqqatga sazovor joylar"),
        ("Shaxsiy bahoni toping.", ["Menga manzara yoqdi.","Manzil Buxoro.","Transport poyezd."], "Yoqtirish shaxsiy munosabatdir.", 150, "1 balldan 5 ballgacha"),
    ])

practice(
    "To‘pqopi va Ulug‘bek rasadxonasi tavsifi",
    ("Tavsifni tartiblash", "Bino haqida yozganda avval joylashuvi, so‘ng tarixi va ko‘rinishini yoritish mumkin. To‘pqopi haqidagi matnda saroy hududi vaqt o‘tishi bilan kengaygani aytiladi.", 153, "Asrlar davomida saroy"),
    ("Charosga yordam", "Gid uchun rasadxona haqida nutq tuzing. Uning shakli, qavatlari va devor bezagini alohida ayting. Ma’lumot kimning yozuviga asoslanganini ko‘rsating.", 156, "Ulug‘bek rasadxonasi"),
    ("Manbani aytish", "Bobur qaydini qanday bayon qilasiz?", ["Uch oshiyon uch qavat degani.","To‘garak shakl va koshinni eslang."], "Bobur yozishicha, rasadxona uch qavatli, dumaloq shakldagi, devorlari koshin bilan bezatilgan bino bo‘lgan.", 157, "to‘garak shaklida"),
    [
        ("Saroy hududi nega kengaygan?", ["Binolar qo‘shilgan.","Devor yo‘qolgan.","Shahar ko‘chgan."], "Asrlar davomida yangi imoratlar qo‘shilgan.", 153, "Asrlar davomida saroy"),
        ("“Uch oshiyonli” nimani bildiradi?", ["Uch qavatli","Uch derazali","Uch eshikli"], "Oshiyon bu o‘rinda qavat ma’nosida.", 157, "to‘garak shaklida"),
        ("Rasadxona shakli qanday tasvirlangan?", ["To‘garak","Uchburchak","To‘rtburchak"], "Matnda to‘garak so‘zi qo‘llangan.", 157, "to‘garak shaklida"),
        ("Qaysi so‘z bino qismiga tegishli?", ["Ayvon","Marvarid","Gilam"], "Ayvon imoratning bir qismi.", 155, "Hovuz, zina, ayvon"),
        ("Gid matni uchun qaysi sarlavha aniq?", ["Ulug‘bek rasadxonasi","Har xil gaplar","Kecha va bugun"], "Birinchi nom obidani aniq ko‘rsatadi.", 156, "Ulug‘bek rasadxonasi"),
    ])

practice(
    "Peshlavha va reklama tahriri",
    ("Qisqa va aniq", "Reklama lavhasida diqqatni tortuvchi sarlavha, yetarli ma’lumot va kamida bitta aniq taklif bo‘ladi. Muhim so‘zlarni ajrating, imloni tekshiring.", 161, "kamida bitta taklif"),
    ("Tahlil va tahrir", "O‘ylab topilgan peshlavhadagi ikki xatoni toping. Kirishda savodli yozish ahamiyatini, asosiy qismda xato va tuzatishni, xulosada o‘z fikringizni yozing.", 162, "reklamalarda uchrayotgan xatolar"),
    ("E’lonni tuzating", "“Miliy taomlar oshhonasi”ni tahrirlang.", ["Milliy so‘zida ikkita l yozing.","Oshxona so‘zida x ishlating."], "Milliy taomlar oshxonasi.", 159, "Milliy taomlar oshxonasi"),
    [
        ("Matnda reklamalar tarixida nima o‘zgargani ta’kidlanadi?", ["Shakl","Maqsad butunlay","Hamma mahsulot nomi"], "Parchada mazmun va shakl qiyoslangan.", 160, "Yagona o‘zgargan narsa"),
        ("Qaysi yozuv taklif bildiradi?", ["Yangi taomni tatib ko‘ring!","Oshxona","Ko‘cha"], "Buyruq shakli taklifni bildiradi.", 161, "kamida bitta taklif"),
        ("“Miliy”ni to‘g‘rilang.", "milliy", "Ikki l yoziladi.", 159, "Milliy taomlar oshxonasi"),
        ("Ko‘zga birinchi tashlanishi lozim bo‘lgan qism qaysi?", ["Sarlavha","Bo‘sh joy","Oxirgi harf"], "Sarlavha diqqatni tortadi.", 161, "kamida bitta taklif"),
        ("Xatolar haqidagi matn asosiy qismida nima bo‘ladi?", ["Xatoga aniq misol","Faqat salom","Tasodifiy ro‘yxat"], "Tahlil misolga tayanadi.", 162, "reklamalarda uchrayotgan xatolar"),
    ])

practice(
    "“Birikma yasaymiz” o‘yini",
    ("So‘zlarning mosligi", "Belgini bildirgan sifatni unga mos ot bilan biriktiring. “Lazzatli sharbat”da lazzatli so‘zi sharbatning ta’mini bildiradi.", 162, "Birikma yasaymiz"),
    ("Guruh ishi", "Birinchi ishtirokchi sifat, ikkinchisi mos ot aytsin. Uchta birikmadan foydalanib oziq-ovqat do‘koni uchun lavha tayyorlang. Imlo va taklifni tekshiring.", 162, "oziq-ovqat do‘koni uchun"),
    ("Birikmani kengaytirish", "“Lazzatli”ga ot tanlab, taklif tuzing.", ["Ta’m bilan bog‘liq mahsulotni tanlang.","Ish-harakatni qo‘shing."], "Lazzatli sharbatni tatib ko‘ring!", 162, "lazzatli desangiz"),
    [
        ("“Lazzatli sharbat”da otni yozing.", "sharbat", "Mahsulot nomi otdir.", 162, "lazzatli desangiz"),
        ("Lazzatli qaysi savolga javob bo‘ladi?", ["Qanday?","Qayerga?","Kimdan?"], "Ta’m belgisi so‘ralgan.", 162, "lazzatli desangiz"),
        ("Mazmunan mos birikmani tanlang.", ["Xushbo‘y non","Shovqinli ta’m","Sho‘r ovoz"], "Xushbo‘y nonning hidini bildiradi.", 162, "Birikma yasaymiz"),
        ("Imlo jihatdan to‘g‘ri shaklni tanlang.", ["oziq-ovqat","oziqovqat","oziq ovqat"], "Juft so‘z chiziqcha bilan yoziladi.", 162, "oziq-ovqat do‘koni uchun"),
        ("Qaysi jumla do‘kondagi mahsulotni aniq bildiradi?", ["Bugun yangi non keldi.","Mana bu yerda.","Juda yaxshi."], "Mahsulot nomi va yangiligi aytilgan.", 162, "oziq-ovqat do‘koni uchun"),
    ])

sys.exit(finish())
