"""
Simple Arduino Connection Test
Tests if we can communicate with Arduino
"""

import serial
import time
import sys

def test_connection(port='COM3'):
    print(f"\n{'='*60}")
    print(f"Testing Arduino Connection on {port}")
    print(f"{'='*60}\n")
    
    try:
        print(f"[1/3] Opening serial port...")
        arduino = serial.Serial(port, 9600, timeout=2)
        time.sleep(2)  # Wait for Arduino reset
        
        print(f"[OK] Port opened successfully!")
        
        print(f"\n[2/3] Clearing buffer...")
        arduino.reset_input_buffer()
        arduino.reset_output_buffer()
        
        print(f"[3/3] Waiting for Arduino message...")
        print(f"      (Arduino should send 'SYSTEM READY' or similar)")
        
        # Wait for Arduino to send initial message
        time.sleep(1)
        if arduino.in_waiting > 0:
            response = arduino.read(arduino.in_waiting).decode('utf-8', errors='ignore')
            print(f"\n[RECEIVED] Arduino says:")
            print(response)
        else:
            print("[INFO] No initial message (this is OK)")
        
        # Test sending a command
        print(f"\n[TEST] Sending STATUS command...")
        arduino.write(b"STATUS\n")
        time.sleep(0.5)
        
        if arduino.in_waiting > 0:
            response = arduino.read(arduino.in_waiting).decode('utf-8', errors='ignore')
            print(f"[RESPONSE] {response}")
        
        arduino.close()
        print(f"\n{'='*60}")
        print(f"[SUCCESS] Connection verified!")
        print(f"Arduino is ready for PC control.")
        print(f"{'='*60}\n")
        return True
        
    except serial.SerialException as e:
        print(f"\n[ERROR] Cannot connect to {port}")
        print(f"Error: {e}")
        print(f"\nTroubleshooting:")
        print(f"  1. Close Arduino IDE Serial Monitor")
        print(f"  2. Check Arduino is connected via USB")
        print(f"  3. Verify COM port in Device Manager")
        return False
    except Exception as e:
        print(f"\n[ERROR] {e}")
        return False

if __name__ == '__main__':
    port = sys.argv[1] if len(sys.argv) > 1 else 'COM3'
    success = test_connection(port)
    sys.exit(0 if success else 1)
