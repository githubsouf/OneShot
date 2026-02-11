# Complete Setup Steps - OneShot with Load Cell

## ✅ Step-by-Step Instructions

### Step 1: Test Arduino Connection First

**IMPORTANT**: Close Arduino IDE Serial Monitor before testing!

```cmd
python test_connection_simple.py COM3
```

**Expected output:**
```
[OK] Port opened successfully!
[RECEIVED] Arduino says:
SYSTEM READY
Waiting for PC enable command...
[SUCCESS] Connection verified!
```

If you see errors, check:
- Arduino IDE Serial Monitor is closed
- Arduino is connected via USB
- COM port is correct (check Device Manager)

### Step 2: Upload New Arduino Code

1. **Open Arduino IDE**
2. **Open**: `arduino/OneShot_With_LoadCell.ino`
3. **Select Board**: Tools → Board → Your Arduino (Uno/Nano/etc.)
4. **Select Port**: Tools → Port → COM3
5. **Upload** the code
6. **Close Serial Monitor** (important!)

The new code:
- ✅ Keeps all your load cell functionality
- ✅ Adds PC control (enable/disable button)
- ✅ Sends data to PC (volume, weight)
- ✅ Button only works when enabled from PC

### Step 3: Start Server with Arduino

**Option A: Use batch file**
```cmd
start_with_arduino.bat COM3
```

**Option B: PowerShell**
```powershell
$env:ARDUINO_PORT="COM3"
python server.py
```

**Expected output:**
```
✓ Arduino connected on COM3
✓ Arduino data reader thread started
```

### Step 4: Test Complete Flow

1. **Complete payment** on iPhone
2. **Server sends**: `ENABLE_TIMED 7` to Arduino
3. **Arduino enables button** for 7 seconds
4. **Press Arduino button** (within 7 seconds)
5. **Pump runs** and load cell sends data:
   ```
   [ARDUINO] Volume: 12.5 ml | Weight: 12.5 g
   ```
6. **Release button** → Pump stops
7. **After 7 seconds** → Button auto-disables

## 📊 Data Flow

### Arduino → PC
- Volume (ml) - real-time during pumping
- Weight (g) - real-time during pumping
- Status messages (START, STOP, ENABLED, DISABLED)

### PC → Arduino
- `ENABLE_TIMED 7` - Enable button for 7 seconds
- `ENABLE 0` - Disable button
- `PUMP_OFF` - Stop pump immediately
- `STATUS` - Request status

## 🔍 Verify It's Working

### Check 1: Connection
```cmd
python test_connection_simple.py COM3
```
Should show: `[SUCCESS] Connection verified!`

### Check 2: Server Terminal
When payment completes, you should see:
```
[ARDUINO] Sent: ENABLE_TIMED 7
[ARDUINO] Button enabled
```

### Check 3: Load Cell Data
When button pressed, you should see:
```
[ARDUINO] Distribution started
[ARDUINO] Volume: 5.2 ml | Weight: 5.2 g
[ARDUINO] Volume: 10.5 ml | Weight: 10.5 g
[ARDUINO] Distribution stopped - Final: 15.0 ml (15.0 g)
```

### Check 4: API Endpoint
Open in browser: `http://localhost:5000/api/arduino`

Should show JSON with:
```json
{
  "status": "success",
  "data": {
    "volume": 15.0,
    "weight": 15.0,
    "status": "stopped",
    "pump_running": false,
    "button_enabled": false
  }
}
```

## 🎯 What Changed

### Your Original Code
- ✅ Load cell reading
- ✅ Volume calculation
- ✅ Button control
- ✅ Pump control

### Added Features
- ✅ PC can enable/disable button
- ✅ 7-second timeout after payment
- ✅ Data sent to PC in real-time
- ✅ Status messages to PC
- ✅ Button only works when enabled

## ⚠️ Troubleshooting

### "PermissionError" or "Access denied"
- **Fix**: Close Arduino IDE Serial Monitor

### "HX711 not ready"
- **Fix**: Check load cell wiring and I2C address (0x64)

### No data appearing
- **Fix**: Check Arduino code uploaded correctly
- **Fix**: Check serial connection (run test script)

### Button not working
- **Fix**: Make sure PC sent `ENABLE_TIMED 7` command
- **Fix**: Check button wired to pin 2 and GND

## 📋 Quick Checklist

- [ ] Close Arduino IDE Serial Monitor
- [ ] Upload `arduino/OneShot_With_LoadCell.ino`
- [ ] Test connection: `python test_connection_simple.py COM3`
- [ ] Start server: `start_with_arduino.bat COM3`
- [ ] Complete payment on iPhone
- [ ] Press Arduino button within 7 seconds
- [ ] Verify data appears in server terminal

---

**Ready!** Follow these steps exactly and everything will work! 🚀
