# PowerShell Commands - Quick Reference

## ✅ Connection Verified!

Your Arduino is connected and working! You saw:
```
[OK] Port opened successfully!
[RECEIVED] Arduino says:
Weight: -0.17 g
Weight: 0.02 g
[SUCCESS] Connection verified!
```

## 🚀 How to Run in PowerShell

### Important: PowerShell Syntax

In PowerShell, you need `.\` prefix to run files in current directory:

```powershell
.\start_with_arduino.bat COM3
```

**NOT:**
```powershell
start_with_arduino.bat COM3  ❌ (won't work)
```

## 📋 Complete Commands

### Option 1: Use Batch File
```powershell
cd C:\Users\HP\Desktop\OneShot
.\start_with_arduino.bat COM3
```

### Option 2: Direct PowerShell Command (Alternative)
```powershell
cd C:\Users\HP\Desktop\OneShot
$env:ARDUINO_PORT="COM3"
python server.py
```

## ✅ What You Should See

When server starts successfully:

```
========================================
OneShot - Start Server with Arduino
========================================

Setting ARDUINO_PORT=COM3

Starting server...
Press Ctrl+C to stop

╔═══════════════════════════════════════════════════════╗
║           OneShot Sunscreen Dispenser                ║
║              Server Starting...                      ║
╚═══════════════════════════════════════════════════════╝

✓ Arduino connected on COM3
✓ Arduino data reader thread started
✓ Server running on http://0.0.0.0:5000
→ Mobile UI: http://<PC_IP>:5000/
→ PC Dashboard: http://localhost:5000/dashboard

Waiting for events from mobile device...
```

## 🎯 Quick Copy-Paste

**Just copy and paste this:**

```powershell
cd C:\Users\HP\Desktop\OneShot
.\start_with_arduino.bat COM3
```

## 💡 PowerShell vs CMD

- **PowerShell**: Use `.\filename.bat`
- **CMD**: Use `filename.bat` (no prefix needed)

Both work, just different syntax!

---

**Your Arduino is ready! Now run:** `.\start_with_arduino.bat COM3` 🚀
