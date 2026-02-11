# Arduino Connection Verification

## 🔍 Current Issue

**Error**: `PermissionError(13, 'Access is denied.)`

This means **COM3 is locked** by another program.

## ✅ Solution Steps

### Step 1: Close Arduino IDE Serial Monitor

**IMPORTANT**: Arduino IDE Serial Monitor locks the COM port. You must close it!

1. Open Arduino IDE
2. Look for "Serial Monitor" window
3. **Close it completely**
4. Or close Arduino IDE entirely

### Step 2: Check for Other Programs

Make sure no other programs are using COM3:
- Arduino IDE Serial Monitor
- PuTTY
- Tera Term
- Any other serial terminal

### Step 3: Verify Arduino is Connected

1. Open Device Manager
2. Look under "Ports (COM & LPT)"
3. You should see "Arduino Uno" or similar on COM3
4. If not visible, unplug and replug USB cable

### Step 4: Test Connection Again

Run the test script:
```cmd
python test_arduino_connection.py COM3
```

Or use the batch file:
```cmd
start_with_arduino.bat COM3
```

## ✅ Expected Success Output

When working correctly, you should see:
```
[OK] Connected to COM3!
[SEND] Testing ENABLE_TIMED 7 command...
[RECV] Arduino response:
   Button enabled for 7 seconds
[SUCCESS] Connection test successful!
```

## 🚀 Quick Fix Checklist

- [ ] Close Arduino IDE Serial Monitor
- [ ] Close Arduino IDE (optional but recommended)
- [ ] Verify Arduino shows in Device Manager
- [ ] Run: `python test_arduino_connection.py COM3`
- [ ] If successful, run: `start_with_arduino.bat COM3`

## 📋 Current Status

- ✅ PySerial: Installed
- ✅ COM Port: COM3 available
- ⚠️ Connection: Port locked (close Serial Monitor!)

## 🎯 Next Steps

1. **Close Serial Monitor** in Arduino IDE
2. Run: `python test_arduino_connection.py COM3`
3. If successful, start server: `start_with_arduino.bat COM3`
4. Complete payment on iPhone
5. Arduino should receive `ENABLE_TIMED 7` command!
