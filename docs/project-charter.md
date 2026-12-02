# Loyiha xartiyasi — Taksi xizmatini boshqarish tizimi

## 1. Umumiy ma'lumot

| Band | Mazmuni |
|------|---------|
| Loyiha nomi | Taksi xizmatini boshqarish tizimi (`taksi-boshqaruv`) |
| Mas'ul | Olimboyeva Yoqutoy |
| Guruh | 233-guruh |
| Muddat | 4 hafta |
| Repozitoriy | https://github.com/USERNAME/taksi-boshqaruv |

## 2. Muammo

Taksi xizmatida buyurtmalar telefon orqali qabul qilinsa, haydovchilarning band/bo'sh holati,
safar masofasi va yakuniy narxi, shuningdek to'lovlar daftarda yoki tarqoq jadvallarda yuritilsa:
buyurtmalar chalkashadi, narx noto'g'ri hisoblanadi, bo'sh haydovchini topish sekinlashadi va
kunlik tushumni hisoblash qiyinlashadi.

## 3. Loyiha xartiyasi

| Band | Mazmuni |
|------|---------|
| Maqsad | Taksi buyurtmalari, haydovchilar holati, yo'nalishlar va to'lovlarni bitta tizimda hisobga olish |
| Natija | Ishlaydigan MVP: FastAPI (REST API) + SQLite backend va Tailwind CSS dashboard (Rollar, Haydovchilar, Mijozlar, Yo'nalishlar, Buyurtmalar, To'lovlar) |
| Foydalanuvchilar | Administrator, Dispatcher, Haydovchi, Mijoz |
| Muddat | 4 hafta |
| Resurslar | 1 talaba, Python 3.11+, FastAPI, SQLAlchemy, SQLite, HTML5/Tailwind CSS, GitHub, PowerShell |
| Mas'ul | Olimboyeva Yoqutoy |
| KPI | 4 ta rol tizimga kiradi; kamida 20 ta demo yozuv va buyurtma xatosiz bajariladi; masofaga qarab narx avtomatik hisoblanadi |
| Xatarlar | Talablar o'zgarishi; narx hisoblashda xatolik; SQLite bazasining o'chib ketishi |
| Cheklovlar | MVP faqat lokal serverda ishlaydi (SQLite); onlayn to'lov shlyuzi (Click/Payme) integratsiyasi yo'q |

### Qamrov (Scope)

**Qamrovga kiradi:**
- Rollar bo'yicha tizimga kirish;
- Haydovchi, mijoz va yo'nalishlarni qo'shish/tahrirlash/o'chirish (CRUD);
- Buyurtma yaratish, haydovchi tayinlash va holatini o'zgartirish;
- Masofaga qarab narxni avtomatik hisoblash;
- To'lovni yaratish va tasdiqlash;
- Dashboard statistikasi va Swagger API hujjatlari.

**Qamrovga kirmaydi (Out-of-Scope):**
- Mobil ilova (Android/iOS);
- Real vaqtda GPS orqali haydovchini xarita kuzatuvi;
- Onlayn to'lov shlyuzi (Click, Payme);
- Shtrix-kod / SMS xabarnoma.

## 4. To'rt haftalik bosqichlar

| Hafta | Ish | Nazorat nuqtasi (milestone) |
|-------|-----|------------------------------|
| 1 | Talablar va xartiya | Xartiya tasdiqlanadi |
| 2 | Backend (modellar, sxemalar, API) | CRUD endpointlar tayyor |
| 3 | Frontend dashboard va biznes-mantiq | Buyurtma va narx hisoblash ishlaydi |
| 4 | Test va namoyish | pytest + CI yashil, loyiha himoyaga tayyor |

## 5. Manfaatdor tomonlar

| Tomon | Manfaati |
|-------|----------|
| Xizmat rahbari | Kunlik tushum, buyurtmalar dinamikasi va haydovchilar bandlik darajasi |
| Administrator | Foydalanuvchilar, tariflar va tizim sozlamalarini boshqarish |
| Dispatcher | Buyurtmalarni qabul qilish va haydovchilarga taqsimlash |
| Haydovchi | O'z buyurtmalarini ko'rish va holatni yangilash |
| Mijoz | Taksi chaqirish va narxni oldindan bilish |
| O'qituvchi | Loyihaning talablarga mosligini va sifatini baholash |

## 6. O'lchanadigan muvaffaqiyat mezonlari

1. 20 ta demo yozuv (haydovchi, mijoz, yo'nalish) katalogda to'g'ri ko'rinadi.
2. Har bir yaratilgan buyurtmada narx masofaga qarab avtomatik hisoblanadi.
3. Buyurtma yaratish va narxni hisoblash 1 daqiqadan oshmaydi.
4. 4 ta rol (admin, dispatcher, driver, client) tizimga xatosiz kira oladi.
5. `pytest` orqali yozilgan barcha testlar va GitHub Actions CI yashil holatda o'tadi.
