"""1-sinf, 2-qism. Ism va belgi bildirgan so‘zlar."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import card, ch, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g1-p2", 5, "Ism va belgi bildirgan so‘zlar",
      "grade1/g1p2-ch05-ism-belgi.json", first=10)


def practice(title, definition, activity, example, questions):
    assessments = []
    for prompt, answer, feedback, page, quote in questions:
        build = txt if isinstance(answer, str) else ch
        assessments.append(build(prompt, answer, [feedback], page, quote))
    lesson(title, cards=[rule(*definition), card(*activity)], examples=[ex(*example)],
           qs=assessments)


practice(
    "Lola va lola",
    ("Kishining ismi", "Ismni bosh harf bilan yozamiz. Lola qizning ismi bo‘lishi mumkin. Gulni aytsak, lola deb yozamiz.", 32, "Yulduz - yulduz"),
    ("Oiladagi ismlar", "«Bugun Aziza va Akmal kitob o‘qidi» gapida ikki bolaning ismi bor. Ikkalasini ham bosh harf bilan yozamiz.", 31, "Aziza va Akmalning"),
    ("Ismni topamiz", "«Bog‘da Lola lola terdi» gapida qaysi so‘z qizning ismi?", ["Kim terdi? Lola.","Nima terdi? Lola gulini."], "Bosh harf bilan yozilgan Lola qizning ismi.", 32, "Yulduz - yulduz"),
    [
        ("«Bugun Akmal keldi» gapida bolaning ismini toping.", ["Akmal","Bugun","keldi"], "Kim keldi? Akmal.", 31, "Aziza va Akmalning"),
        ("«Kechasi osmonda yulduz ko‘rindi» gapida yulduz nimani bildiradi?", ["Osmondagi jismni","Qizning ismini","Gulni"], "Bu yerda osmondagi yulduz haqida gap ketgan.", 32, "Yulduz - yulduz"),
        ("«Opamning ismi …» gapiga mos yozuvni tanlang.", ["Yulduz","yulduz","yulDuz"], "Ismning birinchi harfi katta bo‘ladi.", 32, "Yulduz - yulduz"),
        ("«Aziza va Akmal o‘ynadi» gapida nechta ism bor?", ["Ikkita","Bitta","Uchta"], "Aziza ham, Akmal ham ism.", 31, "Aziza va Akmalning"),
        ("«Asal asal yedi» gapida kim yedi?", ["Asal ismli qiz","Ari","Lola"], "Birinchi so‘z qizning ismi. Ikkinchi so‘z yegulikni bildiradi.", 32, "Yulduz - yulduz")
    ])

practice(
    "Qanday olma? Qanaqa do‘st?",
    ("Belgini so‘raymiz", "Narsaning belgisini bilish uchun qanday yoki qanaqa deb so‘raymiz. Qanday osmon? Moviy osmon.", 64, "Qanday? Qanaqa? so‘rog‘iga"),
    ("Belgilar har xil", "Qizil rangni, shirin ta’mni, katta hajmni bildiradi. Mehribon esa insonning xususiyatini bildiradi.", 67, "hajm va xil-xususiyatni"),
    ("Ikki belgini ajratamiz", "«Katta, shirin olma» birikmasida qaysi so‘z ta’mni bildiradi?", ["Qanday olma? Katta va shirin.","Katta so‘zi olmaning hajmini bildiradi."], "Shirin so‘zi ta’mni bildiradi.", 67, "hajm va xil-xususiyatni"),
    [
        ("«Moviy osmon» birikmasida moviy so‘ziga qanday savol beramiz?", ["Qanday?","Kim?","Nechta?"], "Qanday osmon? Moviy osmon.", 64, "Qanday? Qanaqa? so‘rog‘iga"),
        ("«Qanaqa quyon?» savoliga mos so‘zni toping.", ["Oppoq","Sakradi","Ikki"], "Oppoq quyonning rangini bildiradi.", 64, "Qanday? Qanaqa? so‘rog‘iga"),
        ("«Kichkina sariq nok» birikmasida qaysi so‘z hajmni bildiradi?", ["Kichkina","sariq","nok"], "Kichkina hajmni, sariq rangni bildiradi.", 67, "hajm va xil-xususiyatni"),
        ("Qaysi so‘z ta’mni bildiradi?", ["Nordon","Yashil","Ulkan"], "Limonni tatib ko‘rsak, uning nordonligini bilamiz.", 67, "hajm va xil-xususiyatni"),
        ("Qaysi so‘z do‘stning yaxshi xususiyatini bildiradi?", ["G‘amxo‘r","Dumaloq","Sho‘r"], "G‘amxo‘r do‘st boshqalarga yordam beradi.", 68, "Insonlarga xos xususiyatlardan")
    ])

sys.exit(finish())
