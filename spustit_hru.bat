@echo off
rem Spusti hru, v pocitaci musi byt Python a Pygame
cd /d "%~dp0"

python hra\main.py
if errorlevel 1 (
    echo.
    echo Hra se nespustila. Zkontroluj Python a Pygame: python -m pip install pygame
    pause
)
