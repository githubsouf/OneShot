@echo off
echo ========================================
echo OneShot - Arduino Port Diagnostic
echo ========================================
echo.

echo Checking available COM ports...
echo.
powershell -Command "[System.IO.Ports.SerialPort]::getportnames()"
echo.

echo ========================================
echo IMPORTANT: Close Arduino IDE Serial Monitor!
echo ========================================
echo.
echo The port is locked if:
echo - Arduino IDE Serial Monitor is open
echo - Another program is using COM3
echo.
echo Steps to fix:
echo 1. Close Arduino IDE Serial Monitor
echo 2. Close any other serial terminal programs
echo 3. Try connecting again
echo.
echo ========================================
pause
