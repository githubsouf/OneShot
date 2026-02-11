@echo off
echo ========================================
echo OneShot - Find Your IP Address
echo ========================================
echo.
echo Your IP addresses:
echo.
ipconfig | findstr /i "IPv4"
echo.
echo ========================================
echo Look for the IP under "Wireless LAN adapter Wi-Fi"
echo Use this IP on your iPhone: http://<IP>:5000/
echo ========================================
pause
