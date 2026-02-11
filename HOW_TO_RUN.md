# How to Run the Server with Arduino

## 🚀 Method 1: Double-Click (Easiest)

1. **Open File Explorer**
2. **Navigate to**: `C:\Users\HP\Desktop\OneShot`
3. **Double-click**: `start_with_arduino.bat`
4. **A window will open** asking for COM port
5. **Type**: `COM3` (or your COM port)
6. **Press Enter**

## 🚀 Method 2: Command Prompt / PowerShell

### Step 1: Open Terminal

**Option A - Command Prompt:**
- Press `Win + R`
- Type `cmd`
- Press Enter

**Option B - PowerShell:**
- Press `Win + X`
- Select "Windows PowerShell" or "Terminal"

### Step 2: Navigate to Project Folder

```cmd
cd C:\Users\HP\Desktop\OneShot
```

### Step 3: Run the Batch File

**With COM port as argument:**
```cmd
start_with_arduino.bat COM3
```

**Or if it asks for input:**
```cmd
start_with_arduino.bat
```
Then type `COM3` when prompted

## 🚀 Method 3: Direct PowerShell Command (Alternative)

If the batch file doesn't work, use this directly:

```powershell
cd C:\Users\HP\Desktop\OneShot
$env:ARDUINO_PORT="COM3"
python server.py
```

## 📋 Complete Example Session

Here's what a complete session looks like:

```powershell
# 1. Open PowerShell
# (Press Win + X, select PowerShell)

# 2. Navigate to project
cd C:\Users\HP\Desktop\OneShot

# 3. Run with Arduino
start_with_arduino.bat COM3

# OR use direct command:
$env:ARDUINO_PORT="COM3"
python server.py
```

## ✅ What You Should See

When it works correctly:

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

## ⚠️ Common Issues

### "COM3 not found"
- Check Arduino is connected
- Run `find_arduino_port.bat` to see available ports
- Use the correct COM port number

### "Python not found"
- Make sure Python is installed
- Try: `python3 server.py` instead of `python server.py`

### "Permission denied"
- Close Arduino IDE Serial Monitor first
- Run PowerShell as Administrator if needed

## 🎯 Quick Start (Copy-Paste Ready)

**PowerShell:**
```powershell
cd C:\Users\HP\Desktop\OneShot
start_with_arduino.bat COM3
```

**Or direct command:**
```powershell
cd C:\Users\HP\Desktop\OneShot
$env:ARDUINO_PORT="COM3"
python server.py
```

---

**Yes, just type it in terminal!** But make sure you're in the right folder first. 🚀
