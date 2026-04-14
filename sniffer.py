from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime
from mylogger import log_packet
from display import display_packet
from analyzer import analyze_packet

# ✅ Packet counter
count = 0
MAX_PACKETS = 50


def get_protocol(packet):
    if TCP in packet:
        return f"TCP {packet[TCP].sport}->{packet[TCP].dport}"
    elif UDP in packet:
        return f"UDP {packet[UDP].sport}->{packet[UDP].dport}"
    elif ICMP in packet:
        return f"ICMP type:{packet[ICMP].type}"
    return "OTHER"


def packet_callback(packet):
    global count
    count += 1

    # ✅ Stop after limit
    if count > MAX_PACKETS:
        print("\nStopping sniffer... (limit reached)")
        exit()

    if IP in packet:
        timestamp = datetime.now().strftime("%H:%M:%S")
        src = packet[IP].src
        dst = packet[IP].dst
        proto = get_protocol(packet)
        size = len(packet)

        # ✅ Analysis
        analysis = analyze_packet(packet)

        # ✅ Output
        output = f"[{timestamp}] {src:16} -> {dst:16} | {proto:30} | {size} bytes | {analysis}"

        display_packet(output)
        log_packet(output)


print("Starting Packet Sniffer...")

# ✅ Filter + controlled sniffing
sniff(prn=packet_callback, store=False, filter="ip")