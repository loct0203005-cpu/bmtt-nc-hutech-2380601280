@echo off
rem Chay API (cong 5000). Lan dau se tu tao moi truong ao venv va cai Flask.
cd /d "%~dp0"

call setup_venv.bat
if errorlevel 1 (
    pause
    exit /b 1
)

echo.
echo API dang chay tai http://127.0.0.1:5000  (nhan Ctrl+C de dung)
echo.
"venv\Scripts\python.exe" api.py
pause
