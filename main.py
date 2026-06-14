import threading
from packet_sniffer import start_sniffer
from arp_detector import start_arp_detector

print("====================================")
print(" Advanced Packet Sniffer")
print(" + ARP Spoofing Detector")
print("====================================")

sniffer_thread = threading.Thread(target=start_sniffer)
arp_thread = threading.Thread(target=start_arp_detector)

sniffer_thread.start()
arp_thread.start()

sniffer_thread.join()
arp_thread.join()