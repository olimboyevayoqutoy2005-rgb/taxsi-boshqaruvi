@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   TAKSI XIZMATINI BOSHQARISH TIZIMI
echo ============================================
echo.

if not exist "venv\Scripts\python.exe" (
    echo [1/2] Virtual muhit yaratilmoqda...
    py -m venv venv
    echo [2/2] Kutubxonalar ornatilmoqda...
    "venv\Scripts\python.exe" -m pip install --upgrade pip
    "venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 (
        echo Asosiy manba ishlamadi, zaxira manbadan urinib ko'riladi...
        "venv\Scripts\python.exe" -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    )
)

echo.
echo Server ishga tushirilmoqda...
echo.
echo Kompyuterda oching:   http://127.0.0.1:8000
echo Telefonda (bir xil Wi-Fi tarmoqda) oching:
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do echo    http://%%a:8000
echo.
echo (Bu oynani yopmang; to'xtatish uchun Ctrl+C bosing)
echo.
start "" http://127.0.0.1:8000
"venv\Scripts\python.exe" -m uvicorn app.main:app --host 0.0.0.0 --port 8000
pause
