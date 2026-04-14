def log_packet(data):
    with open("packets.log", "a") as f:
        f.write(data + "\n")