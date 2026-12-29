@echo off
rem Spusti automatizovane testy, v pocitaci musi byt Python a Pygame
cd /d "%~dp0"

python testy\test_snake.py
python testy\test_databaze.py
pause
