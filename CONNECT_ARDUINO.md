# Connect Arduino - Quick Guide

## ✅ Your System Status

- **COM Port Found**: COM3 is available
- **Payment Flow**: Working perfectly! ✅
- **Arduino**: Not connected yet

## 🚀 Quick Setup (3 Steps)

### Step 1: Upload Arduino Code

1. Open Arduino IDE
2. Open `arduino/OneShot_Pump_Control.ino`
3. Select **Tools → Board** → Your Arduino (Uno/Nano/etc.)
4. Select **Tools → Port** → **COM3**
5. Click **Upload** button

Wait for "Done uploading" message.

### Step 2: Install PySerial (if not installed)

```powershell
pip install pyserial
```

### Step 3: Start Server with Arduino

**Option A: Use the batch file (Easiest)**
```cmd
start_with_arduino.bat COM3
```

**Option B: PowerShell**
```powershell
$env:ARDUINO_PORT="COM3"
python server.py
```

**Option C: CMD**
```cmd
set ARDUINO_PORT=COM3
python server.py
```

## ✅ Success Indicators

When Arduino connects, you'll see:
```
✓ Arduino connected on COM3
```

Instead of:
```
⚠ Arduino port not configured
```

## 🧪 Test It

1. **Complete payment** on iPhone (you already did this!)
2. **Check server terminal** - Should see:
   ```
   [ARDUINO] Sent: ENABLE_TIMED 7
   ```
3. **Within 7 seconds**: Press Arduino button
4. **Pump should run** while button held
5. **After 7 seconds**: Button auto-disables

## 🔍 Troubleshooting

### "PySerial not installed"
```powershell
pip install pyserial
```

### "Failed to connect to Arduino"
- Make sure Arduino is connected via USB
- Check COM port is correct (use `find_arduino_port.bat`)
- Close Arduino Serial Monitor (only one program can use port)
- Try unplugging and replugging USB cable

### "Button not working"
- Upload Arduino code first!
- Check button wired to pin 2 and GND
- Open Arduino Serial Monitor (9600 baud) to see messages
- Send `ENABLE 1` manually via Serial Monitor to test

### Wrong COM Port
Run `find_arduino_port.bat` to see all available ports.

## 📋 Current Status

From your logs:
- ✅ Payment initiated: Working
- ✅ Payment approved: Working  
- ⚠️ Arduino: Not connected (need to set ARDUINO_PORT=COM3)

## 🎯 Next Steps

1. Upload Arduino code to COM3
2. Run: `start_with_arduino.bat COM3`
3. Complete payment again
4. Press button within 7 seconds
5. Pump should run! 🎉
