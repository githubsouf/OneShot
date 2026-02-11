# How to Access the Payment Screen

## 📱 Access from iPhone

### Step 1: Find Your PC IP Address

**Run this command on PC:**
```powershell
ipconfig | findstr IPv4
```

Look for your Wi-Fi adapter IP (usually starts with 172.18 or 172.20)

### Step 2: Open on iPhone Safari

1. **Make sure iPhone is on same Wi-Fi/hotspot** as your PC
2. **Open Safari** on iPhone
3. **Type in address bar:**
   ```
   http://172.18.25.55:5000/
   ```
   (Replace with your actual IP if different)

### Step 3: You Should See

- **OneShot logo** at the top
- **Select Sunscreen** section with 3 buttons:
  - SPF 30
  - SPF 50
  - Kids SPF 50
- **Payment section** (appears after selecting cream)
- **Pay €10.00** button

## 🎯 Payment Flow

1. **Tap a cream** (SPF30/SPF50/Kids SPF50)
2. **Payment card appears** showing €10.00
3. **Tap "Pay €10.00"**
4. **NFC modal appears** with animated icon
5. **Tap "Mimic Credit Card Behavior"**
6. **Payment confirmation** with big checkmark ✅
7. **Tap "OK"** → Session starts

## 🔍 Troubleshooting

### "This site can't be reached"
- Check iPhone is on same Wi-Fi/hotspot
- Verify IP address is correct
- Check server is running (should see "Server running" in terminal)

### Page doesn't load
- Try: `http://172.18.25.55:5000/` (your IP from ipconfig)
- Check firewall allows port 5000
- Make sure server shows: "Running on http://0.0.0.0:5000"

### Payment section doesn't appear
- Make sure you selected a cream first
- Check browser console for errors (Safari → Develop → Show Web Inspector)

## 📋 Quick Access

**On iPhone Safari, go to:**
```
http://172.18.25.55:5000/
```

**Or check your actual IP:**
```powershell
ipconfig | findstr IPv4
```

---

**The payment screen is the mobile UI!** Open it on your iPhone Safari. 📱
