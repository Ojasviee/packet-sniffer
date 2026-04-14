# PACKET SNIFFER USING PYTHON

# Introduction

In today’s digital world, a huge amount of data travels across networks every second. Understanding how this data flows is an important part of networking and cybersecurity.

This project is a **Packet Sniffer** developed using Python that captures and analyzes network packets in real time. It helps in observing how devices communicate over a network and provides insights into different types of traffic such as HTTP, HTTPS, and DNS.


# Objective

The main objective of this project is to:

* Understand how network packets are transmitted and received
* Capture live packets from the network
* Analyze basic packet properties like protocol, size, and ports
* Display and store packet information for further use


# Features

This packet sniffer includes the following features:

*  **Real-time Packet Capture**
  Captures packets continuously from the network using Scapy

*  **Protocol Identification**
  Detects whether a packet is TCP, UDP, or ICMP

*  **Detailed Packet Information**
  Displays:

  * Source IP address
  * Destination IP address
  * Port numbers
  * Packet size
  * Timestamp

*  **Basic Packet Analysis**
  Classifies packets into:

  * Large Packet
  * HTTP Traffic
  * HTTPS Traffic
  * DNS Query
  * Normal Traffic

*  **Logging System**
  Saves all captured packets into a log file (`packets.log`)

* ⚡ **Continuous Monitoring**
  Runs in real time to monitor ongoing network activity


##  Technologies Used

* **Python** – Main programming language
* **Scapy** – Used for packet sniffing and network analysis
* **Datetime Module** – For timestamp generation


##  Project Structure

```id="u8hl3f"
Packet Sniffer/
│
├── sniffer.py      # Main script that captures packets
├── analyzer.py     # Contains logic for analyzing packets
├── display.py      # Handles display of packet information
├── mylogger.py     # Saves packet data into a file
├── packets.log     # Log file (created automatically)
```


# How to Run the Project

# Step 1: Install Required Library

```id="dsk5gl"
pip install scapy
```

# Step 2: Run the Program

```id="m0y1rp"
python sniffer.py
```

>  Note: Run the terminal as Administrator to allow packet capturing.

---

# Sample Output

```id="swd9u5"
[13:15:01] 192.168.1.21 -> 20.42.73.30 | TCP 64186->443 | 1304 bytes | Large Packet
[13:15:01] 192.168.1.21 -> 192.168.1.1 | UDP 49807->53  | 92 bytes   | DNS Query
```


# Working Principle

The packet sniffer works in the following steps:

1. **Packet Capture**
   Scapy captures packets directly from the network interface

2. **Packet Processing**
   Each packet is checked to extract:

   * IP addresses
   * Protocol type
   * Port numbers
   * Packet size

3. **Analysis**
   The packet is analyzed to determine its type (e.g., HTTP, DNS, Large Packet)

4. **Display**
   The formatted output is printed on the terminal

5. **Logging**
   The same output is stored in a log file for future reference


# Applications

This project can be useful in:

* Network monitoring
* Debugging connectivity issues
* Learning networking concepts
* Basic cybersecurity analysis
* Understanding real-time data flow


# Limitations

* Requires administrator/root privileges
* Cannot decrypt encrypted HTTPS data
* Limited to basic packet analysis
* Does not provide a graphical interface


# Future Enhancements

The project can be further improved by adding:

* Graphical User Interface (GUI)
* Suspicious traffic detection
* Graphs for traffic analysis
* Advanced filtering (by IP, port, protocol)
* Remote network monitoring


# Conclusion

This project demonstrates how packet sniffing works at a basic level. It provides a clear understanding of network communication and packet structure.

By building this project, we gain practical knowledge of networking concepts and tools used in real-world cybersecurity and network analysis.


# Author
**Ojasvi Bohara**

Computer Science Student | Cybersecurity Enthusiast

GitHub: https://github.com/Ojasviee  
LinkedIn: https://www.linkedin.com/in/ojasvi-bohara-cse076
