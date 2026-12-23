"""Ona tili 6-sinf, 13–19-mavzular: Ko‘chirma gap, ravish, taqlid so‘zlar, bosh harflar imlosi (PDF 142–216)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from lessonspec import ch, card, ex, finish, lesson, rule, start, txt  # noqa: E402

start("ona-uz-g6-p1", 3, "Gap, ravish va imlo", "grade6/g6-ch03-gap-ravish-imlo.json", first=8)

# 8 ─ Ko‘chirma gap va ravish
lesson(
    "Ko‘chirma gap va ravish",
    cards=[
        rule("Ko‘chirma va muallif gapi",
             "Birovning **aynan keltirilgan** gapi — **ko‘chirma gap**; so‘zlovchining o‘z gapi — **muallif gapi**: "
             "*«Bir kuni hammasi o‘zgaradi», — dedi opam.*",
             143, "Birovning aynan keltirilgan gapi ko‘chirma gap"),
        rule("Ravish",
             "Harakatning **tarzi, payti, o‘rni, daraja-miqdori** yoki **maqsad-sababini** ko‘rsatuvchi so‘z — **ravish**: "
             "*tez* (qanday?), *hozir* (qachon?), *shu yerda* (qayerda?), *juda* (qay darajada?), *ataylab* (nima maqsadda?).",
             167, "ko‘rsatuvchi so‘zlar ravish deyiladi"),
    ],
    examples=[
        ex("Ravish turini aniqlash",
           "«U jo‘rttaga kechikdi» — «jo‘rttaga» nimani bildiradi?",
           ["So‘roq: nima maqsadda?", "Maqsad ravishi."],
           "maqsad", 167, "ataylab, jo‘rttaga"),
    ],
    qs=[
        ch("Birovning aynan keltirilgan gapi nima deyiladi?",
           ["ko‘chirma gap", "muallif gapi", "undalma", "kirish so‘z"],
           ["Ko‘chirma."],
           143, "Birovning aynan keltirilgan gapi ko‘chirma gap"),
        ch("So‘zlovchining o‘z gapi nima deyiladi?",
           ["muallif gapi", "ko‘chirma gap", "ibora", "maqol"],
           ["Muallif gapi."],
           143, "esa muallif gapi deyiladi"),
        ch("Ravish nimani ko‘rsatadi?",
           ["harakatning tarzi, payti, o‘rni, darajasi", "narsaning rangini", "shaxs nomini", "sanoqni"],
           ["Harakat belgisi."],
           167, "ko‘rsatuvchi so‘zlar ravish deyiladi"),
        ch("«yaqinda» ravishi qaysi so‘roqqa javob?",
           ["qachon?", "qanday?", "qancha?", "nima maqsadda?"],
           ["Payt."],
           167, "ko‘rsatuvchi so‘zlar ravish deyiladi"),
        ch("«juda» ravishi nimani bildiradi?",
           ["daraja", "payt", "o‘rin", "sabab"],
           ["Qay darajada?"],
           167, "ko‘rsatuvchi so‘zlar ravish deyiladi"),
        ch("«ataylab» ravishi qaysi so‘roqqa javob?",
           ["nima maqsadda?", "qachon?", "qayerda?", "qancha?"],
           ["Maqsad."],
           167, "ataylab, jo‘rttaga"),
    ],
)

# 9 ─ Taqlid so‘zlar; bosh harflar imlosi
lesson(
    "Taqlid so‘zlar va bosh harflar imlosi",
    cards=[
        rule("Taqlid so‘zlar",
             "Jonzot va narsalarning **tovushi** yoki **holatiga taqlid**: tovushga — *inga, vov-vov, g‘iyq*; holatga — "
             "*lip-lip* (olov), *yal-yal*. Badiiy nutq **ta’sirchanligini** oshiradi.",
             185, "Inga (chaqaloq ovozi), vov-vov (kuchukning ovozi)"),
        rule("Bosh harf: davlat va bayram",
             "**Davlat** nomlarida **barcha** so‘zlar bosh harf bilan (*O‘zbekiston Respublikasi, Birlashgan Arab "
             "Amirliklari*); **bayram** nomlarida faqat **birinchi** so‘z: *Mustaqillik kuni*.",
             202, "Tarkibidagi barcha so‘zlari bosh harf bilan yoziladigan birliklar: davlat nomlari"),
    ],
    examples=[
        ex("Taqlid turi",
           "«lip-lip» qanday taqlid so‘z?",
           ["Olovning holati.", "Tovush emas."],
           "holatga taqlid", 185, "lip-lip (olov holati)"),
    ],
    qs=[
        ch("Taqlid so‘zlar nimaga taqlid qiladi?",
           ["tovush va holatga", "faqat rangga", "sanoqqa", "vaqtga"],
           ["Tovush va holat."],
           185, "Jonzotlar va jonsiz narsalarning tovushi va holatiga taqlidni bildirgan so‘zlar"),
        ch("«vov-vov» qanday taqlid so‘z?",
           ["tovushga taqlid", "holatga taqlid", "ibora", "undalma"],
           ["Kuchukning ovozi."],
           185, "Inga (chaqaloq ovozi), vov-vov (kuchukning ovozi)"),
        ch("«lip-lip» nimaga taqlid?",
           ["olov holatiga", "it ovoziga", "eshik ovoziga", "chaqaloq ovoziga"],
           ["Holat."],
           185, "lip-lip (olov holati)"),
        ch("Taqlid so‘zlar badiiy nutqqa nima beradi?",
           ["ta’sirchanlik", "rasmiylik", "qisqalik", "aniq raqam"],
           ["Ta’sirchanlik."],
           187, "Badiiy nutqdagi ta‘sirchanlikni oshiruvchi omillardan biri taqlid so‘zlar hisoblanadi"),
        ch("Bayram nomida qaysi so‘z bosh harf bilan yoziladi?",
           ["faqat birinchi so‘z", "barcha so‘zlar", "hech qaysi", "oxirgi so‘z"],
           ["Mustaqillik kuni."],
           202, "Tarkibidagi birinchi so‘zi bosh harf bilan yoziladigan birliklar: bayram nomlari"),
        ch("Davlat nomida qaysi so‘zlar bosh harf bilan yoziladi?",
           ["barcha so‘zlar", "faqat birinchi so‘z", "faqat oxirgi so‘z", "hech qaysi"],
           ["Barchasi."],
           202, "Tarkibidagi barcha so‘zlari bosh harf bilan yoziladigan birliklar: davlat nomlari"),
    ],
)

sys.exit(finish())
