# 🚕 Taksi xizmatini boshqarish tizimi

Zamonaviy, to'liq ishlaydigan veb-ilova: **FastAPI** (backend) + **Tailwind CSS** dashboard (frontend).
Loyiha haydovchilar, mijozlar, yo'nalishlar, buyurtmalar va to'lovlarni boshqarish uchun to'liq REST API va qulay boshqaruv panelini taqdim etadi.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.165-009688)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.1-red)
![License](https://img.shields.io/badge/license-MIT-green)

---

## ✨ Xususiyatlar

- 🧑‍✈️ **Haydovchilar** — qo'shish, tahrirlash, o'chirish, holatini boshqarish (bo'sh / band / oflayn)
- 👤 **Mijozlar** — ro'yxatga olish va boshqarish
- 🗺️ **Yo'nalishlar** — marshrutlar, masofa va boshlang'ich narx
- 📦 **Buyurtmalar** — yaratish, haydovchi tayinlash, holatini o'zgartirish
- 💳 **To'lovlar** — yaratish va tasdiqlash (cash / card / online)
- 💰 **Avtomatik narx hisoblash** — masofaga qarab
- 📊 **Real vaqt statistikasi** — dashboard ko'rsatkichlari
- 📘 **Swagger UI** — avtomatik API hujjatlari (`/docs`)
- ✅ **Pytest** — 9+ unit-test
- ⚙️ **GitHub Actions CI** — har bir push va PR'da avtomatik test

---

## 🏗️ Arxitektura

```
taksi-boshqaruv/
├── app/
│   ├── __init__.py
│   ├── database.py      # SQLite + SQLAlchemy ulanish
│   ├── models.py        # Driver, Client, Route, Order, Payment modellari
│   ├── schemas.py       # Pydantic sxemalari (validatsiya)
│   ├── crud.py          # Biznes-logika va CRUD amallari
│   └── main.py          # FastAPI endpointlar + statik frontend
├── static/
│   └── index.html       # Tailwind CSS boshqaruv paneli (SPA)
├── tests/
│   ├── conftest.py      # Pytest fixturalar (isolated test DB)
│   └── test_api.py      # Unit va API testlari
├── .github/workflows/ci.yml
├── requirements.txt
├── .gitignore
└── README.md
```

### Ma'lumotlar modeli

```
Driver  1 ────< Order >──── 1 Client
                  │
Route   1 ────────┘
                  │
                  └──── 1 Payment
```

---

## 🚀 Ishga tushirish

### 1. Repozitoriyni klonlash

```bash
git clone https://github.com/SIZNING_USERNAME/taksi-boshqaruv.git
cd taksi-boshqaruv
```

### 2. Virtual muhit yaratish

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

### 4. Serverni ishga tushirish

```bash
uvicorn app.main:app --reload
```

- 🖥️ **Boshqaruv paneli:** http://127.0.0.1:8000
- 📘 **Swagger API:** http://127.0.0.1:8000/docs
- 📕 **ReDoc:** http://127.0.0.1:8000/redoc

---

## 🧪 Testlarni ishga tushirish

```bash
pytest -v
```

Testlar izolyatsiya qilingan in-memory SQLite bazasida ishlaydi va real ma'lumotlarga ta'sir qilmaydi.

---

## 📡 Asosiy API endpointlar

| Metod | Endpoint | Tavsif |
|-------|----------|--------|
| `GET` | `/api/health` | Server holati |
| `GET` | `/api/stats` | Dashboard statistikasi |
| `POST` | `/api/drivers` | Haydovchi qo'shish |
| `GET` | `/api/drivers` | Haydovchilar ro'yxati |
| `PATCH` | `/api/drivers/{id}` | Haydovchini yangilash |
| `DELETE` | `/api/drivers/{id}` | Haydovchini o'chirish |
| `POST` | `/api/clients` | Mijoz ro'yxatga olish |
| `POST` | `/api/routes` | Yo'nalish qo'shish |
| `POST` | `/api/orders` | Buyurtma yaratish (narx avto-hisoblanadi) |
| `PATCH` | `/api/orders/{id}` | Buyurtma holatini o'zgartirish |
| `POST` | `/api/payments` | To'lov yaratish |
| `PATCH` | `/api/payments/{id}/confirm` | To'lovni tasdiqlash |

### Narx hisoblash formulasi

```
narx = base_price + 5000 (bazaviy) + masofa_km × 2500
```

### Misol (cURL)

```bash
# Haydovchi qo'shish
curl -X POST http://127.0.0.1:8000/api/drivers \
  -H "Content-Type: application/json" \
  -d '{"full_name":"Ali Valiyev","phone":"+998901112233","car_model":"Cobalt","car_number":"01 A 123 BC"}'
```

---

## ⚙️ GitHub Actions (CI)

`.github/workflows/ci.yml` fayli har bir `push` va `pull_request`da:
1. Python 3.11 / 3.12 / 3.13 muhitlarini tayyorlaydi
2. Kutubxonalarni o'rnatadi
3. `pytest` orqali barcha testlarni ishga tushiradi

---

## 🛠️ Texnologiyalar

| Qatlam | Texnologiya |
|--------|-------------|
| Backend | Python, FastAPI, Uvicorn |
| ORM / DB | SQLAlchemy 2.0, SQLite |
| Validatsiya | Pydantic v2 |
| Frontend | HTML5, Tailwind CSS, Vanilla JS |
| Testlar | Pytest, HTTPX |
| CI/CD | GitHub Actions |

---

## 📄 Litsenziya

MIT License — erkin foydalanish mumkin.
