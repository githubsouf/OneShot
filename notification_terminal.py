"""
OneShot Notification Terminal
Separate terminal window to display payment notifications and events
Run this in a separate terminal window alongside server.py
"""

import requests
import time
import sys
from datetime import datetime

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

API_URL = "http://localhost:5000/api/events"
POLL_INTERVAL = 1.0  # seconds
last_event_count = 0

def print_header():
    """Print notification terminal header"""
    print(f"\n{Colors.HEADER}{Colors.BOLD}")
    print("╔═══════════════════════════════════════════════════════╗")
    print("║        OneShot Notification Terminal                  ║")
    print("║     Payment & Event Monitoring Console                ║")
    print("╚═══════════════════════════════════════════════════════╝")
    print(f"{Colors.ENDC}")
    print(f"{Colors.OKGREEN}✓ Connected to server{Colors.ENDC}")
    print(f"{Colors.OKCYAN}Monitoring events...{Colors.ENDC}\n")

def format_event(event):
    """Format event for display"""
    event_type = event.get('type', 'unknown')
    cream = event.get('cream', 'N/A')
    timestamp = event.get('timestamp', '')
    
    # Parse timestamp
    try:
        dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        time_str = dt.strftime("%H:%M:%S")
    except:
        time_str = timestamp
    
    if event_type == 'payment_initiated':
        return f"""
{Colors.OKCYAN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}
{Colors.OKCYAN}{Colors.BOLD} PAYMENT INITIATED{Colors.ENDC}
{Colors.OKCYAN}Time: {time_str}{Colors.ENDC}
{Colors.OKCYAN}Product: {cream}{Colors.ENDC}
{Colors.OKCYAN}Amount: €10.00{Colors.ENDC}
{Colors.OKCYAN}Status: Waiting for NFC card...{Colors.ENDC}
{Colors.OKCYAN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}
"""
    elif event_type == 'payment_completed':
        return f"""
{Colors.OKGREEN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}
{Colors.OKGREEN}{Colors.BOLD} PAYMENT APPROVED{Colors.ENDC}
{Colors.OKGREEN}Time: {time_str}{Colors.ENDC}
{Colors.OKGREEN}Product: {cream}{Colors.ENDC}
{Colors.OKGREEN}Amount: €10.00{Colors.ENDC}
{Colors.OKGREEN}Status: Payment successful{Colors.ENDC}
{Colors.OKGREEN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}
"""
    elif event_type == 'start_session':
        return f"""
{Colors.OKGREEN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}
{Colors.OKGREEN}{Colors.BOLD} SESSION STARTED{Colors.ENDC}
{Colors.OKGREEN}Time: {time_str}{Colors.ENDC}
{Colors.OKGREEN}Product: {cream}{Colors.ENDC}
{Colors.OKGREEN}Status: Ready to dispense{Colors.ENDC}
{Colors.OKGREEN}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}
"""
    elif event_type == 'done':
        return f"""
{Colors.WARNING}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}
{Colors.WARNING}{Colors.BOLD}🏁 SESSION ENDED{Colors.ENDC}
{Colors.WARNING}Time: {time_str}{Colors.ENDC}
{Colors.WARNING}{Colors.BOLD}════════════════════════════════════════{Colors.ENDC}
"""
    else:
        return f"{Colors.OKBLUE}[EVENT]{Colors.ENDC} {time_str} | {event_type} | {cream}"

def main():
    """Main polling loop"""
    global last_event_count
    
    print_header()
    
    try:
        while True:
            try:
                response = requests.get(API_URL, timeout=2)
                if response.status_code == 200:
                    data = response.json()
                    events = data.get('events', [])
                    current_count = len(events)
                    
                    # Check for new events
                    if current_count > last_event_count:
                        new_events = events[last_event_count:]
                        for event in new_events:
                            print(format_event(event))
                        last_event_count = current_count
                
            except requests.exceptions.ConnectionError:
                print(f"{Colors.FAIL}✗ Cannot connect to server. Make sure server.py is running.{Colors.ENDC}")
                print(f"{Colors.WARNING}Retrying in 3 seconds...{Colors.ENDC}\n")
                time.sleep(3)
            except Exception as e:
                print(f"{Colors.FAIL}Error: {e}{Colors.ENDC}")
                time.sleep(POLL_INTERVAL)
            
            time.sleep(POLL_INTERVAL)
            
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}Notification terminal stopped.{Colors.ENDC}\n")
        sys.exit(0)

if __name__ == '__main__':
    main()
