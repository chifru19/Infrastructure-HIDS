import os
import psutil
import threading
import time
import logging
from scapy.all import sniff, IP, TCP

# --- CONFIGURATION & LOGGING ---
LOG_FILE = os.path.expanduser("~/Desktop/infrastructure_audit.log")
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s | %(message)s'
)

# Global tracker for Port Scan Detection
port_history = {} # Stores {Source_IP: {set_of_ports}}

def monitor_hardware():
    """Thread 1: Monitors CPU and RAM Heartbeat"""
    print(f"📊 Hardware Monitor: Active (Logging to {LOG_FILE})")
    while True:
        try:
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            status = "⚠️ HIGH LOAD" if cpu > 80 else "✅ Normal"
            
            output = f"[SYSTEM] CPU: {cpu}% | RAM: {ram}% | Status: {status}"
            print(f" {output}")
            logging.info(output) # Saves heartbeat to log file
            time.sleep(5)
        except Exception as e:
            logging.error(f"Hardware Monitor Error: {e}")
            break

def packet_callback(packet):
    """Thread 2: Analyzes Network Traffic for Threats"""
    if packet.haslayer(TCP) and packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_port = packet[TCP].dport

        # 1. UNSECURE HTTP DETECTION (Port 80)
        if dst_port == 80 or packet[TCP].sport == 80:
            alert = f"🚨 IDS ALERT: Unsecure HTTP traffic from {src_ip}"
            print(alert)
            logging.warning(alert)

        # 2. PORT SCAN DETECTION (Nmap Behavioral Analysis)
        if src_ip not in port_history:
            port_history[src_ip] = set()
        
        port_history[src_ip].add(dst_port)

        # If one IP hits more than 15 different ports, it's a scan
        if len(port_history[src_ip]) > 15:
            scan_alert = f"⛔ THREAT DETECTED: Port Scan (Nmap-style) from {src_ip}!"
            print(scan_alert)
            logging.critical(scan_alert)
            # Reset counter after alert to avoid spamming
            port_history[src_ip] = set()

def run_full_audit():
    hw_thread = threading.Thread(target=monitor_hardware, daemon=True)
    hw_thread.start()
    print("\n🛡️ IDS Active... Watching for Unsecure Traffic & Port Scans.")
    sniff(prn=packet_callback, store=0)

def main():
    print("="*50)
    print("   FRANK'S INFRASTRUCTURE COMMAND CENTER v4.0")
    print("="*50)
    print("1. Run Network Discovery (ARP)")
    print("2. START FULL FORENSIC AUDIT (HIDS)")
    print("-" * 50)
    
    choice = input("Select an option: ")
    if choice == '1':
        os.system("arp -a")
    elif choice == '2':
        run_full_audit()

if __name__ == "__main__":
    main()