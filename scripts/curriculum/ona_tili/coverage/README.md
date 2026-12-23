# Ona tili darslarining qamrovi

23 ta darslikdagi 789 ta mavzu, dars va mustaqil topshiriq 788 ta elektron darsga bog‘langan. Bir dars o‘zaro yaqin mavzularni birga o‘rgatishi mumkin. Keng mavzuga bir necha dars biriktirilgan. Jami 208 ta JSON faylda 896 ta ishlangan misol va 4 855 ta savol bor.

| Sinf | Kitob qismlari | Xaritadagi qatorlar | Elektron darslar |
| --- | ---: | ---: | ---: |
| 1 | 2 | 56 | 28 |
| 2 | 4 | 28 | 42 |
| 3 | 4 | 104 | 82 |
| 4 | 4 | 106 | 115 |
| 5 | 2 | 121 | 157 |
| 6 | 1 | 60 | 69 |
| 7 | 1 | 33 | 72 |
| 8 | 1 | 102 | 76 |
| 9 | 1 | 61 | 36 |
| 10 | 1 | 59 | 74 |
| 11 | 2 | 59 | 37 |

## Xaritani o‘qish

Har bir TSV bitta kitobga tegishli. `topic` kitob ichidagi raqam yoki bo‘lim belgisi, `title` mavzu nomi, `learning_check` o‘quvchi bajara olishi kerak bo‘lgan ish. `lesson_keys` ustunida tegishli elektron darslarning kalitlari vergul bilan ajratilgan. `pdf_first` va `pdf_last` PDF faylning birinchi sahifasidan boshlab sanaladi. Bir sahifada ikki mavzu uchrashi mumkin.

- 1-sinfda qo‘shma sarlavhalardagi raqamlar alohida ko‘rsatilgan. 2-sinfda raqamlar to‘rt qism bo‘ylab davom etadi.
- 3-sinf birinchi qismida mundarijadagi bet va PDF tartibi farq qilgan joylarda dars boshlangan sahifa olingan.
- 4-sinf ikkinchi qismi mundarijasida 11-mavzudan so‘ng 14-mavzu keladi. Yakuniy takrorlash alohida berilgan.
- 5-sinfda bob va ichki dars raqami nuqta bilan ajratilgan. 6-sinfda katta mavzular ichki mashg‘ulotlarga ajratilgan. M belgisi mustahkamlashni, Y yil yakunini bildiradi.
- 8-sinfda 8–9 va 20–21-darslarning sarlavhalari birga berilgan. Takrorlash savollari oldin o‘rganilgan qoidalar sahifalariga ham tayanadi.
- 9-sinf va 11-sinf birinchi qismida kirish 0 bilan belgilangan. 10-sinfdagi raqamlashda 16–18, 30–32 va 50–52 tushib qolgan. Uch mustaqil loyiha L bilan ajratilgan.

## Tekshirish

`scripts/curriculum/ona_tili` papkasidan ishga tushiring.

```powershell
python -B coverage/check.py
python -B coverage/check.py --full
```

Birinchi buyruq kitob va mavzu ro‘yxatini, kalitlarni, sahifa mosligini, qoida, misol va savollar sonini tekshiradi. Ikkinchisi barcha dars fayllarini loyiha validatori orqali ham tekshiradi. Buning uchun mahalliy darsliklar va manba matnlari kerak.

Yangi mavzu qo‘shilganda darslik sarlavhasini, dars mazmunini va savollarni solishtirib, tegishli TSV hamda `check.py` ichidagi ro‘yxatni yangilang. Avtomatik tekshiruv sahifa va kalit mosligini aniqlaydi. Savol aynan qaysi ko‘nikmani sinashini mazmunan baholash uchun `learning_check` ustunini dars bilan solishtiring.
