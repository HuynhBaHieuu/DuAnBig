@echo off
cd /d "%~dp0"
if exist .venv\Scripts\activate.bat call .venv\Scripts\activate.bat
if not exist demo.sqlite3 tar -xf test\demo_sqlite.zip
echo Dang reset du lieu demo, doi khoang 1-2 phut...
python manage.py load_demo demo.sqlite3 --yes
if errorlevel 1 goto loi
python manage.py shell < nap_csv_mo_phong.py
if errorlevel 1 goto loi
echo.
echo XONG - vao web kiem tra SIM-PCB40 hien WAPE 6,76%
pause
exit /b
:loi
echo.
echo CO LOI - chup man hinh gui lai
pause
