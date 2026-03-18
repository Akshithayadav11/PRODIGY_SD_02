from scapy.all import *

def packet_callback(packet):
    if packet.haslayer(IP):
        ip_layer = packet[IP]

        print("\n--- Packet Captured ---")
        print("Source IP:", ip_layer.src)
        print("Destination IP:", ip_layer.dst)
        print("Protocol:", ip_layer.proto)

        if packet.haslayer(Raw):
            print("Payload:", packet[Raw].load)

# Start sniffing packets
print("Starting Packet Sniffer...")

sniff(prn=packet_callback, count=10)