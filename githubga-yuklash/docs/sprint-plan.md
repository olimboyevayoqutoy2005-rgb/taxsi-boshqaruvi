# Sprint rejasi va Git workflow — Taksi xizmatini boshqarish tizimi

Jira Scrum loyihasi kaliti: **TXI** (Taxi Management).

## Product Backlog (8 ta issue)

| Kalit | Issue nomi | Prioritet | SP | Sprint |
|-------|------------|-----------|----|--------|
| TXI-1 | Rollar bo'yicha tizimga kirish (admin, dispatcher, driver, client) | Highest | 3 | Sprint 1 |
| TXI-2 | Haydovchilar moduli (CRUD) | High | 3 | Sprint 1 |
| TXI-3 | Mijozlar moduli (CRUD) | High | 5 | Sprint 1 |
| TXI-4 | Dashboard umumiy statistikasi | Medium | 4 | Sprint 1 |
| TXI-5 | Buyurtma yaratish va narxni hisoblash | Highest | 8 | Backlog |
| TXI-6 | To'lovni yaratish va tasdiqlash | Highest | 5 | Backlog |
| TXI-7 | Yo'nalishlar va masofa boshqaruvi | Medium | 3 | Backlog |
| TXI-8 | Tushum va buyurtmalar hisoboti | Low | 5 | Backlog |

## Sprint 1

- **Nomi va muddati:** Sprint 1 (2 hafta: 01.12.2026 – 14.12.2026), jami hajm: **15 SP**.
- **Sprint Goal:** "Foydalanuvchilar tizimga rol bilan kira oladigan va haydovchi/mijoz
  yozuvlarini boshqara oladigan boshlang'ich ishchi interfeysni tayyorlash."
- **3 ta kutilgan natija:** 1) 4 ta rol uchun ishlaydigan kirish; 2) haydovchi va mijoz CRUD; 3) Dashboard statistikasi.
- **Tanlash asosi:** Avval autentifikatsiya (TXI-1) va asosiy ma'lumot modullari (TXI-2, TXI-3)
  tayyor bo'lmasa, buyurtma va to'lovlar (TXI-5, TXI-6) ishlay olmaydi.

## Git workflow

```bash
git switch -c feature/login
# 1-commit: rollar bo'yicha kirish
git commit -am "TXI-1: add role-based login layout"
# 2-commit: login tekshiruvi
git commit -am "TXI-1: implement role-based login validation"

# main dan yangilanish olish va conflict hal qilish
git fetch origin && git merge origin/main
git add static/index.html && git commit -m "Resolve merge conflict in index.html"
git push -u origin feature/login
```

## Pull Request

| Ko'rsatkich | Tavsifi |
|-------------|---------|
| PR sarlavhasi | TXI-1: Rollar bo'yicha tizimga kirish (feature/login → main) |
| PR tavsifi | Jira Issue: TXI-1. 4 ta demo hisob va logout funksiyasi qo'shildi. |
| Review izohi | Reviewer: "Parol noto'g'ri kiritilganda input qizil chegaraga o'tsin va fokus qaytsin." |
| Tuzatish va Merge | Xato klassi qo'shildi, qayta commit qilindi va PR main branchga merge qilindi; TXI-1 → Done. |
