"""
OneShot Sunscreen Dispenser - Flask Server
Serves mobile UI and PC dashboard, handles event API endpoints.
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import threading
import json
import os
import sys
import time

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

app = Flask(__name__)

# In-memory event storage (for demo purposes)
events = []
events_lock = threading.Lock()

# Arduino serial communication
arduino_serial = None
arduino_port = None  # Will be set via environment variable or config

# Arduino data storage (load cell readings)
arduino_data = {
    'volume': 0.0,
    'weight': 0.0,
    'status': 'idle',
    'pump_running': False,
    'button_enabled': False,
    'last_update': None
}
arduino_data_lock = threading.Lock()

def read_arduino_data():
    """Background thread to read Arduino serial data"""
    global arduino_serial, arduino_data
    
    if arduino_serial is None:
        return
    
    while True:
        try:
            if arduino_serial.in_waiting > 0:
                line = arduino_serial.readline().decode('utf-8', errors='ignore').strip()
                if line:
                    # Debug: print all Arduino messages
                    print(f"{Colors.OKBLUE}[ARDUINO MSG] {line}{Colors.ENDC}")
                    parse_arduino_message(line)
            time.sleep(0.1)  # Small delay to prevent CPU spinning
        except Exception as e:
            print(f"{Colors.FAIL}[ARDUINO READ ERROR] {e}{Colors.ENDC}")
            time.sleep(1)

def parse_arduino_message(message):
    """Parse messages from Arduino and update data"""
    global arduino_data
    
    with arduino_data_lock:
        arduino_data['last_update'] = datetime.now().isoformat()
        
        # Parse different message types
        if message.startswith("DATA:VOLUME:"):
            # Format: DATA:VOLUME:12.5:WEIGHT:12.5:STATUS:PUMPING or DATA:VOLUME:12.5:WEIGHT:12.5:STATUS:PUMPING:LIMIT_REACHED
            parts = message.split(":");
            if len(parts) >= 6:
                try:
                    arduino_data['volume'] = float(parts[2])
                    arduino_data['weight'] = float(parts[4])
                    if "LIMIT_REACHED" in message:
                        arduino_data['status'] = 'limit_reached'
                        arduino_data['pump_running'] = False
                        print(f"{Colors.WARNING}[ARDUINO] Volume: {parts[2]} ml | Weight: {parts[4]} g - LIMIT REACHED!{Colors.ENDC}")
                    else:
                        arduino_data['status'] = 'pumping'
                        arduino_data['pump_running'] = True
                        print(f"{Colors.OKCYAN}[ARDUINO] Volume: {parts[2]} ml | Weight: {parts[4]} g{Colors.ENDC}")
                except ValueError:
                    pass
        elif message.startswith("DISTRIBUTION_START"):
            arduino_data['status'] = 'starting'
            arduino_data['volume'] = 0.0
            arduino_data['weight'] = 0.0
            print(f"{Colors.OKGREEN}[ARDUINO] Distribution started{Colors.ENDC}")
        elif message.startswith("DISTRIBUTION_STOP"):
            # Format: DISTRIBUTION_STOP:VOLUME:12.5:WEIGHT:12.5
            parts = message.split(":");
            if len(parts) >= 4:
                try:
                    arduino_data['volume'] = float(parts[2])
                    arduino_data['weight'] = float(parts[4])
                    arduino_data['status'] = 'stopped'
                    arduino_data['pump_running'] = False
                    print(f"{Colors.OKGREEN}[ARDUINO] Distribution stopped - Final: {parts[2]} ml ({parts[4]} g){Colors.ENDC}")
                except ValueError:
                    pass
        elif "LIMIT_REACHED" in message:
            arduino_data['status'] = 'limit_reached'
            arduino_data['pump_running'] = False
            print(f"{Colors.WARNING}[ARDUINO] Limit reached - Pump stopped automatically{Colors.ENDC}")
        elif message.startswith("FINAL_VOLUME"):
            # Format: FINAL_VOLUME:100.0:FINAL_WEIGHT:100.0
            parts = message.split(":");
            if len(parts) >= 4:
                try:
                    arduino_data['volume'] = float(parts[1])
                    arduino_data['weight'] = float(parts[3])
                    print(f"{Colors.WARNING}[ARDUINO] Final: {parts[1]} ml ({parts[3]} g) - Limit reached{Colors.ENDC}")
                except ValueError:
                    pass
        elif "BUTTON_ENABLED" in message:
            arduino_data['button_enabled'] = True
            print(f"{Colors.OKGREEN}[ARDUINO] Button enabled{Colors.ENDC}")
        elif "BUTTON_DISABLED" in message or "BUTTON_TIMEOUT" in message:
            arduino_data['button_enabled'] = False
            arduino_data['pump_running'] = False
            print(f"{Colors.WARNING}[ARDUINO] Button disabled{Colors.ENDC}")

def init_arduino():
    """Initialize Arduino serial connection"""
    global arduino_serial, arduino_port
    
    arduino_port = os.environ.get('ARDUINO_PORT', None)
    if not arduino_port:
        print(f"{Colors.WARNING}⚠ Arduino port not configured. Set ARDUINO_PORT environment variable.{Colors.ENDC}")
        print(f"{Colors.WARNING}   Example: set ARDUINO_PORT=COM3{Colors.ENDC}")
        return False
    
    try:
        import serial
        arduino_serial = serial.Serial(arduino_port, 9600, timeout=1)
        time.sleep(2)  # Wait for Arduino to initialize
        
        # Clear buffers
        arduino_serial.reset_input_buffer()
        arduino_serial.reset_output_buffer()
        
        print(f"{Colors.OKGREEN}✓ Arduino connected on {arduino_port}{Colors.ENDC}")
        
        # Start background thread to read Arduino data
        read_thread = threading.Thread(target=read_arduino_data, daemon=True)
        read_thread.start()
        print(f"{Colors.OKGREEN}✓ Arduino data reader thread started{Colors.ENDC}")
        
        return True
    except ImportError:
        print(f"{Colors.WARNING}⚠ PySerial not installed. Install with: pip install pyserial{Colors.ENDC}")
        return False
    except Exception as e:
        print(f"{Colors.FAIL}✗ Failed to connect to Arduino: {e}{Colors.ENDC}")
        print(f"{Colors.WARNING}   Make sure Arduino is connected and port is correct.{Colors.ENDC}")
        return False

def send_to_arduino(command):
    """
    Send command to Arduino via serial.
    
    Args:
        command (str): Command to send (e.g., "ENABLE_TIMED 7", "ENABLE 0", "PUMP_OFF")
    """
    global arduino_serial
    
    if arduino_serial is None:
        print(f"{Colors.WARNING}[ARDUINO] Not connected - Would send: {command}{Colors.ENDC}")
        return False
    
    try:
        arduino_serial.write(f"{command}\n".encode())
        print(f"{Colors.OKCYAN}[ARDUINO] Sent: {command}{Colors.ENDC}")
        return True
    except Exception as e:
        print(f"{Colors.FAIL}[ARDUINO] Error sending command: {e}{Colors.ENDC}")
        return False


@app.route('/')
def mobile_ui():
    """Serve the mobile-first UI for iPhone."""
    return render_template('mobile.html')


@app.route('/dashboard')
def dashboard():
    """Serve the PC dashboard for monitoring events."""
    return render_template('dashboard.html')


@app.route('/api/event', methods=['POST'])
def receive_event():
    """
    Receive events from mobile UI.
    Expected JSON: {
        "type": "start_session" | "done" | "test_message",
        "cream": "SPF30" | "SPF50" | "Kids SPF50" | null
    }
    """
    try:
        data = request.get_json()
        event_type = data.get('type', 'unknown')
        cream = data.get('cream', None)
        
        # Create event record
        event = {
            'timestamp': datetime.now().isoformat(),
            'type': event_type,
            'cream': cream,
            'source': 'mobile'
        }
        
        # Store event
        with events_lock:
            events.append(event)
            # Keep only last 100 events
            if len(events) > 100:
                events.pop(0)
        
        # Enhanced terminal output with colors
        timestamp_str = datetime.now().strftime("%H:%M:%S")
        
        if event_type == 'payment_initiated':
            print(f"\n{Colors.OKCYAN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}")
            print(f"{Colors.OKCYAN}{Colors.BOLD}💳 PAYMENT INITIATED{Colors.ENDC}")
            print(f"{Colors.OKCYAN}Time: {timestamp_str}{Colors.ENDC}")
            print(f"{Colors.OKCYAN}Product: {cream or 'N/A'}{Colors.ENDC}")
            print(f"{Colors.OKCYAN}Amount: €10.00{Colors.ENDC}")
            print(f"{Colors.OKCYAN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}\n")
        elif event_type == 'payment_completed':
            print(f"\n{Colors.OKGREEN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}")
            print(f"{Colors.OKGREEN}{Colors.BOLD}✅ PAYMENT APPROVED{Colors.ENDC}")
            print(f"{Colors.OKGREEN}Time: {timestamp_str}{Colors.ENDC}")
            print(f"{Colors.OKGREEN}Product: {cream or 'N/A'}{Colors.ENDC}")
            print(f"{Colors.OKGREEN}Amount: €10.00{Colors.ENDC}")
            print(f"{Colors.OKGREEN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}\n")
        elif event_type == 'start_session':
            print(f"\n{Colors.OKGREEN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}")
            print(f"{Colors.OKGREEN}{Colors.BOLD}🚀 SESSION STARTED{Colors.ENDC}")
            print(f"{Colors.OKGREEN}Time: {timestamp_str}{Colors.ENDC}")
            print(f"{Colors.OKGREEN}Product: {cream or 'N/A'}{Colors.ENDC}")
            print(f"{Colors.OKGREEN}Status: Ready to dispense{Colors.ENDC}")
            print(f"{Colors.OKGREEN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}\n")
        elif event_type == 'end_session':
            print(f"\n{Colors.WARNING}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}")
            print(f"{Colors.WARNING}{Colors.BOLD}🏁 SESSION ENDED{Colors.ENDC}")
            print(f"{Colors.WARNING}Time: {timestamp_str}{Colors.ENDC}")
            print(f"{Colors.WARNING}Product: {cream or 'N/A'}{Colors.ENDC}")
            print(f"{Colors.WARNING}Calculating refund...{Colors.ENDC}")
            print(f"{Colors.WARNING}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}\n")
        elif event_type == 'done':
            print(f"\n{Colors.WARNING}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}")
            print(f"{Colors.WARNING}{Colors.BOLD}🏁 SESSION ENDED{Colors.ENDC}")
            print(f"{Colors.WARNING}Time: {timestamp_str}{Colors.ENDC}")
            print(f"{Colors.WARNING}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}\n")
        else:
            print(f"{Colors.OKBLUE}[EVENT]{Colors.ENDC} {timestamp_str} | Type: {event_type} | Cream: {cream or 'N/A'}")
        
        # Handle Arduino commands based on event type
        if event_type == 'payment_completed':
            # Enable button indefinitely after payment (user controls with End button)
            send_to_arduino("ENABLE 1")
        elif event_type == 'start_session':
            # Session started - button already enabled from payment_completed
            pass
        elif event_type == 'end_session':
            # End session - disable button and stop pump
            send_to_arduino("PUMP_OFF")
            send_to_arduino("ENABLE 0")  # Disable button
        elif event_type == 'done':
            send_to_arduino("PUMP_OFF")
            send_to_arduino("ENABLE 0")  # Disable button
        
        return jsonify({'status': 'success', 'event': event}), 200
        
    except Exception as e:
        print(f"[ERROR] Failed to process event: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 400


@app.route('/api/events', methods=['GET'])
def get_events():
    """
    Get latest events for dashboard polling.
    Returns last N events (default: 50).
    """
    try:
        limit = int(request.args.get('limit', 50))
        
        with events_lock:
            recent_events = events[-limit:] if len(events) > limit else events
        
        return jsonify({
            'status': 'success',
            'events': recent_events,
            'count': len(recent_events),
            'total': len(events)
        }), 200
        
    except Exception as e:
        print(f"[ERROR] Failed to get events: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 400


@app.route('/api/status', methods=['GET'])
def get_status():
    """
    Get current session status and Arduino data.
    """
    # Determine current session state from events
    current_session = None
    authorized = False
    
    with events_lock:
        # Check for most recent session start
        for event in reversed(events):
            if event['type'] == 'start_session':
                current_session = event
                break
    
    # Get Arduino data
    with arduino_data_lock:
        arduino_status = arduino_data.copy()
    
    return jsonify({
        'status': 'success',
        'session_active': current_session is not None,
        'authorized': authorized,
        'current_session': current_session,
        'arduino': arduino_status
    }), 200

@app.route('/api/arduino', methods=['GET'])
def get_arduino_data():
    """
    Get Arduino load cell data and status.
    """
    with arduino_data_lock:
        return jsonify({
            'status': 'success',
            'data': arduino_data.copy()
        }), 200


if __name__ == '__main__':
    # Get port from environment or default to 5000
    port = int(os.environ.get('PORT', 5000))
    
    # Initialize Arduino connection
    init_arduino()
    
    print(f"\n{Colors.HEADER}{Colors.BOLD}")
    print("╔═══════════════════════════════════════════════════════╗")
    print("║           OneShot Sunscreen Dispenser                ║")
    print("║              Server Starting...                      ║")
    print("╚═══════════════════════════════════════════════════════╝")
    print(f"{Colors.ENDC}")
    print(f"{Colors.OKGREEN}✓ Server running on http://0.0.0.0:{port}{Colors.ENDC}")
    print(f"{Colors.OKCYAN}→ Mobile UI: http://<PC_IP>:{port}/{Colors.ENDC}")
    print(f"{Colors.OKCYAN}→ PC Dashboard: http://localhost:{port}/dashboard{Colors.ENDC}")
    print(f"{Colors.WARNING}→ Notification Terminal: Run 'python notification_terminal.py'{Colors.ENDC}")
    print(f"\n{Colors.BOLD}Waiting for events from mobile device...{Colors.ENDC}\n")
    
    # Run on all interfaces so phone can access
    # debug=False to prevent auto-restart which disconnects Arduino
    app.run(host='0.0.0.0', port=port, debug=False)
        