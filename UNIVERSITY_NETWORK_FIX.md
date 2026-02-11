# University Network Connection Issue

## Problem
You're on a **university network** (`ad.univ-angers.fr`). University Wi-Fi often has **client isolation** enabled, which prevents devices from communicating with each other.

## Immediate Solutions

### Solution 1: Use Mobile Hotspot (Easiest)

1. **On your iPhone**: Settings → Personal Hotspot → Turn on
2. **On your PC**: Connect to iPhone's hotspot Wi-Fi
3. **Get new IP**: Run `ipconfig` to get new IP address
4. **Access from iPhone**: Use the new IP address

This bypasses university network restrictions completely.

### Solution 2: Add Firewall Rule First

Even if university network blocks it, add the firewall rule anyway:

1. **Right-click** `add_firewall_rule.bat` → **Run as administrator**
2. Or run in PowerShell (Admin):
   ```powershell
   netsh advfirewall firewall add rule name="OneShot Flask Server" dir=in action=allow protocol=TCP localport=5000
   ```

### Solution 3: Try Different Port

Some networks block common ports. Try port 8080:

1. Stop current server (Ctrl+C)
2. Set port: `$env:PORT=8080`
3. Start server: `python server.py`
4. Add firewall rule for port 8080
5. Access: `http://172.18.25.55:8080/`

### Solution 4: Contact IT Support

Ask university IT to:
- Allow device-to-device communication on Wi-Fi
- Whitelist your PC's MAC address for local network access
- Or provide a development network without client isolation

## Quick Test: Mobile Hotspot

**Fastest way to verify it's a network issue:**

1. Turn on iPhone Personal Hotspot
2. Connect PC to iPhone hotspot
3. Get new IP: `ipconfig` (will be different, like 172.20.10.x)
4. Start server: `python server.py`
5. Add firewall rule
6. Access from iPhone: `http://<NEW_IP>:5000/`

If this works, it confirms university network is blocking device-to-device communication.

## Current Status

- ✅ Server is running correctly
- ✅ IP address: 172.18.25.55
- ❌ Firewall rule: NOT added yet
- ⚠️ Network: University (may have client isolation)

## Next Steps

1. **First**: Add firewall rule (run `add_firewall_rule.bat` as admin)
2. **If still fails**: Try mobile hotspot method
3. **If hotspot works**: Confirms university network restriction
