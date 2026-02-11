# Complete Setup Guide - OneShot with Load Cell Integration

## 🎯 What We're Doing

Integrating your existing load cell code with PC control:
- ✅ Keep all your load cell functionality
- ✅ Add PC enable/disable control
- ✅ Send real-time data (volume, weight) to PC
- ✅ Button only works when enabled from PC (7 seconds after payment)

## 📋 Step-by-Step Instructions

### STEP 1: Check Arduino Connection

**Find your COM port:**
```powershell
[System.IO.Ports.SerialPort]::getportnames()
```

Or run: `find_arduino_port.bat`

**Note the COM port** (e.g., COM3, COM4, COM5)

### STEP 2: Upload Arduino Code

1. **Open Arduino IDE**
2. **Open file**: `arduino/OneShot_With_LoadCell.ino`
3. **Select Board**: Tools → Board → Your Arduino
4. **Select Port**: Tools → Port → **YOUR COM PORT** (from Step 1)
5. **Click Upload**
6. **Wait for "Done uploading"**
7. **IMPORTANT**: Close Serial Monitor window!

### STEP 3: Test Connection

**Replace COM3 with your actual port:**

```cmd
python test_connection_simple.py COM3
```

**Expected success:**
```
[OK] Port opened successfully!
[RECEIVED] Arduino says:
SYSTEM READY
Waiting for PC enable command...
[SUCCESS] Connection verified!
```

**If error:**
- Close Arduino IDE Serial Monitor
- Check Arduino is connected via USB
- Verify COM port in Device Manager
- Try unplugging/replugging USB cable

### STEP 4: Start Server

**Replace COM3 with your actual port:**

**Option A - Batch file:**
```cmd
start_with_arduino.bat COM3
```

**Option B - PowerShell:**
```powershell
$env:ARDUINO_PORT="COM3"
python server.py
```

**Expected output:**
```
✓ Arduino connected on COM3
✓ Arduino data reader thread started
```

### STEP 5: Test Complete Flow

1. **Open iPhone**: `http://172.20.10.2:5000/`
2. **Select cream** → **Pay €10** → **Complete payment**
3. **Server sends**: `ENABLE_TIMED 7` to Arduino
4. **Within 7 seconds**: Press Arduino button
5. **Watch server terminal** - You should see:
   ```
   [ARDUINO] Button enabled
   [ARDUINO] Distribution started
   [ARDUINO] Volume: 5.2 ml | Weight: 5.2 g
   [ARDUINO] Volume: 10.5 ml | Weight: 10.5 g
   [ARDUINO] Distribution stopped - Final: 15.0 ml (15.0 g)
   ```

## 🔍 Verify Everything Works

### Test 1: Connection
```cmd
python test_connection_simple.py COM3
```
✅ Should show: `[SUCCESS] Connection verified!`

### Test 2: Server Terminal
When payment completes:
✅ Should show: `[ARDUINO] Sent: ENABLE_TIMED 7`

### Test 3: Load Cell Data
When button pressed:
✅ Should show real-time volume/weight updates

### Test 4: API Data
Open browser: `http://localhost:5000/api/arduino`

Should show:
```json
{
  "status": "success",
  "data": {
    "volume": 15.0,
    "weight": 15.0,
    "status": "stopped",
    "pump_running": false,
    "button_enabled": false,
    "last_update": "2026-02-11T10:30:00"
  }
}
```

## 📊 What Changed in Your Code

### Your Original Code (Kept):
- ✅ Load cell initialization (`scale.begin()`)
- ✅ Weight reading (`scale.readWeight()`)
- ✅ Volume calculation (`volumeVerse = poidsConsomme / DENSITE_CREME`)
- ✅ Button reading (`digitalRead(buttonPin)`)
- ✅ Pump control (`digitalWrite(motorA/B)`)

### Added Features:
- ✅ PC control: `buttonEnabled` flag
- ✅ Timeout: 7-second enable window
- ✅ Data output: Sends to PC via Serial
- ✅ Status messages: START, STOP, ENABLED, DISABLED

## 🔧 Troubleshooting

### "FileNotFoundError" - COM port not found
- Check Arduino is connected
- Run `find_arduino_port.bat` to see available ports
- Update COM port in commands

### "PermissionError" - Port locked
- Close Arduino IDE Serial Monitor
- Close any other serial programs
- Try unplugging/replugging USB

### "HX711 not ready"
- Check load cell wiring
- Verify I2C address (0x64)
- Check power supply

### No data appearing
- Verify Arduino code uploaded
- Check serial connection (run test script)
- Make sure button is enabled (payment completed)

### Button not working
- Check PC sent `ENABLE_TIMED 7` command
- Verify button wired to pin 2 and GND
- Check button enable timeout hasn't expired

## 📝 Quick Reference

### Arduino Messages → PC
- `SYSTEM READY` - Arduino initialized
- `DISTRIBUTION_START` - Button pressed, pumping started
- `DATA:VOLUME:X:WEIGHT:Y:STATUS:PUMPING` - Real-time data
- `DISTRIBUTION_STOP:VOLUME:X:WEIGHT:Y` - Pumping stopped
- `BUTTON_ENABLED` - Button enabled by PC
- `BUTTON_DISABLED` - Button disabled

### PC Commands → Arduino
- `ENABLE_TIMED 7` - Enable button for 7 seconds
- `ENABLE 1` - Enable button indefinitely
- `ENABLE 0` - Disable button
- `PUMP_OFF` - Stop pump immediately
- `STATUS` - Request status report

## ✅ Final Checklist

- [ ] Found COM port (run `find_arduino_port.bat`)
- [ ] Uploaded `arduino/OneShot_With_LoadCell.ino`
- [ ] Closed Arduino Serial Monitor
- [ ] Tested connection (`test_connection_simple.py`)
- [ ] Started server with Arduino (`start_with_arduino.bat COM3`)
- [ ] Completed payment on iPhone
- [ ] Pressed Arduino button within 7 seconds
- [ ] Verified data appears in server terminal

---

**Follow these steps exactly and everything will work perfectly!** 🚀
