# Debug: Button Not Starting Pump

## 🔍 What We Know

✅ Arduino receives command: `BUTTON_ENABLED_TIMED:7:seconds`
✅ Button gets enabled: `[ARDUINO] Button enabled`
✅ Timeout works: `BUTTON_TIMEOUT:DISABLED` after 7 seconds
❌ Button press doesn't start pump

## 🎯 Debug Steps

### Step 1: Check Button Wiring

**Verify button is connected correctly:**
- One side → Pin 2
- Other side → GND
- Using INPUT_PULLUP (no external resistor needed)

**Test button:**
- When button NOT pressed: Pin 2 = HIGH (pulled up)
- When button PRESSED: Pin 2 = LOW (connected to GND)

### Step 2: Upload Updated Code

I've added debug output. Upload the updated `arduino/OneShot_With_LoadCell.ino` code.

**What you'll see:**
- `DEBUG:BUTTON_STATE:PRESSED:ENABLED:YES` - Button is working!
- `DEBUG:BUTTON_STATE:RELEASED:ENABLED:YES` - Button not pressed

### Step 3: Test After Upload

1. **Complete payment** on iPhone
2. **Watch server terminal** - Should see: `BUTTON_ENABLED_TIMED:7:seconds`
3. **Press Arduino button** immediately
4. **Check for debug messages:**
   - `DEBUG:BUTTON_STATE:PRESSED:ENABLED:YES` ✅
   - `DISTRIBUTION_START` ✅
   - `PUMP_ON` ✅
   - `DATA:VOLUME:X:WEIGHT:Y:STATUS:PUMPING` ✅

### Step 4: Check Pump Wiring

**If button is detected but pump doesn't run:**
- Pin 6 → H-bridge control 1
- Pin 7 → H-bridge control 2
- Verify H-bridge connections
- Check motor power supply

## 🔧 Common Issues

### Issue 1: Button Not Detected
**Symptoms:** No `DEBUG:BUTTON_STATE:PRESSED` messages
**Fix:** Check button wiring (Pin 2 and GND)

### Issue 2: Button Detected But Pump Doesn't Run
**Symptoms:** See `DEBUG:BUTTON_STATE:PRESSED` but no `PUMP_ON`
**Fix:** Check pump/H-bridge wiring (Pins 6 and 7)

### Issue 3: Timeout Too Fast
**Symptoms:** Button disables before you can press it
**Fix:** Press button immediately after payment (within 7 seconds)

## 📋 Quick Test

1. Upload updated code
2. Complete payment
3. Press button immediately
4. Watch for: `DEBUG:BUTTON_STATE:PRESSED:ENABLED:YES`
5. Should see: `DISTRIBUTION_START` and `PUMP_ON`

---

**Upload the updated code and check the debug messages!** 🔍
