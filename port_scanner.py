import socket  # Handles all network connections
import sys  # Used for clean program exit
import time  # Used for delays between scans and timestamps

TIMEOUT = 0.5  # Seconds to wait per port before giving up
DELAY_BETWEEN = 0.05  # Pause between scans (respectful rate limiting)

def scan_port(ip, port):  # Function to test if a single port is open
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Create fresh TCP socket
    sock.settimeout(TIMEOUT)  # Set how long to wait before giving up
    result = sock.connect_ex((ip, port))  # 0 = open, anything else = closed 
    sock.close()  # Always close socket after each attempt
    return result == 0  # Returns true if open, False if closed

def run_scanner(host, start_port, end_port):  # Main scanning function
    print(f"\nScanning {host} from port {start_port} to {end_port}")  # Show scan target
    print(f"Started at: {time.strftime('%Y-%m-%d %H:%M:%S')}")  # Timestamp start
    print("-" * 40)  # Divider line

    open_ports = []  # Empty list to share all open ports found 

    for port in range(start_port,end_port + 1):  # loop through every port in range
        is_open = scan_port(host, port)  # Test each individual port
        if is_open:  # If port is open 
            print(f"Port {port} is OPEN")  # Show result immediately
            open_ports.append(port)  # add to our list
        time.sleep(DELAY_BETWEEN)  # respectful delay between each scan

    print("-" * 40)  # Divider line
    print(f"Scan complete! Open ports: {open_ports}")  # Show all open ports found
    print(f"Finished at {time.strftime('%Y-%m-%d %H:%M:%S')}")  # Timestamp end

def get_user_input():  # Function to get target info from user
    print("=" * 40)  #  Top divider
    print("     Python TCP Port Scanner")  # Title
    print("=" * 40)  # Divider
    print("Authorized targets Only:")  # Security warning
    print("  - localhost / 127.0.0.1")  # Authorized target 1
    print("  - scanme.nmap.org")  # Authorized 2
    print("=" * 40)  # Bottom divider

    host = input("\nEnter target host: ").strip()  # Ask user for target host
    if not host:  # If user hits Enter with nothing typed
        host = "127.0.0.1"  # Default to localhost automatically
    start_port = int(input("Enter start port: "))  # Ask for starting port
    end_port = int(input("Enter end port: "))  # Ask for end port

    run_scanner(host, start_port, end_port)  # Launch scan with user inputs           

if __name__ == "__main__":  # Only runs when file executed directly
    get_user_input()  # Start the program
