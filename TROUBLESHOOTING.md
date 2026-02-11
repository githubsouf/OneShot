# Troubleshooting Connection Issues

## DNS_PROBE_POSSIBLE Error

This error means your iPhone cannot reach your PC. Here are solutions:

### 1. Verify Both Devices Are on Same Network

**On iPhone:**
- Settings → Wi-Fi → Check network name
- Should match your PC's Wi-Fi network

**On PC:**
- Check Wi-Fi network name matches iPhone

### 2. Windows Firewall Rule Added

A firewall rule has been added for port 5000. If you still have issues:

**Manual Firewall Fix:**
1. Open Windows Defender Firewall
2. Click "Advanced settings"
3. Click "Inbound Rules" → "New Rule"
4. Select "Port" → Next
5. Select "TCP" and enter port "5000" → Next
6. Select "Allow the connection" → Next
7. Check all (Domain, Private, Public) → Next
8. Name it "OneShot Flask Server" → Finish

### 3. Verify IP Address

Your PC IP should be: **172.18.25.55**

Check if it changed:
```powershell
ipconfig
```
Look for "Wireless LAN adapter Wi-Fi" → IPv4 Address

### 4. Test Connection Steps

**Step 1: Test on PC First**
Open in PC browser:
- http://localhost:5000/
- http://localhost:5000/dashboard

If these work, server is fine.

**Step 2: Test from iPhone**
- Make sure iPhone is on same Wi-Fi
- Open Safari
- Go to: http://172.18.25.55:5000/

**Step 3: If Still Failing**
- Try turning off VPN on both devices
- Try disabling Windows Firewall temporarily (for testing only)
- Check if your network has client isolation enabled (some public Wi-Fi blocks device-to-device communication)

### 5. Alternative: Use PC's Hostname

Sometimes using the PC name works better:
```powershell
hostname
```
Then try: http://<PC_NAME>.local:5000/ (on iPhone)

### 6. Check Server is Running

```powershell
netstat -an | findstr :5000
```
Should show: `TCP    0.0.0.0:5000           0.0.0.0:0              LISTENING`

### 7. Restart Server

If needed, restart the server:
```powershell
python server.py
```

## Common Issues

- **"Connection refused"**: Server not running or firewall blocking
- **"DNS_PROBE_POSSIBLE"**: Network connectivity issue or wrong network
- **"This site can't be reached"**: Firewall or wrong IP address
- **Works on PC but not iPhone**: Firewall or network isolation
