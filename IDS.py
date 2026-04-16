from scapy.all import sniff, IP, TCP, ICMP
from collections import defaultdict
import time

# 🔢 Track SYN packets (for port scan detection)
syn_count = defaultdict(int)
TIME_WINDOW = 10   # seconds
THRESHOLD = 10     # packets

# ⏱️ Store timestamps
timestamps = defaultdict(list)

def detect_packet(packet):
    if packet.haslayer(IP):
        src = packet[IP].src
        dst = packet[IP].dst

        # 🚨 1. ICMP Detection (Ping)
        if packet.haslayer(ICMP):
            print(f"⚠️ [ICMP ALERT] Ping detected: {src} -> {dst}")

        # 🚨 2. TCP-based Detection
        if packet.haslayer(TCP):
            tcp = packet[TCP]

            # HTTP traffic
            if tcp.dport == 80:
                print(f"⚠️ [HTTP ALERT] {src} accessed web server ({dst})")

            # 🚨 3. SYN Flood / Port Scan Detection
            if tcp.flags == "S":   # SYN packet
                current_time = time.time()
                timestamps[src].append(current_time)

                # Remove old timestamps
                timestamps[src] = [
                    t for t in timestamps[src]
                    if current_time - t <= TIME_WINDOW
                ]

                if len(timestamps[src]) > THRESHOLD:
                    print(f"🚨 [PORT SCAN ALERT] Suspicious activity from {src}")

# 🚀 Start IDS
print("🚀 IDS Running... Press Ctrl+C to stop")

# 👉 IMPORTANT: Change interface if needed (Wi-Fi / Ethernet)
sniff(prn=detect_packet, store=False)

