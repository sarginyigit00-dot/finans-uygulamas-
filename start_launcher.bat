@echo off
chcp 65001 >nul
title Ajan Launcher

echo.
echo =============================================
echo    🤖 AJAN LAUNCHER BAŞLATILIYOR 🤖
echo =============================================
echo.

REM Python'un yüklü olup olmadığını kontrol et
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python bulunamadı! Lütfen Python'u yükleyin.
    echo    İndirme: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✓ Python bulundu
echo.

REM Gerekli kütüphaneleri kontrol et
echo Gerekli kütüphaneler kontrol ediliyor...
python -c "import requests, bs4" >nul 2>&1
if errorlevel 1 (
    echo.
    echo ⚠️  Bazı kütüphaneler eksik. Yüklemek ister misiniz?
    set /p install="Otomatik yükle? (E/H): "
    if /i "%install%"=="E" (
        echo.
        echo Kütüphaneler yükleniyor...
        pip install -r requirements.txt
        echo.
    )
)

echo.
echo Launcher başlatılıyor...
echo.

REM Launcher'ı çalıştır
python launcher.py

pause
