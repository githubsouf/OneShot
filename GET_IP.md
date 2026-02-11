# Quick IP Address Check

## Windows Command

**Quick command to find your IP:**
```powershell
ipconfig | findstr IPv4
```

**Or more detailed:**
```powershell
ipconfig | Select-String -Pattern "IPv4"
```

**For Wi-Fi specifically:**
```powershell
ipconfig | Select-String -Pattern "Wireless LAN adapter Wi-Fi" -Context 0,5
```

## Easy Way: Run the Batch File

Double-click `check_ip.bat` - it will show your IP address automatically!

## What to Look For

Look for the IP address under:
- **Wireless LAN adapter Wi-Fi** (if using Wi-Fi)
- **Ethernet adapter** (if using Ethernet)

Example output:
```
IPv4 Address. . . . . . . . . . . : 172.20.10.2
```

## Use on iPhone

Once you have your IP, access the app:
```
http://<YOUR_IP>:5000/
```

Example: `http://172.20.10.2:5000/`

## If IP Changed

1. Run `check_ip.bat` or `ipconfig | findstr IPv4`
2. Get the new IP address
3. Update the URL on your iPhone Safari
4. That's it!
