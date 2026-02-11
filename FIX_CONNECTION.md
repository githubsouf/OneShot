# Fix: "Site Can't Be Reached - Took Too Long to Respond"

## Problem
Server works on PC (`localhost:5000`) but iPhone can't connect (`172.18.25.55:5000`).

**This is a Windows Firewall issue!**

## Solution: Add Firewall Rule

### Method 1: Run Batch File as Admin (Easiest)

1. **Right-click** `add_firewall_rule.bat` in File Explorer
2. Select **"Run as administrator"**
3. Click "Yes" when prompted
4. Wait for "SUCCESS!" message
5. Try accessing from iPhone again: `http://172.18.25.55:5000/`

### Method 2: Manual PowerShell (Admin)

1. **Right-click** Start button → **Windows PowerShell (Admin)** or **Terminal (Admin)**
2. Navigate to project folder:
   ```powershell
   cd C:\Users\HP\Desktop\OneShot
   ```
3. Run:
   ```powershell
   netsh advfirewall firewall add rule name="OneShot Flask Server" dir=in action=allow protocol=TCP localport=5000
   ```
4. You should see: `Ok.`
5. Try iPhone again: `http://172.18.25.55:5000/`

### Method 3: Windows Firewall GUI

1. Press `Win + R`, type `wf.msc`, press Enter
2. Click **"Inbound Rules"** in left panel
3. Click **"New Rule..."** in right panel
4. Select **"Port"** → Next
5. Select **"TCP"** → Enter port: **5000** → Next
6. Select **"Allow the connection"** → Next
7. Check all boxes: **Domain**, **Private**, **Public** → Next
8. Name: **"OneShot Flask Server"** → Finish
9. Try iPhone: `http://172.18.25.55:5000/`

## Verify It Worked

After adding the rule, test:

1. **On PC**: Should still work - `http://localhost:5000/`
2. **On iPhone**: Should now work - `http://172.18.25.55:5000/`

## Still Not Working?

### Check 1: Verify Server is Running
```powershell
netstat -an | findstr :5000
```
Should show: `TCP    0.0.0.0:5000           0.0.0.0:0              LISTENING`

### Check 2: Verify IP Address
```powershell
ipconfig
```
Look for Wi-Fi adapter IPv4: Should be `172.18.25.55`

### Check 3: Same Wi-Fi Network
- iPhone Settings → Wi-Fi → Check network name
- Must match PC's Wi-Fi network exactly

### Check 4: Disable VPN
- Turn off VPN on both PC and iPhone (if active)

### Check 5: Network Isolation
- Some public/campus Wi-Fi blocks device-to-device communication
- Try connecting both to a personal hotspot or home Wi-Fi

## Quick Test

After adding firewall rule, from iPhone Safari:
- Go to: `http://172.18.25.55:5000/`
- Should see the OneShot mobile UI
- If you see it, SUCCESS! 🎉
