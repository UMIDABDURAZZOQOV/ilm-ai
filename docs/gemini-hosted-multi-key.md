# Gemini hosted config — bir nechta API kalit (navbatma-navbat)

Hosted Gemini provayderi endi `api_keys` ro'yxatini qo'llab-quvvatlaydi
(1–8 ta kalit, takrorlanmas). Eski bitta `api_key` formati ham ishlaydi.

## Qanday ishlaydi

- So'rov birinchi sog'lom kalit bilan boradi (round-robin).
- HTTP 429 → o'sha kalit `GEMINI_KEY_COOLDOWN_SECONDS` (default 3600 s)
  cooldown'ga tushadi; `Retry-After` katta bo'lsa u hisobga olinadi.
  Bitta so'rov ichida keyingi sog'lom kalitga o'tiladi (maksimum 3 ta kalit).
- HTTP 401/403 → kalit sessiya davomida o'chiriladi.
- 5xx/timeout → kalit cooldown'ga tushmaydi, shunchaki keyingi kalitga o'tiladi.
- Barcha kalitlar cooldown'da bo'lsa, eng erta tiklanadigan kalit sinab ko'riladi.
- Loglarda faqat `key#N` indeksi yoziladi; kalitning o'zi hech qachon
  logga, xatoga yoki javobga tushmaydi.
- Holat xotirada saqlanadi; Render restart'da hammasi sog'lom holatga qaytadi.

## Faylni yaratish (repodan TASHQARIDA)

1. `docs/gemini-hosted.private.example.json` faylini ko'chiring, masalan:
   `C:\Users\Page\gemini-hosted.private.json`
2. `api_keys` ichiga haqiqiy Google AI Studio kalitlarini yozing
   (`AIza...` yoki `AQ....` format, 1–8 ta, takrorlanmas).
   `api_key` YOKI `api_keys` — ikkalasi birga bo'lishi mumkin emas.
3. `*_reference` maydonlarini owner'siz o'zgartirmang — ular operator
   review belgisi; soxta qiymatlar bilan fayl production'da ishlamaydi.

## Render ga ulash

1. Render Dashboard → service → **Environment** → **Secret Files**
   (yoki Disk) orqali `gemini-hosted.private.json` faylini yuklang.
2. Env o'zgaruvchilar:
   - `STUDY_HELP_CONFIG_FILE` — yuklangan faylning serverdagi yo'li
     (masalan `/etc/secrets/gemini-hosted.private.json`)
   - `GEMINI_KEY_COOLDOWN_SECONDS` — ixtiyoriy, default `3600`
3. Deploy/restart. Loglarda `study_help status=...` qatorlari paydo bo'ladi.

## Eslatmalar

- Kalitlarni hech qachon repoga, chatga, logga yozmang.
- `LLM_CHAIN`/`LLM_PRIMARY` env zanjiri alohida; bu config faqat hosted
  Gemini/OpenAI-compatible reviewed provider yo'lini boshqaradi.
