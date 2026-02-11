# Quick Debug: Button Not Working

## 🔍 Check These Things

### 1. Did Arduino Receive the Command?

**Check server terminal** - After payment, you should see:
```
[ARDUINO] Sent: ENABLE_TIMED 7
[ARDUINO MSG] BUTTON_ENABLED_TIMED:7:seconds
```

**If you don't see the second line:**
- Arduino might not be responding
- Check Arduino Serial Monitor (see step 2)

### 2. Open Arduino Serial Monitor

**This will show what Arduino is doing:**

1. **Open Arduino IDE**
2. **Tools → Serial Monitor**
3. **Set baud rate to 9600**
4. **Keep it open** (but server must be closed first!)

**What you should see:**
- When payment completes: `BUTTON_ENABLED_TIMED:7:seconds`
- When you press button: `DISTRIBUTION_START`
- Then: `DATA:VOLUME:X:WEIGHT:Y:STATUS:PUMPING`

### 3. Verify Arduino Code

**Make sure you uploaded:**
- File: `arduino/OneShot_With_LoadCell.ino`
- This has PC control (`buttonEnabled` variable)

**If you're using old code:**
- Upload `arduino/OneShot_With_LoadCell.ino` again
- Close Serial Monitor
- Restart server

### 4. Test Button Enable Manually

**In Arduino Serial Monitor, type:**
```
ENABLE_TIMED 10
```
Press Enter, then press Arduino button immediately.

**Should see:**
- `BUTTON_ENABLED_TIMED:10:seconds`
- Press button → `DISTRIBUTION_START`

### 5. Check Timing

**The button is only enabled for 7 seconds!**
- Complete payment
- **Immediately** press button (within 7 seconds)
- If you wait too long, button disables automatically

## 🎯 Quick Test Steps

1. **Stop server** (Ctrl+C)
2. **Open Arduino Serial Monitor** (9600 baud)
3. **Type**: `ENABLE_TIMED 10`
4. **Press Enter**
5. **Press Arduino button**
6. **Check Serial Monitor** - Should see data

If this works, the issue is timing or the PC command not reaching Arduino.

## ⚠️ Most Likely Issues

1. **Wrong Arduino code** - Upload `OneShot_With_LoadCell.ino`
2. **Timeout expired** - Press button immediately after payment
3. **Arduino not receiving command** - Check Serial Monitor

---

**Open Arduino Serial Monitor and check what Arduino is doing!** 🔍
