# OneShot 🌞

<div align="center">

![OneShot Logo](static/logo.png)

**Professional Sunscreen Dispenser System**

*Mobile-first IoT solution for automated sunscreen dispensing with real-time usage tracking and smart payment integration*

[Features](#-features) • [Quick Start](#-quick-start) • [Architecture](#-architecture) • [Documentation](#-documentation)

</div>

---

## ✨ Features

### 🎯 Core Functionality
- **Mobile-First UI** - Beautiful, professional interface optimized for iPhone
- **Real-Time Usage Tracking** - Live volume and weight monitoring via load cell
- **Smart Payment Flow** - NFC-simulated payment with refund calculation
- **Arduino Integration** - Seamless PC-to-Arduino communication via USB Serial
- **Auto-Limit Protection** - Automatic stop at €10.00 limit (100ml)
- **Cumulative Tracking** - Multiple button presses accumulate correctly
- **Professional Dashboard** - Real-time event monitoring on PC

### 💰 Pricing & Refunds
- **Initial Payment**: €10.00
- **Price per ml**: €0.10
- **Maximum Volume**: 100ml
- **Automatic Refund**: Calculated based on actual usage
- **Visual Progress**: Real-time progress bar with color-coded warnings

### 🎨 Design Highlights
- **OneShot Branding** - Dark teal color scheme matching logo
- **Smooth Animations** - Professional transitions and micro-interactions
- **Responsive Layout** - Optimized for mobile screens
- **Status Indicators** - Clear visual feedback for all states
- **Modern Typography** - Clean, readable system fonts

---

## 🏗️ Architecture

```
┌─────────────┐      HTTP/REST      ┌─────────────┐      Serial/USB      ┌─────────────┐
│   iPhone    │ ◄──────────────────► │  PC Server  │ ◄──────────────────► │  Arduino   │
│   (Safari)  │                      │   (Flask)   │                      │  (Control)  │
└─────────────┘                      └─────────────┘                      └─────────────┘
                                            │                                      │
                                            │                                      │
                                            ▼                                      ▼
                                     ┌─────────────┐                      ┌─────────────┐
                                     │  Dashboard  │                      │ Load Cell + │
                                     │   (PC UI)   │                      │   Pump      │
                                     └─────────────┘                      └─────────────┘
```

### Technology Stack
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Python Flask
- **Hardware**: Arduino Uno/Nano, HX711 Load Cell (I2C), H-Bridge Motor Driver
- **Communication**: USB Serial (PySerial), HTTP REST API
- **Real-Time**: Polling-based updates (500ms interval)

---

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Arduino IDE
- USB cable for Arduino
- iPhone with Safari browser
- Wi-Fi network (or mobile hotspot)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/githubsouf/OneShot.git
   cd OneShot
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Upload Arduino code**
   - Open `arduino/OneShot_With_LoadCell.ino` in Arduino IDE
   - Select your board and COM port
   - Upload the code
   - Close Serial Monitor

4. **Configure Arduino port**
   ```powershell
   # Windows PowerShell
   $env:ARDUINO_PORT="COM3"  # Replace with your COM port
   ```

5. **Start the server**
   ```bash
   python server.py
   ```

6. **Access from iPhone**
   - Find your PC IP: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)
   - Open Safari on iPhone
   - Navigate to: `http://<PC_IP>:5000/`

---

## 📱 User Flow

1. **Select Sunscreen** → Choose SPF30, SPF50, or Kids SPF50
2. **Pay €10.00** → Complete NFC payment simulation
3. **Dispense** → Press Arduino button to dispense (multiple times allowed)
4. **Monitor Usage** → Watch real-time volume and weight updates
5. **End Session** → Click "End Session" or wait for auto-stop at limit
6. **View Summary** → See consumption and refund amount

---

## 🔧 Hardware Setup

### Arduino Connections
- **Pin 2**: Push button (to GND)
- **Pin 6**: H-bridge control 1 (motorA)
- **Pin 7**: H-bridge control 2 (motorB)
- **I2C**: HX711 Load Cell (address 0x64)
- **Power**: External DC supply for pump (12V/24V)

### Wiring Diagram
```
Arduino          H-Bridge          Pump
Pin 6 ──────────► IN1
Pin 7 ──────────► IN2
GND   ──────────► GND ───────────► GND
                    VCC ───────────► 12V Supply
                    OUT ───────────► Motor
```

---

## 📡 API Endpoints

### `POST /api/event`
Send events from mobile UI.

**Request:**
```json
{
  "type": "payment_initiated" | "payment_completed" | "start_session" | "end_session",
  "cream": "SPF30" | "SPF50" | "Kids SPF50"
}
```

### `GET /api/arduino`
Get real-time Arduino data (volume, weight, status).

**Response:**
```json
{
  "status": "success",
  "data": {
    "volume": 15.5,
    "weight": 15.5,
    "status": "pumping",
    "pump_running": true,
    "button_enabled": true,
    "last_update": "2026-02-11T14:30:00"
  }
}
```

### `GET /api/status`
Get current session status.

### `GET /api/events`
Get event history (for dashboard).

---

## 🎛️ Arduino Commands

| Command | Description |
|---------|-------------|
| `ENABLE 1` | Enable button indefinitely |
| `ENABLE 0` | Disable button |
| `PUMP_OFF` | Stop pump immediately |
| `STATUS` | Get current status |

---

## 📊 Features Breakdown

### Real-Time Usage Display
- **Volume**: Cumulative ml dispensed (updates every 500ms)
- **Weight**: Cumulative grams dispensed
- **Progress Bar**: Visual indicator of amount consumed
- **Status**: Ready / Dispensing / Stopped / Limit Reached

### Payment Flow
- **Selection**: Choose sunscreen type
- **Payment**: €10.00 prepayment
- **NFC Simulation**: Mimic credit card behavior
- **Confirmation**: Animated checkmark

### Refund Calculation
- **Formula**: `Refund = €10.00 - (Volume × €0.10)`
- **Display**: Shows consumed amount and refund
- **Auto-End**: Session ends when limit reached

---

## 🛠️ Development

### Project Structure
```
OneShot/
├── server.py                 # Flask server with API endpoints
├── notification_terminal.py  # Separate terminal for notifications
├── arduino/
│   └── OneShot_With_LoadCell.ino  # Arduino control code
├── templates/
│   ├── mobile.html          # Mobile UI
│   └── dashboard.html        # PC dashboard
├── static/
│   ├── logo.png             # OneShot logo
│   ├── style.css            # Styles
│   ├── mobile.js            # Mobile UI logic
│   └── dashboard.js         # Dashboard logic
└── requirements.txt         # Python dependencies
```

### Running Tests
```bash
# Test Arduino connection
python test_connection_simple.py COM3

# Start server
python server.py

# Start notification terminal (separate window)
python notification_terminal.py
```

---

## 🔍 Troubleshooting

### Arduino Not Connecting
- Close Arduino IDE Serial Monitor
- Check COM port: `find_arduino_port.bat`
- Verify USB cable connection
- Check firewall settings

### iPhone Can't Access Server
- Verify both devices on same Wi-Fi/hotspot
- Check PC IP address: `ipconfig`
- Allow Python through Windows Firewall
- Test on PC first: `http://localhost:5000/`

### Button Not Working
- Verify Arduino code uploaded correctly
- Check button wiring (Pin 2 to GND)
- Ensure button enabled: Check Serial Monitor for `BUTTON_ENABLED`
- Test manually: Send `ENABLE 1` via Serial Monitor

---

## 📝 License

This project is for educational and demonstration purposes.

---

## 👥 Contributors

Built for OneShot sunscreen dispenser project.

---

## 🎯 Future Enhancements

- [ ] Real NFC payment integration
- [ ] Multiple cream selection per session
- [ ] Flow sensor integration
- [ ] LED status indicators
- [ ] Mobile app (native iOS)
- [ ] Cloud data logging
- [ ] Multi-language support

---

<div align="center">

**Made with ❤️ for OneShot**

[Report Bug](https://github.com/githubsouf/OneShot/issues) • [Request Feature](https://github.com/githubsouf/OneShot/issues)

</div>
