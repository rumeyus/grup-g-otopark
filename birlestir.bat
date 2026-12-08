@echo off
REM rapor/0*.md dosyalarini rapor/rapor.md icinde birlestirir (Windows).
cd /d "%~dp0"
python birlestir.py
if errorlevel 1 pause
