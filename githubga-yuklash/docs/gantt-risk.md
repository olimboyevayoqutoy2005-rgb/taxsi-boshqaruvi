# WBS, Gantt va Risk registri — Taksi xizmatini boshqarish tizimi

## 1. WBS (10 vazifa va 2 milestone)

| ID | Vazifa nomi | Mas'ul | Davom. | Muddat (ish kuni) | Bog'liqlik |
|----|-------------|--------|--------|-------------------|------------|
| W1 | Muammo tahlili va Loyiha xartiyasi | Loyiha rahbari | 2 kun | 1–2 | — |
| W2 | User Story va Acceptance Criteria | Biznes tahlilchi | 2 kun | 3–4 | W1 (FS) |
| M1 | Milestone 1: Talablar tasdiqlandi | Loyiha rahbari | 0 kun | 4 | W2 (FS) |
| W3 | `index.html` sahifa tuzilmasi | Frontend dasturchi | 3 kun | 5–7 | M1 (FS) |
| W4 | Tailwind CSS dizayn va responsive | Frontend dasturchi | 2 kun | 6–7 | W3 (SS+1) |
| W5 | Login va Haydovchi/Mijoz JS logikasi | JS dasturchi | 4 kun | 8–11 | W3 (FS) |
| W6 | Buyurtma va narx hisoblash JS | JS dasturchi | 4 kun | 12–15 | W5 (FS) |
| W7 | Buyurtmalar tarixi va hisobotlar | JS dasturchi | 2 kun | 14–15 | W6 (SS+2) |
| W8 | Demo ma'lumotlar va integratsiya | JS dasturchi | 1 kun | 16 | W6, W7 (FS) |
| W9 | Funksional test va xatolarni tuzatish | QA Tester | 2 kun | 17–18 | W8 (FS) |
| W10 | GitHub'ga joylash va himoya | Loyiha rahbari | 1 kun | 19 | W9 (FS) |
| M2 | Milestone 2: MVP topshirildi | Loyiha rahbari | 0 kun | 19 | W10 (FS) |

## 2. Kritik yo'l

**Kritik yo'l:** W1 → W2 → M1 → W3 → W5 → W6 → W8 → W9 → W10 → M2 = **19 ish kuni**.
Bu zanjirdagi har qanday kechikish yakuniy muddatni suradi; W4 va W7 parallel bajarilgani uchun zaxira vaqtiga (float) ega.

## 3. Risk registri (P×I bo'yicha kamayish tartibida)

| ID | Risk tavsifi | P | I | P×I | Egasi | Status |
|----|--------------|---|----|-----|-------|--------|
| R-01 | Buyurtma narxini hisoblashda (masofa → narx) xatolik | 4 | 5 | 20 | JS dasturchi | Ochiq (Yuqori) |
| R-02 | SQLite ma'lumotlar bazasining yo'qolishi/buzilishi | 3 | 5 | 15 | Backend dasturchi | Ochiq (Yuqori) |
| R-03 | W6 (Buyurtma/narx JS) vazifasining 2–3 kun kechikishi | 3 | 5 | 15 | Loyiha rahbari | Kuzatuvda |
| R-04 | Mobil ekranlarda jadval va dashboard buzilishi | 3 | 4 | 12 | Frontend dast. | Ochiq (O'rta) |
| R-05 | Talablarning sprint o'rtasida o'zgarishi | 3 | 3 | 9 | Loyiha rahbari | Ochiq (O'rta) |
| R-06 | API'da CORS yoki noto'g'ri yo'llar xatosi | 2 | 4 | 8 | Backend dasturchi | Yopildi |
| R-07 | Demo ma'lumotlarda telefon raqam takrorlanishi (unique) | 2 | 3 | 6 | QA Tester | Ochiq (Past) |
| R-08 | Himoya kunida internet ulanishi uzilishi | 1 | 4 | 4 | Loyiha rahbari | Yumshatilgan |

## 4. Eng katta 3 risk uchun javob strategiyasi

| ID | Oldini olish va javob rejasi | Trigger |
|----|------------------------------|---------|
| R-01 | Oldini olish: `calculate_price` funksiyasiga kiruvchi qiymatlar validatsiyasi. Javob: chekka holatlar uchun unit-testlar. | Testda noto'g'ri narx chiqishi |
| R-02 | Oldini olish: `init_db()` orqali bazani avtomatik tashkil etish. Javob: demo ma'lumotlarni qayta tiklash. | Baza bo'sh qolishi |
| R-03 | Oldini olish: W6 ni kichik qismlarga bo'lish. Javob: W9 (QA) ni W5 tugashi bilan parallel (SS) boshlash. | 13-kunda buyurtma moduli tayyor bo'lmasligi |

## 5. 2–3 kunlik kechikish ssenariysi

Agar W6 (Buyurtma/narx JS) 2 kun kechiksa (15-kun o'rniga 17-kunda tugasa), W6 kritik yo'lda
turgani sababli W8, W9 va W10 ham 2 kunga suriladi va loyiha 19 kun o'rniga 21 kunda yakunlanadi.
Muddatni saqlab qolish uchun QA testlash (W9) avvalgi tayyor modullarda (W5) parallel boshlanadi.
