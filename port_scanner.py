import socket
import threading
from datetime import datetime
import sys

# Thread lock to prevent scrambled console output
print_lock = threading.Lock()

def scan_port(target_host, port):
    """Attempts to connect to a specific port on the target host."""
    try:
        # Create a socket object
        # AF_INET specifies IPv4, SOCK_STREAM specifies TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Set a timeout so the scanner doesn't hang indefinitely on closed ports
        s.settimeout(1.0)
        
        # Attempt to connect to the target IP and port
        result = s.connect_ex((target_host, port))
        
        # connect_ex returns 0 if the connection was successful
        if result == 0:
            with print_lock:
                print(f"[+] Port {port:<5} is OPEN")
        
        # Close the socket connection
        s.close()
        
    except socket.error:
        pass  # Ignore socket errors (e.g., host dropped connection)

def main():
    print("=" * 50)
    print("         CODTECH CYBERSECURITY PORT SCANNER         ")
    print("=" * 50)
    
    # Get user input for target
    target = input("Enter target IP address or Domain (e.g., 8.8.8.8): ").strip()
    
    if not target:
        print("[-] Target cannot be empty. Exiting.")
        sys.exit()

    # Resolve target domain to IP address
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("\n[-] Hostname could not be resolved. Exiting.")
        sys.exit()

    # Define port range (Common ports range from 1 to 1024)
    print(f"\n[*] Scanning Target: {target_ip}")
    print(f"[*] Time Started: {str(datetime.now())}")
    print("-" * 50)

    threads = []
    
    # Scan standard administrative/service ports (1 to 1024)
    for port in range(1, 1025):
        # Create a thread for each port scan to make it incredibly fast
        t = threading.Thread(target=scan_port, args=(target_ip, port))
        threads.append(t)
        t.start()

    # Wait for all threads to complete before ending the program
    for t in threads:
        t.join()

    print("-" * 50)
    print("[*] Scan complete.")
    print("=" * 50)

if __name__ == "__main__":
    # Handle clean exit on Ctrl+C
    try:
        main()
    except KeyboardInterrupt:
        print("\n[-] Scan stopped by user. Exiting.")
        sys.exit()