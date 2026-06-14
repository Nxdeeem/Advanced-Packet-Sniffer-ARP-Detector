# Advanced Packet Sniffer + ARP Spoofing Detector

A Python-based network monitoring and security tool developed for Cybersecurity learning and packet analysis.

## Features

* Capture network packets in real time
* Display source and destination IP addresses
* Identify packet protocols
* Monitor packet lengths
* Log captured packets to a file
* Detect possible ARP spoofing attacks
* Generate security alerts

## Technologies Used

* Python
* Scapy
* Threading

## Project Structure

Advanced_Packet_Sniffer/

├── main.py

├── packet_sniffer.py

├── arp_detector.py

├── requirements.txt

├── logs/

│   └── packets.txt

└── screenshots/

## How It Works

1. Start packet capture.
2. Monitor network traffic in real time.
3. Extract source IP, destination IP, protocol, and packet length.
4. Log packet details to a file.
5. Monitor ARP traffic for MAC address changes.
6. Generate alerts when suspicious ARP activity is detected.

## Screenshots

### Packet Capture Output 1

![Packet Capture 1](screenshots/output1.png)

### Packet Capture Output 2

![Packet Capture 2](screenshots/output2.png)

### Packet Capture Output 3

![Packet Capture 3](screenshots/output3.png)

### Logged Packet Data

![Log File](screenshots/log_file.png)
