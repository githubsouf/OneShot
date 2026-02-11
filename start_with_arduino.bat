@echo off
echo ========================================
echo OneShot - Start Server with Arduino
echo ========================================
echo.

REM Check if COM port is provided as argument
if "%1"=="" (
    echo Usage: start_with_arduino.bat COM3
    echo.
    echo Available COM ports:
    powershell -Command "[System.IO.Ports.SerialPort]::getportnames()"
    echo.
    echo Please provide COM port number.
    echo Example: start_with_arduino.bat COM3
    pause
    exit /b 1
)

set ARDUINO_PORT=%1
echo Setting ARDUINO_PORT=%ARDUINO_PORT%
echo.
echo Starting server...
echo Press Ctrl+C to stop
echo.
python server.py
