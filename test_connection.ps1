# Test script to diagnose connection issues
Write-Host "=== OneShot Connection Diagnostics ===" -ForegroundColor Cyan
Write-Host ""

# Check server status
Write-Host "1. Checking if server is running..." -ForegroundColor Yellow
$listening = netstat -an | Select-String ":5000" | Select-String "LISTENING"
if ($listening) {
    Write-Host "   ✓ Server is listening on port 5000" -ForegroundColor Green
} else {
    Write-Host "   ✗ Server is NOT running!" -ForegroundColor Red
    Write-Host "   Run: python server.py" -ForegroundColor Yellow
}

Write-Host ""

# Check IP address
Write-Host "2. Checking IP address..." -ForegroundColor Yellow
$ipconfig = ipconfig | Select-String -Pattern "Wireless LAN adapter Wi-Fi" -Context 0,5
$ipMatch = $ipconfig | Select-String -Pattern "IPv4 Address"
if ($ipMatch) {
    $ip = ($ipMatch -split ":")[-1].Trim()
    Write-Host "   ✓ Your IP: $ip" -ForegroundColor Green
    Write-Host "   iPhone URL: http://$ip`:5000/" -ForegroundColor Cyan
} else {
    Write-Host "   ✗ Could not find IP address" -ForegroundColor Red
}

Write-Host ""

# Check firewall rule
Write-Host "3. Checking firewall rule..." -ForegroundColor Yellow
$firewallRule = netsh advfirewall firewall show rule name="OneShot Flask Server" 2>&1
if ($firewallRule -match "No rules match") {
    Write-Host "   ✗ Firewall rule NOT found!" -ForegroundColor Red
    Write-Host "   Run add_firewall_rule.bat as Administrator" -ForegroundColor Yellow
} else {
    Write-Host "   ✓ Firewall rule exists" -ForegroundColor Green
}

Write-Host ""

# Check network type
Write-Host "4. Checking network profile..." -ForegroundColor Yellow
$profile = Get-NetConnectionProfile | Where-Object {$_.InterfaceAlias -like "*Wi-Fi*"}
if ($profile) {
    Write-Host "   Network: $($profile.Name)" -ForegroundColor Cyan
    Write-Host "   Category: $($profile.NetworkCategory)" -ForegroundColor Cyan
    
    if ($profile.NetworkCategory -eq "Public") {
        Write-Host "   ⚠ Public network - Windows Firewall may be stricter" -ForegroundColor Yellow
    }
}

Write-Host ""

# University network warning
if ($ipconfig -match "univ-angers") {
    Write-Host "⚠ WARNING: University Network Detected!" -ForegroundColor Red
    Write-Host "   University networks often have:" -ForegroundColor Yellow
    Write-Host "   - Client isolation (devices cannot communicate)" -ForegroundColor Yellow
    Write-Host "   - Network segmentation" -ForegroundColor Yellow
    Write-Host "   - Strict firewall rules" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "   SOLUTIONS:" -ForegroundColor Cyan
    Write-Host "   1. Try connecting both devices to a personal hotspot" -ForegroundColor White
    Write-Host "   2. Contact IT support to allow device-to-device communication" -ForegroundColor White
    Write-Host "   3. Use a different network (home Wi-Fi, mobile hotspot)" -ForegroundColor White
}

Write-Host ""
Write-Host "=== End Diagnostics ===" -ForegroundColor Cyan
