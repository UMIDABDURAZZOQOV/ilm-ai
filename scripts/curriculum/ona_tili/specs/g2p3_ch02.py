"""2-sinf, 3-qism: so‘z yasash, bosh harf, belgi, sanoq va tartib."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start  # noqa: E402

start("ona-uz-g2-p3", 2, "So‘z yasash, imlo va so‘zlarning ma’nosi",
      "grade2/g2p3-ch02-soz-yasash-imlo-va-mano.json", first=3)


def topic(title, label, explanation, page, quote, example, exercises):
    definition, use = explanation
    problem, steps, answer = example
    lesson(
        title,
        cards=[rule(label, definition, page, quote), card("Qoidani qo‘llash", use, page, quote)],
        examples=[ex(label, problem, steps, answer, page, quote)],
        qs=[ch(prompt, options, [feedback], page, quote)
            for prompt, options, feedback in exercises],
    )


topic("Men sevgan fan: yangi so‘z yasash", "So‘zlarni qo‘shish",
      ("Ikki mustaqil so‘z qo‘shilib, yangi ma’noli so‘z hosil qilishi mumkin.",
       "Atir va gul qo‘shilsa, atirgul bo‘ladi. Bu yangi so‘z gulning bir turini bildiradi."),
      10, "Bir nechta mustaqil so‘zlardan yangi so‘z yasash mumkin",
      ("«Osh» va «qovoq» qo‘shilsa, qanday so‘z yasaladi?",
       ["Ikkala so‘zni yonma-yon yozamiz.", "Hosil bo‘lgan so‘z sabzavot nomini bildiradi."], "oshqovoq"),
      [
          ("Atirgul qaysi ikki so‘zdan yasalgan?", ["atir va gul", "atir va gulli", "gul va gul"], "Atirgul so‘zida atir va gul bor."),
          ("Qaysi so‘z osh va qovoqdan yasalgan?", ["oshqovoq", "qovurma", "oshpaz"], "Osh va qovoq qo‘shilib oshqovoq yasalgan."),
          ("Qo‘lqop so‘zini qaysi ikki so‘zga ajratamiz?", ["qo‘l va qop", "qo‘l va qo‘p", "qop va qop"], "Qo‘lqop so‘zida qo‘l va qop bor."),
          ("«Tosh» va «baqa» qo‘shilsa nima hosil bo‘ladi?", ["toshbaqa", "toshli", "baqalar"], "Toshbaqa hayvon nomini bildiradi."),
          ("Qaysi juftlik qo‘shilib, gul nomini bildiradi?", ["atir va gul", "qo‘l va qop", "osh va qovoq"], "Atirgul gul nomidir."),
      ])

topic("Nobel mukofoti: ism va familiyaning imlosi", "Bosh harf",
      ("Kishining ismi ham, familiyasi ham bosh harf bilan boshlanadi.",
       "Ism va familiya alohida yoziladi. Madina Qodirova birikmasida M ham, Q ham bosh harf."),
      37, "Kishilarning ismi va familiyasi bosh harf bilan yoziladi",
      ("«javohir sindorov»ni to‘g‘ri yozing.",
       ["Ismning boshini katta J bilan yozamiz.", "Familiyani katta S bilan boshlaymiz."], "Javohir Sindorov"),
      [
          ("Qaysi yozuv to‘g‘ri?", ["Madina Qodirova", "madina Qodirova", "Madina qodirova"], "Ikkala so‘z ham bosh harfdan boshlanadi."),
          ("«Hasanboy Do‘smatov»da qaysi so‘z familiya?", ["Do‘smatov", "Hasanboy", "ikkalasi"], "Hasanboy — ism, Do‘smatov — familiya."),
          ("«Temur kitob o‘qidi» gapidagi ism qaysi?", ["Temur", "kitob", "o‘qidi"], "Temur kishining ismi."),
          ("Gap o‘rtasida ham qaysi so‘z bosh harf bilan yoziladi?", ["Madina", "kitob", "o‘quvchi"], "Kishining ismi gapning o‘rtasida ham bosh harf bilan yoziladi."),
          ("«javohir Sindorov»ni tuzatishda qaysi harf o‘zgaradi?", ["j harfi", "S harfi", "ikkalasi"], "Ism katta J bilan boshlanishi kerak."),
      ])

topic("Men sevgan kasb: hayvonlarga qo‘yilgan nomlar", "Atab qo‘yilgan nom",
      ("Hayvonga atab qo‘yilgan nom bosh harfdan boshlanadi.",
       "It so‘zi hayvon turini bildiradi. Olapar esa bitta itga atab qo‘yilgan nom."),
      48, "Masalan: Olapar, Mosh, Qashqa, Tarlon",
      ("«Bizning itimiz olapar» gapini tuzating.",
       ["It — hayvon turi.", "Olapar — shu itga atab qo‘yilgan nom."], "Bizning itimiz Olapar."),
      [
          ("Qaysi yozuvda mushukka atab qo‘yilgan nom to‘g‘ri?", ["Mosh", "mosh", "mOsh"], "Hayvonga atab qo‘yilgan nom bosh harf bilan yoziladi."),
          ("«Otimiz Tarlon chopdi» gapida otning nomi nima?", ["Tarlon", "otimiz", "chopdi"], "Tarlon — otga atab qo‘yilgan nom."),
          ("«Mushugim momiq uxlayapti» gapidagi nomni tuzating.", ["Momiq", "momiq", "momIQ"], "Momiq nomi bosh harf bilan boshlanadi."),
          ("Qaysi juftlikda birinchi so‘z hayvon turi, ikkinchisi uning nomi?", ["it — Olapar", "Olapar — it", "it — mushuk"], "It — hayvon turi, Olapar — atab qo‘yilgan nom."),
          ("«Men Qashqani ko‘rdim» gapida Q nega bosh harf?", ["Qashqa hayvonga atab qo‘yilgan nom", "Qashqa harakatni bildiradi", "Qashqa gapning oxirida"], "Qo‘shimcha qo‘shilsa ham nom bosh harf bilan boshlanadi."),
      ])

topic("Hunar — hunardan unar: joy nomlari imlosi", "Joy nomlarida bosh harf",
      ("Shahar, qishloq, ko‘cha va daryoga qo‘yilgan nom bosh harf bilan yoziladi.",
       "Taqachi ko‘chasi birikmasida Taqachi — nom. Ko‘chasi so‘zi joyning turini bildiradi."),
      59, "Shahar, qishloq, ko‘cha va daryo nomlari bosh harf bilan yoziladi",
      ("«taqachi ko‘chasi»ni to‘g‘ri yozing.",
       ["Taqachi — ko‘chaning nomi.", "Ko‘chasi — joyning turini bildiradi."], "Taqachi ko‘chasi"),
      [
          ("Qaysi yozuv to‘g‘ri?", ["Toshkent shahri", "toshkent shahri", "toshkent Shahri"], "Toshkent shaharning nomi."),
          ("«Taqachi ko‘chasi»da joy nomi qaysi?", ["Taqachi", "ko‘chasi", "ikkalasi"], "Taqachi ko‘chaning o‘ziga qo‘yilgan nom."),
          ("Daryo nomini toping.", ["Chirchiq", "daryo", "qirg‘oq"], "Chirchiq daryoga qo‘yilgan nom."),
          ("«U samarqand shahrida yashaydi» gapida qaysi so‘zni tuzatamiz?", ["samarqand", "shahrida", "yashaydi"], "Samarqand katta S bilan yoziladi."),
          ("«Qibray qishlog‘i» birikmasida qaysi so‘z bosh harf bilan yoziladi?", ["Qibray", "qishlog‘i", "ikkalasi"], "Qibray — qishloq nomi."),
      ])

topic("Sharafli kasblar: shaxs va narsa belgilari", "Qanday? Qanaqa?",
      ("Shaxs yoki narsaning belgisini bildirgan so‘zga qanday? yoki qanaqa? deb savol beramiz.",
       "Belgini bildirgan so‘z rangni yoki xususiyatni aytishi mumkin: qizil ruchka, quvnoq kuchuk."),
      74, "Shaxs va narsaning belgisini bildirgan so‘zlar",
      ("«Quvnoq kuchuk» birikmasidagi belgini toping.",
       ["Qanday kuchuk? deb so‘raymiz.", "Quvnoq so‘zi kuchukning belgisini bildiradi."], "quvnoq"),
      [
          ("«Qizil ruchka» birikmasida belgi qaysi?", ["qizil", "ruchka", "ikkalasi"], "Qanaqa ruchka? Qizil ruchka."),
          ("«Uzun quloq» birikmasidagi belgiga qanday savol beramiz?", ["qanaqa?", "nechta?", "nima qildi?"], "Uzun so‘zi quloqning belgisini bildiradi."),
          ("«Bilimli o‘qituvchi» birikmasidagi belgi kimga tegishli?", ["o‘qituvchiga", "o‘quvchiga", "kitobga"], "Bilimli so‘zi o‘qituvchini ta’riflaydi."),
          ("Qaysi birikmada narsa belgisi bor?", ["yangi daftar", "daftar yozdi", "uchta daftar"], "Yangi so‘zi qanday? savoliga javob beradi."),
          ("«Kuchukning oyoqlari kalta» gapida belgi qaysi?", ["kalta", "oyoqlari", "kuchukning"], "Kalta oyoqlarning belgisini bildiradi."),
      ])

topic("Kompyuter asri: sanoq va tartib", "Nechta? Nechanchi?",
      ("Sanoq nechta? yoki qancha? savoliga javob beradi.",
       "Tartib nechanchi? savoliga javob beradi. To‘qqizinchi may kunning oy davomidagi o‘rnini bildiradi."),
      82, "Shaxs va narsaning tartibini bildirgan so‘zlar Nechanchi?",
      ("«Uchta fayl» va «uchinchi fayl»ni farqlang.",
       ["Uchta jami fayl sonini aytadi.", "Uchinchi faylning o‘rnini aytadi."], "uchta — sanoq, uchinchi — tartib"),
      [
          ("«O‘nta nok»dagi son nimani bildiradi?", ["sanoqni", "tartibni", "rangni"], "Nechta nok? O‘nta."),
          ("«To‘qqizinchi may»dagi son qanday savolga javob beradi?", ["nechanchi?", "nechta?", "qanaqa?"], "To‘qqizinchi kunning tartibini bildiradi."),
          ("Qaysi birikma fayllar sonini bildiradi?", ["beshta fayl", "beshinchi fayl", "yangi fayl"], "Beshta so‘zi nechta? savoliga javob beradi."),
          ("Qaysi so‘z tartibni bildiradi?", ["oltinchi", "oltita", "olti dona"], "Oltinchi so‘zi nechanchi? savoliga javob beradi."),
          ("«Ikkinchi hujjatni oching» gapida qaysi hujjat so‘ralgan?", ["tartibda ikkinchi turgan hujjat", "ikkita hujjat", "barcha hujjatlar"], "Ikkinchi so‘zi o‘rinni bildiradi."),
      ])

sys.exit(finish())
