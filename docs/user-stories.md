# User Stories va Acceptance Criteria — Taksi xizmatini boshqarish tizimi

Uch rol: **Mijoz**, **Haydovchi**, **Dispatcher**. Har bir rol uchun 3 tadan, jami 9 ta User Story.

## User Stories

| ID | Rol | User Story |
|----|-----|------------|
| TXI-01 | Mijoz | Men mijoz sifatida qayerdan va qayerga borishni kiritsam, safar narxini oldindan bilmoqchiman, shunda qancha to'lashimni bilib turaman. |
| TXI-02 | Mijoz | Men mijoz sifatida taksi chaqirib, bo'sh haydovchi tayinlanishini xohlayman, shunda meni tez olib ketishadi. |
| TXI-03 | Mijoz | Men mijoz sifatida safar yakunida to'lovni amalga oshirmoqchiman, shunda xizmat uchun to'lov tasdiqlanadi. |
| TXI-04 | Haydovchi | Men haydovchi sifatida menga tayinlangan buyurtmalarni ko'rmoqchiman, shunda yo'nalishni bilib safarni boshlayman. |
| TXI-05 | Haydovchi | Men haydovchi sifatida buyurtma holatini (qabul qilindi, yo'lda, yakunlandi) yangilamoqchiman, shunda mijoz holatni kuzatadi. |
| TXI-06 | Haydovchi | Men haydovchi sifatida o'z holatimni (bo'sh/band) boshqarmoqchiman, shunda menga mos buyurtmalar keladi. |
| TXI-07 | Dispatcher | Men dispatcher sifatida email va parol orqali tizimga kirmoqchiman, shunda faqat vakolatli xodim ishlaydi. |
| TXI-08 | Dispatcher | Men dispatcher sifatida kunlik buyurtmalar va tushumni ko'rmoqchiman, shunda ish yuklamasini tahlil qilaman. |
| TXI-09 | Dispatcher | Men dispatcher sifatida demo ma'lumotlarni qayta tiklash imkoniga ega bo'lmoqchiman, shunda tizimni sinovdan o'tkazish oson bo'ladi. |

## Acceptance Criteria (har bir story uchun 3 ta)

| ID | Acceptance Criteria |
|----|---------------------|
| TXI-01 | 1) Noto'g'ri masofa (0 yoki manfiy) kiritilsa xato beriladi; 2) narx `base_price + 5000 + masofa×2500` formulasi bo'yicha hisoblanadi; 3) natija 2 xona aniqlikda yaxlitlanadi. |
| TXI-02 | 1) Buyurtma yaratilganda bo'sh haydovchi tanlanadi; 2) haydovchi yo'q bo'lsa buyurtma "pending" holatida qoladi; 3) tayinlangan haydovchi holati "busy" ga o'tadi. |
| TXI-03 | 1) To'lov yaratilganda holat "pending" bo'ladi; 2) tasdiqlanganda "paid" ga o'zgaradi; 3) to'lov summasi bo'sh bo'lsa buyurtma narxi olinadi. |
| TXI-04 | 1) Haydovchi faqat o'ziga tayinlangan buyurtmalarni ko'radi; 2) har birida safar boshlanish va tugash manzili ko'rinadi; 3) yangi buyurtma ro'yxat boshiga qo'shiladi. |
| TXI-05 | 1) Holat faqat ruxsat etilgan qiymatlardan biriga o'zgaradi; 2) "completed"/"cancelled" bo'lganda haydovchi "available"ga qaytadi; 3) o'zgarish darhol saqlanadi. |
| TXI-06 | 1) Holat "available"/"busy"/"offline" qiymatlaridan biri bo'ladi; 2) holat o'zgargach ro'yxat yangilanadi; 3) "offline" haydovchiga buyurtma tayinlanmaydi. |
| TXI-07 | 1) Noto'g'ri parolda xato xabari chiqadi; 2) rollar to'g'ri ajratiladi; 3) chiqish (Logout) sessiyani tozalaydi. |
| TXI-08 | 1) Jami tushum va buyurtmalar soni 100% to'g'ri hisoblanadi; 2) faqat "paid" to'lovlar tushumga qo'shiladi; 3) yangi buyurtmadan keyin ko'rsatkichlar yangilanadi. |
| TXI-09 | 1) Tasdiqlash oynasi so'raladi; 2) 20 ta demo yozuv qayta tiklanadi; 3) jarayondan keyin muvaffaqiyat xabari chiqadi. |

## Epic'larni INVEST bo'yicha bo'laklash

| Katta Story (Epic) | Kichik mustaqil story'lar |
|--------------------|----------------------------|
| Epic-1: Haydovchi va buyurtma boshqaruvi | TXI-04 (5 SP), TXI-05 (3 SP), TXI-06 (3 SP) |
| Epic-2: Buyurtma va to'lov moduli | TXI-01 (3 SP), TXI-02 (8 SP), TXI-03 (5 SP) |

## Planning Poker natijalari va ustuvor backlog (Jami: 37 SP)

| ID | Ustuvorlik | Yakuniy SP |
|----|------------|------------|
| TXI-07 — Login va rollar | Must Have (High) | 3 |
| TXI-01 — Narxni hisoblash | Must Have (High) | 3 |
| TXI-02 — Buyurtma va haydovchi tayinlash | Must Have (High) | 8 |
| TXI-06 — Haydovchi holati | Should Have (Medium) | 5 |
| TXI-04 — Tayinlangan buyurtmalar | Should Have (Medium) | 5 |
| TXI-05 — Buyurtma holatini yangilash | Should Have (Medium) | 3 |
| TXI-08 — Tushum va buyurtma hisobotlari | Should Have (Medium) | 5 |
| TXI-03 — To'lovni tasdiqlash | Should Have (Medium) | 5 |
| TXI-09 — Demo ma'lumotlarni tiklash | Could Have (Low) | 2 |
