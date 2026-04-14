def analyze_packet(packet):
    size = len(packet)

    if size > 1000:
        return "Large Packet"   # ❌ removed ⚠

    if packet.haslayer("TCP") and packet["TCP"].dport == 443:
        return "HTTPS Traffic"

    if packet.haslayer("TCP") and packet["TCP"].dport == 80:
        return "HTTP Traffic"

    if packet.haslayer("UDP") and packet["UDP"].dport == 53:
        return "DNS Query"

    return "Normal"