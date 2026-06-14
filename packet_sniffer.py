from scapy.all import sniff, IP

def process_packet(packet):
    if packet.haslayer(IP):
        src = packet[IP].src
        dst = packet[IP].dst
        protocol = packet[IP].proto

        print("\n[+] Packet Captured")
        print("Source IP      :", src)
        print("Destination IP :", dst)
        print("Protocol       :", protocol)
        print("Packet Length  :", len(packet))

        with open("logs/packets.txt", "a") as file:
            file.write(
                f"Source: {src} | Destination: {dst} | Protocol: {protocol} | Length: {len(packet)}\n"
            )

def start_sniffer():
    print("[*] Capturing 20 packets...")
    sniff(prn=process_packet, store=False, count=20)
    print("\n[*] Packet capture completed!")