@echo off
rem Tao moi truong ao venv va cai thu vien (chi chay lan dau). Duoc goi boi run_api.bat / run_web.bat.
rem Tu tim Python theo thu tu: lenh "py", lenh "python", roi cac thu muc cai dat pho bien.
rem => Khong can tick "Add Python to PATH".
cd /d "%~dp0"

if exist "venv\Scripts\python.exe" goto :done

echo [1/2] Dang tao moi truong ao venv...
py -3 -m venv venv >nul 2>&1
if exist "venv\Scripts\python.exe" goto :install
python -m venv venv >nul 2>&1
if exist "venv\Scripts\python.exe" goto :install
for /d %%D in ("%LocalAppData%\Programs\Python\Python3*" "%ProgramFiles%\Python3*") do (
    if not exist "venv\Scripts\python.exe" if exist "%%~D\python.exe" "%%~D\python.exe" -m venv venv
)
if not exist "venv\Scripts\python.exe" goto :nopython

:install
echo [2/2] Dang cai thu vien tu requirements.txt...
"venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :pipfail

:done
exit /b 0

:nopython
echo.
echo LOI: khong tim thay Python tren may.
echo Hay cai Python tai https://www.python.org/downloads/ (nho tick "Add Python to PATH"), roi chay lai.
exit /b 1

:pipfail
echo.
echo LOI: cai thu vien that bai. Kiem tra ket noi mang roi chay lai.
rmdir /s /q venv >nul 2>&1
exit /b 1
