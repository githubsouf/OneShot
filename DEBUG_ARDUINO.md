# Debug: Button Not Working

## 🔍 Troubleshooting Steps

### Step 1: Check Arduino Received Command

**Open Arduino Serial Monitor:**
1. Open Arduino IDE
2. Tools → Serial Monitor
3. Set baud rate to 9600
4. You should see messages from Arduino

**What to look for:**
- `BUTTON_ENABLED_TIMED:7:seconds` (when PC sends command)
- `BUTTON_TIMEOUT:DISABLED` (after 7 seconds)

### Step 2: Verify Arduino Code

**Make sure you uploaded the correct code:**
- File: `arduino/OneShot_With_LoadCell.ino`
- This code has PC control enabled

**If you're still using old code:**
- Upload `arduino/OneShot_With_LoadCell.ino` to Arduino
- Close Serial Monitor after upload

### Step 3: Test Button Enable Manually

**Send command via Serial Monitor:**
1. Type in Serial Monitor: `ENABLE_TIMED 10`
2. Press Enter
3. Press Arduino button
4. Should see pump run and data

### Step 4: Check Server Terminal

**When you press button, you should see:**
- `[ARDUINO] Distribution started`
- `[ARDUINO] Volume: X ml | Weight: X g`

**If nothing appears:**
- Arduino might not be sending data
- Check Serial Monitor to see what Arduino is doing

### Step 5: Verify Button Wiring

- Button connected to pin 2
- Other side connected to GND
- Using INPUT_PULLUP (no external resistor needed)

## 🎯 Quick Test

1. **Open Arduino Serial Monitor** (9600 baud)
2. **Complete payment** on iPhone
3. **Watch Serial Monitor** - Should see: `BUTTON_ENABLED_TIMED:7:seconds`
4. **Press Arduino button** within 7 seconds
5. **Watch Serial Monitor** - Should see: `DISTRIBUTION_START` and data

## ⚠️ Common Issues

### Issue 1: Wrong Arduino Code
- **Fix**: Upload `arduino/OneShot_With_LoadCell.ino`

### Issue 2: Timeout Expired
- **Fix**: Complete payment again, press button immediately

### Issue 3: Button Not Enabled
- **Fix**: Check Serial Monitor for `BUTTON_ENABLED` message

### Issue 4: No Data Showing
- **Fix**: Check load cell wiring and I2C connection

---

**Check Arduino Serial Monitor first!** It will show what's happening. 🔍
