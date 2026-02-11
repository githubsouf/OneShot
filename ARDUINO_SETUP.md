# Arduino Setup Guide

## Hardware Connections

### Pin Configuration
- **Pin 2**: Push button (with pullup resistor, LOW when pressed)
- **Pin 6**: H-bridge control 1
- **Pin 7**: H-bridge control 2
- **GND**: Shared ground with H-bridge and external power supply

### H-Bridge Connection
- Connect motor to H-bridge output
- Connect H-bridge control pins to Arduino pins 6 and 7
- Power H-bridge with external DC supply (12V/24V)
- **Important**: Share ground between Arduino, H-bridge, and power supply

## Software Setup

### 1. Upload Arduino Code

1. Open Arduino IDE
2. Open `arduino/OneShot_Pump_Control.ino`
3. Select your board (Arduino Uno/Nano/etc.)
4. Select the correct COM port
5. Click "Upload"

### 2. Find Arduino COM Port

**Windows:**
- Open Device Manager
- Look under "Ports (COM & LPT)"
- Find "Arduino Uno" or similar
- Note the COM port (e.g., COM3, COM4)

**macOS/Linux:**
- Run: `ls /dev/tty.*` or `ls /dev/ttyUSB*`
- Look for `/dev/tty.usbserial-*` or `/dev/ttyUSB0`

### 3. Configure PC Server

**Windows (PowerShell):**
```powershell
$env:ARDUINO_PORT="COM3"
python server.py
```

**macOS/Linux:**
```bash
export ARDUINO_PORT=/dev/ttyUSB0
python server.py
```

**Or set permanently:**
- Windows: Add to System Environment Variables
- macOS/Linux: Add to `~/.bashrc` or `~/.zshrc`

### 4. Install PySerial

```bash
pip install pyserial
```

Or install all requirements:
```bash
pip install -r requirements.txt
```

## How It Works

### Payment Flow → Arduino Control

1. **User selects cream** → No Arduino action
2. **Payment completed** → PC sends: `ENABLE_TIMED 7`
   - Arduino enables button for **7 seconds**
   - Button becomes active
3. **User presses button** → Pump runs while button held
4. **After 7 seconds** → Button auto-disables
5. **Session done** → PC sends: `ENABLE 0` → Button disabled

### Serial Commands

| Command | Description |
|---------|-------------|
| `ENABLE_TIMED 7` | Enable button for 7 seconds |
| `ENABLE 1` | Enable button indefinitely |
| `ENABLE 0` | Disable button |
| `PUMP_OFF` | Stop pump immediately |
| `STATUS` | Get current status |

### Button Behavior

- **When enabled**: Button press → Pump ON, Release → Pump OFF
- **When disabled**: Button has no effect (pump stays OFF)
- **After payment**: Button enabled for exactly 7 seconds
- **Timeout**: Button auto-disables after 7 seconds

## Testing

### Test 1: Serial Communication

1. Open Arduino Serial Monitor (9600 baud)
2. Send: `ENABLE_TIMED 5`
3. Should see: "Button enabled for 5 seconds"
4. Press button → Pump should run
5. Wait 5 seconds → Button should disable

### Test 2: Full Flow

1. Start server: `python server.py` (with ARDUINO_PORT set)
2. Open mobile UI on iPhone
3. Select cream → Pay → Complete payment
4. **Within 7 seconds**: Press Arduino button
5. Pump should run while button held
6. After 7 seconds: Button disabled (even if still pressed)

### Test 3: Status Check

Send `STATUS` command via Serial Monitor to see:
- Button enabled: YES/NO
- Pump running: YES/NO
- Time remaining: X seconds

## Troubleshooting

### Arduino Not Connecting

1. **Check COM port**: Make sure port is correct
2. **Check cable**: Try different USB cable
3. **Check drivers**: Install Arduino drivers if needed
4. **Close Serial Monitor**: Only one program can use serial port

### Button Not Working

1. **Check wiring**: Button connected to pin 2 and GND
2. **Check pullup**: Code uses INPUT_PULLUP (no external resistor needed)
3. **Test with Serial Monitor**: Send `ENABLE 1` manually
4. **Check button**: Test button continuity with multimeter

### Pump Not Running

1. **Check H-bridge**: Verify connections to pins 6 and 7
2. **Check power**: External supply connected and powered
3. **Check ground**: All grounds must be connected together
4. **Test motor**: Connect motor directly to power supply to verify it works

### Timeout Not Working

1. **Check Serial**: Make sure PC is sending `ENABLE_TIMED 7`
2. **Check Serial Monitor**: Should see "Button enabled for 7 seconds"
3. **Check timing**: Use `STATUS` command to see remaining time

## Safety Notes

- **Ground sharing**: Critical for proper operation
- **Power isolation**: H-bridge power separate from Arduino power
- **Current limits**: Ensure H-bridge can handle motor current
- **Emergency stop**: Unplug power supply to stop pump immediately

## Next Steps

- Add LED indicators for button enabled/disabled status
- Add flow sensor to measure dispensed amount
- Add timeout warning (LED blink when 2 seconds remaining)
- Add multiple cream selection (different pump speeds)
