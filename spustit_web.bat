@echo off
rem Spusti web, v pocitaci musi byt PHP (treba z XAMPP)
cd /d "%~dp0"

rem slozka s PHP, kdyz je XAMPP jinde, prepsat ji tady (na konci musi byt \)
set "PHP=C:\xampp\php\"
rem kdyz tam PHP neni, zkusi se najit jinde v pocitaci
if not exist "%PHP%php.exe" for %%i in (php.exe) do set "PHP=%%~dp$PATH:i"
if not exist "%PHP%php.exe" (
    echo PHP se nenaslo. Nainstaluj XAMPP, nebo uprav cestu v tomhle souboru.
    pause
    exit /b 1
)

rem web je dostupny jen z tohoto pocitace
start "HadWeb" /min "%PHP%php.exe" -n -d extension_dir="%PHP%ext" -d extension=pdo_sqlite -d date.timezone=Europe/Prague -S 127.0.0.1:8080 -t web
ping -n 2 127.0.0.1 >nul
start "" http://127.0.0.1:8080/

echo.
echo Web bezi na adrese http://127.0.0.1:8080/
echo Az skoncis, stiskni libovolnou klavesu a web se vypne.
pause >nul
for /f "tokens=5" %%p in ('netstat -ano ^| findstr /c:"127.0.0.1:8080 " ^| findstr /c:" 0.0.0.0:0 "') do taskkill /fi "PID eq %%p" /fi "IMAGENAME eq php.exe" /f >nul 2>&1
