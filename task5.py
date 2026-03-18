import socket

# Create raw socket
sniffer = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)

# Get local machine IP
host = socket.gethostbyname(socket.gethostname())

# Bind the socket
sniffer.bind((host, 0))

# Include IP headers
sniffer.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)

# Enable promiscuous mode
sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)

print("Packet Sniffer Started...\n")

try:
    while True:
        raw_data, addr = sniffer.recvfrom(65535)
        print("Source IP:", addr[0])
        print("Packet Data:", raw_data[:20])
        print("-----------------------------")

except KeyboardInterrupt:
    sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_OFF)
    print("\nSniffer stopped.")