@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
 py -3.12 -m venv .venv
 if errorlevel 1 goto fail
)
.venv\Scripts\python.exe -c "import numpy, scipy, matplotlib, pywt, tkinter, Crypto" 2>nul
if errorlevel 1 (
 .venv\Scripts\python.exe -m pip install -r requirements.txt
 if errorlevel 1 goto fail
)
.venv\Scripts\python.exe pnm.py --gui
if not errorlevel 1 exit /b
:fail
echo Check Python 3.12, Tk and the dependency installation.
pause

