# OneShot - Quick Start Guide

## 🚀 Quick Start (2 Terminal Windows)

### Terminal 1: Main Server
```bash
python server.py
```
You'll see:
```
╔═══════════════════════════════════════════════════════╗
║           OneShot Sunscreen Dispenser                ║
║              Server Starting...                      ║
╚═══════════════════════════════════════════════════════╝
```

### Terminal 2: Notification Terminal (Recommended)
Open a **NEW terminal window** and run:
```bash
python notification_terminal.py
```

This shows payment notifications with colored output:
- 💳 Payment initiated
- ✅ Payment approved  
- 🚀 Session started
- 🏁 Session ended

## 📱 Access from iPhone

1. Make sure iPhone is on same Wi-Fi/hotspot as PC
2. Open Safari
3. Go to: `http://172.20.10.2:5000/` (or your PC's IP)

## 🎯 User Flow

1. **Select Cream** → SPF30, SPF50, or Kids SPF50
2. **Pay €10.00** → Tap payment button
3. **NFC Modal** → Tap "Mimic Credit Card Behavior"
4. **Payment Confirmed** → Big animated checkmark ✅
5. **OK** → Session starts, ready to dispense
6. **Done** → End session

## 🖥️ PC Dashboard

Open in browser: `http://localhost:5000/dashboard`

Shows all events in real-time.

## ✨ New Features

- ✅ OneShot logo at top of mobile UI
- ✅ Professional payment flow (€10.00)
- ✅ NFC payment modal with animation
- ✅ Payment confirmation with big OK checkmark
- ✅ Separate notification terminal
- ✅ Enhanced design with smooth animations
- ✅ Colored terminal output

## 📋 Requirements

```bash
pip install -r requirements.txt
```

## 🔧 Troubleshooting

- **Can't connect from phone?** Check firewall rules
- **Notification terminal not working?** Make sure server.py is running first
- **Logo not showing?** Check that `static/logo.png` exists

---

**Ready to test!** Start both terminals and open the mobile UI on your iPhone! 🎉
