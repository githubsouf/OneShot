@echo off
echo Adding Windows Firewall rule for OneShot server (port 5000)...
netsh advfirewall firewall add rule name="OneShot Flask Server" dir=in action=allow protocol=TCP localport=5000
if %errorlevel% == 0 (
    echo.
    echo SUCCESS! Firewall rule added.
    echo You can now access the server from your iPhone.
    echo.
    echo Your server URL: http://172.18.25.55:5000/
) else (
    echo.
    echo ERROR: Failed to add firewall rule.
    echo Make sure you're running this as Administrator!
    echo Right-click this file and select "Run as administrator"
)
pause
