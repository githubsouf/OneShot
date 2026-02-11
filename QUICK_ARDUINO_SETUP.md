# Quick Arduino Setup

## 🚀 Fast Setup (3 Steps)

### Step 1: Upload Arduino Code
1. Open `arduino/OneShot_Pump_Control.ino` in Arduino IDE
2. Select your board and COM port
3. Click Upload

### Step 2: Find COM Port

**Windows:**
```powershell
# Check Device Manager or run:
[System.IO.Ports.SerialPort]::getportnames()
```

**Common ports:** COM3, COM4, COM5

### Step 3: Run Server with Arduino

**Windows PowerShell:**
```powershell
$env:ARDUINO_PORT="COM3"
python server.py
```

Replace `COM3` with your actual port!

## ✅ How It Works

1. **Payment completed** → Arduino receives: `ENABLE_TIMED 7`
2. **Button enabled for 7 seconds** → User can press button
3. **Button pressed** → Pump runs (while held)
4. **After 7 seconds** → Button auto-disables
5. **Session done** → Arduino receives: `ENABLE 0`

## 🧪 Test It

1. Complete payment on iPhone
2. **Within 7 seconds**: Press Arduino button
3. Pump should run!
4. Wait 7 seconds → Button disabled

## 📋 Commands Sent

| Event | Command Sent |
|-------|--------------|
| Payment completed | `ENABLE_TIMED 7` |
| Session done | `ENABLE 0` |

## ⚠️ Troubleshooting

**"Arduino port not configured"**
- Set environment variable: `$env:ARDUINO_PORT="COM3"`

**"PySerial not installed"**
- Run: `pip install pyserial`

**"Failed to connect"**
- Check COM port is correct
- Make sure Arduino is connected via USB
- Close Arduino Serial Monitor (only one program can use port)

**Button not working**
- Check button wired to pin 2 and GND
- Send `ENABLE 1` via Serial Monitor to test
- Check Serial Monitor for status messages

---

**Full details:** See `ARDUINO_SETUP.md`
