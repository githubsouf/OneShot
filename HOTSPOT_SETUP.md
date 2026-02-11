# Hotspot Setup - Quick Reference

## Your New IP Address
**172.20.10.2**

## Access URLs

### From iPhone (on same hotspot):
```
http://172.20.10.2:5000/
```

### PC Dashboard (on PC):
```
http://localhost:5000/dashboard
```

## Testing Steps

1. **Verify server is running** ✅ (Already running)
2. **Add firewall rule** (if not already added)
3. **Test from iPhone Safari**: `http://172.20.10.2:5000/`
4. **Send test event** from iPhone
5. **Check dashboard** on PC: `http://localhost:5000/dashboard`

## Quick Test Commands

```powershell
# Check server status
netstat -an | findstr :5000

# Test API locally
Invoke-WebRequest -Uri http://localhost:5000/api/status -UseBasicParsing

# Check firewall rule
netsh advfirewall firewall show rule name="OneShot Flask Server"
```
