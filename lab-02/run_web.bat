@echo off
rem Chay giao dien web (cong 5050). Lan dau se tu tao moi truong ao venv va cai Flask.
cd /d "%~dp0"

call setup_venv.bat
if errorlevel 1 (
    pause
    exit /b 1
)

echo.
echo Web dang chay tai http://127.0.0.1:5050  (nhan Ctrl+C de dung)
echo.
start "" http://127.0.0.1:5050
"venv\Scripts\python.exe" app.py
pause
