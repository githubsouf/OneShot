# Quick Start Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Start the Server

```bash
python server.py
```

You should see:
```
[INFO] Starting OneShot server on http://0.0.0.0:5000
[INFO] Mobile UI: http://<PC_IP>:5000/
[INFO] PC Dashboard: http://localhost:5000/dashboard
```

## Step 3: Find Your PC IP Address

**Windows (PowerShell or CMD):**
```bash
ipconfig
```

Look for your Wi-Fi adapter's IPv4 address (e.g., `192.168.1.100`)

## Step 4: Access from iPhone

1. Make sure iPhone is on the **same Wi-Fi network** as your PC
2. Open Safari on iPhone
3. Go to: `http://<YOUR_PC_IP>:5000/`
   - Example: `http://192.168.1.100:5000/`

## Step 5: Open Dashboard on PC

Open in your PC browser:
```
http://localhost:5000/dashboard
```

## Testing

1. **On iPhone**: Select a cream (SPF30/SPF50/Kids SPF50)
2. **On iPhone**: Tap "Test Message" or "Start Session"
3. **On PC Dashboard**: You should see the event appear immediately with timestamp
4. **On PC Terminal**: You should also see the event printed in the console

## Troubleshooting

- **Can't connect from phone?** Check Windows Firewall - allow Python when prompted
- **Port 5000 busy?** Set `set PORT=8080` then use port 8080 in URLs
- **Events not showing?** Check browser console (F12) for JavaScript errors
