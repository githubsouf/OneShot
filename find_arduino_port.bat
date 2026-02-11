@echo off
echo ========================================
echo OneShot - Find Arduino COM Port
echo ========================================
echo.
echo Available COM ports:
echo.
powershell -Command "[System.IO.Ports.SerialPort]::getportnames()"
echo.
echo ========================================
echo To use Arduino, run:
echo   start_with_arduino.bat COM3
echo.
echo (Replace COM3 with your actual port)
echo ========================================
pause
