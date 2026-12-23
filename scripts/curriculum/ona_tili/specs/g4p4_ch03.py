"""4-sinf, 4-qism. Olmoshlarni turlash va matnda qo‘llash."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g4-p4", 3, "Olmoshlarni turlash va matnda qo‘llash",
      "grade4/g4p4-ch03-olmoshlar-matnda.json", first=8)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Unga, unda, undan. Orttirilgan n tovushi",
    ("U olmoshiga nima qo‘shildi?", "U olmoshiga -ga, -da yoki -dan qo‘shilganda n tovushi orttiriladi. Kimga? Unga. Kimda? Unda. Kimdan? Undan.", 18, "unga, unda, undan shaklida yoziladi"),
    ("Olti shaklni solishtiring", "Men, mening, meni, menga, menda, mendan. Sen, sening, seni, senga, senda, sendan. Endi u olmoshini shu tartibda yozing. Har biriga so‘roq bering.", 19, "Men kishilik olmoshini kelishiklar bilan"),
    ("Kitob kimda?", "«Saida kitob oldi. Kitob hozir Saida bilan» gapining ikkinchi qismini olmosh bilan qisqartiring.", ["Kitob kimda? Saidada.","Saida o‘rniga u ni tanlayman. U va -da orasiga n qo‘shaman."], "Kitob hozir unda.", 18, "unga, unda, undan shaklida yoziladi"),
    [
        ("«U» olmoshini kimga? so‘rog‘iga moslab yozing.", "unga", "U + n + ga shaklida n orttiriladi.", 18, "unga, unda, undan shaklida yoziladi"),
        ("«Men … xat oldim» gapida u olmoshini kimdan? so‘rog‘iga moslang.", "undan", "Xat kimdan keldi? Undan.", 18, "unga, unda, undan shaklida yoziladi"),
        ("U va -da orasida qaysi tovush ortadi? Harfni yozing.", "n", "U + n + da shakli unda deb yoziladi.", 18, "unga, unda, undan shaklida yoziladi"),
        ("Qaysi qatorda ikkalasi ham jo‘nalish kelishigida?", ["menga, senga","meni, seni","menda, senda"], "Kimga? Menga, senga.", 19, "Men kishilik olmoshini kelishiklar bilan"),
        ("«Saida keldi. U salom berdi» matnida ism o‘rnida kelgan so‘zni yozing.", "u", "Saida ism, u esa shu kishiga ishora qiladi.", 17, "Kishilik olmoshlari otlardan farq qiladi"),
    ])

practice(
    "Kasb haqidagi matnda olmoshlarni topamiz",
    ("Shaklga e’tibor bering", "Kishilik olmoshi kelishik qo‘shimchasini olganda ham uni tanish mumkin. «Sizga» so‘zidan kimga? deb so‘raymiz. Bosh shakli siz, kelishigi jo‘nalish.", 20, "Kishilik olmoshlarini sanab bering"),
    ("Kasbim haqida", "Kelajakda kim bo‘lishingiz va qaysi fanlarni sevib o‘rganishingiz haqida yozing. Birinchi gapda men, keyingi gapda menga olmoshini ishlating. Har biriga so‘roq bering.", 22, "Siz kelajakda kim bo‘lmoqchisiz"),
    ("Saylab ko‘chirish", "«Shifokor keldi. U bemorni tingladi. Bemor unga rahmat aytdi» matnidan olmoshli gaplarni tanlang.", ["Birinchi gapda faqat kasb nomi bor.","Ikkinchi gapda u, uchinchi gapda unga so‘zlari shifokorga ishora qilgan."], "U bemorni tingladi. Bemor unga rahmat aytdi.", 22, "Kishilik olmoshlari ishtirok etgan gaplarni"),
    [
        ("«Sizga» so‘zining bosh shaklini yozing.", "siz", "Jo‘nalish qo‘shimchasi -ga olib tashlanadi.", 21, "Pokligingiz sizga ko‘zmunchoq"),
        ("«Sizga» olmoshi qaysi so‘roqqa javob beradi?", ["Kimga?","Kimni?","Kimdan?"], "Jo‘nalish shaklidagi olmoshga kimga? deb so‘raymiz.", 21, "Pokligingiz sizga ko‘zmunchoq"),
        ("«Shifokor keldi. U maslahat berdi» matnida u kimni anglatadi? Kasb nomini yozing.", "shifokor", "Oldingi gapda shifokor tilga olingan.", 22, "Kishilik olmoshlari ishtirok etgan gaplarni"),
        ("«… kelajakda ustoz bo‘lmoqchiman» gapidagi bo‘sh joyga qaysi olmosh mos?", ["men","sen","siz"], "Bo‘lmoqchiman birinchi shaxs birlikni bildiradi.", 22, "Siz kelajakda kim bo‘lmoqchisiz"),
        ("Qaysi qatorda bitta olmosh turli kelishiklarda berilgan?", ["biz, bizga, bizdan","men, sen, ular","u, menga, seni"], "Har uch shaklning bosh shakli biz.", 20, "Kishilik olmoshlarini sanab bering"),
    ])

practice(
    "Olmosh va egalik. Do‘stimga xat",
    ("Olmosh va ot mosligi", "Mening ruchkam, sening ruchkang, uning ruchkasi. Ko‘plikda bizning ruchkamiz, sizning ruchkangiz deb yozamiz. Otning egalik qo‘shimchasi kimga qarashli ekanini bildiradi.", 24, "Mening dastro‘molim Bizning dastro‘molimiz"),
    ("Xat yozing", "Do‘stingizga murojaat qiling. Sinfingizdagi tadbir haqida men va biz bilan ikki gap yozing. Do‘stingizga sen bilan savol bering. Xatni o‘qib, har bir olmosh kimga ishora qilganini tekshiring.", 28, "berilgan namuna asosida xat yozing"),
    ("Narsani ham ko‘rsatadi", "«Hovlimizda lolalar ochildi. Ular juda chiroyli» gaplarida ular kim yoki nima o‘rnida kelgan?", ["Ikkinchi gapdagi ular ko‘p narsaga ishora qiladi.","Oldingi gapda lolalar haqida so‘z bordi."], "Ular olmoshi lolalar otining o‘rnida kelgan.", 25, "Hovlimizda qip-qizil lolalar ochildi"),
    [
        ("So‘zlovchi va uning guruhini bildirgan olmosh qaysi?", ["biz","siz","ular"], "Biz birinchi shaxs ko‘plikni bildiradi.", 23, "Kishilik olmoshlari uch shaxsdan biriga"),
        ("«Bizning …» birikmasi uchun ruchka so‘ziga egalik qo‘shimchasini qo‘shib yozing.", "ruchkamiz", "Bizning ruchkamiz. -miz birinchi shaxs ko‘plikni bildiradi.", 24, "Mening dastro‘molim Bizning dastro‘molimiz"),
        ("«Haqiqat yo‘lida to‘siq bo‘lsa ham, uni to‘xtatib bo‘lmaydi» gapida uni nimani anglatadi? Bosh shakldagi otni yozing.", "haqiqat", "Uni olmoshi haqiqat so‘zi o‘rnida ishlatilgan.", 26, "uni hech qanday to‘siq"),
        ("«Meni to‘g‘ri tushuning» gapidagi olmoshni toping.", "meni", "Kimni tushuning? Meni.", 27, "Meni to‘g‘ri tushuning"),
        ("Do‘stingizga sen deb yozilgan xatga qaysi savol mos?", ["Sen qanday kitob o‘qiding?","Sen nima o‘qidingiz?","Sen kitob o‘qidim?"], "Sen olmoshiga o‘qiding shakli mos.", 28, "berilgan namuna asosida xat yozing"),
        ("«Bag‘rida biz quvnaymiz, uni Vatan ataymiz» misralaridagi olmoshlarni tanlang.", ["biz, uni","bag‘rida, Vatan","quvnaymiz, ataymiz"], "Biz so‘zlovchilarni, uni esa diyorni ko‘rsatadi.", 30, "Bag‘rida biz quvnaymiz"),
        ("«Bu daftar meniki. Men yozdim» gaplarida qaysi so‘z ko‘rsatish olmoshi?", ["bu","men","daftar"], "Bu so‘zi daftarni ko‘rsatadi. Men kishilik olmoshi.", 29, "Kishilik va ko‘rsatish olmoshlarini"),
    ])

sys.exit(finish())
