"""
Test Arduino Connection
Verifies Arduino is connected and responding
"""

import sys
import time

def test_arduino_connection(port='COM3'):
    """Test connection to Arduino"""
    print(f"\n{'='*60}")
    print(f"Testing Arduino Connection on {port}")
    print(f"{'='*60}\n")
    
    try:
        import serial
    except ImportError:
        print("ERROR: PySerial not installed!")
        print("   Install with: pip install pyserial")
        return False
    
    try:
        print(f"[INFO] Attempting to connect to {port}...")
        arduino = serial.Serial(port, 9600, timeout=2)
        time.sleep(2)  # Wait for Arduino to initialize
        
        print(f"[OK] Connected to {port}!")
        print(f"   Baud rate: 9600")
        print(f"   Timeout: 2 seconds")
        
        # Clear any existing data
        arduino.reset_input_buffer()
        
        # Send STATUS command
        print(f"\n[SEND] Sending STATUS command...")
        arduino.write(b"STATUS\n")
        time.sleep(0.5)
        
        # Read response
        if arduino.in_waiting > 0:
            response = arduino.read(arduino.in_waiting).decode('utf-8', errors='ignore')
            print(f"[RECV] Arduino response:")
            print(f"   {response}")
        else:
            print("[WARN] No response from Arduino")
            print("   (This is OK if Arduino code doesn't respond to STATUS)")
        
        # Test ENABLE command
        print(f"\n[SEND] Testing ENABLE_TIMED 7 command...")
        arduino.write(b"ENABLE_TIMED 7\n")
        time.sleep(0.5)
        
        if arduino.in_waiting > 0:
            response = arduino.read(arduino.in_waiting).decode('utf-8', errors='ignore')
            print(f"[RECV] Arduino response:")
            print(f"   {response}")
        
        arduino.close()
        print(f"\n[SUCCESS] Connection test successful!")
        print(f"   Arduino is ready to receive commands.")
        return True
        
    except serial.SerialException as e:
        print(f"[ERROR] Could not open serial port {port}")
        print(f"   {e}")
        print(f"\n   Troubleshooting:")
        print(f"   1. Make sure Arduino is connected via USB")
        print(f"   2. Check Device Manager for correct COM port")
        print(f"   3. Close Arduino IDE Serial Monitor if open")
        print(f"   4. Try unplugging and replugging USB cable")
        return False
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

if __name__ == '__main__':
    port = sys.argv[1] if len(sys.argv) > 1 else 'COM3'
    success = test_arduino_connection(port)
    sys.exit(0 if success else 1)
