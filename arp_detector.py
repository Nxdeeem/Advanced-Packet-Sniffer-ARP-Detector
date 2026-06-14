from scapy.all import sniff, ARP

arp_table = {}

def detect_arp(packet):
    if packet.haslayer(ARP):

        ip = packet[ARP].psrc
        mac = packet[ARP].hwsrc

        if ip in arp_table:

            if arp_table[ip] != mac:

                print("\n[!!!] POSSIBLE ARP SPOOFING DETECTED")
                print("IP Address :", ip)
                print("Old MAC    :", arp_table[ip])
                print("New MAC    :", mac)

        else:
            arp_table[ip] = mac

def start_arp_detector():
    print("[*] Monitoring ARP Traffic...")
    sniff(filter="arp", prn=detect_arp, store=False, count=20)
    print("\n[*] ARP monitoring completed!")