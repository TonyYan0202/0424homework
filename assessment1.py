from scapy.all import *

DESTINATION_HOST = "10.0.0.2"
DESTINATION_PORT = 80
SOURCE_HOST = "10.0.0.1"

i = 1
raw = Raw(b"X"*1024)

SOURCE_PORT = #這裡改成100+座號 如10038

ip = IP(src=SOURCE_HOST, dst=DESTINATION_HOST)

SYN = TCP(sport=SOURCE_PORT, dport=DESTINATION_PORT, flags='S', seq=1000)

SYNACK = sr1(ip/SYN/raw)

ACK = TCP(sport=SOURCE_PORT, dport=DESTINATION_PORT, flags='A', seq=SYNACK.ack, ack=SYNACK.seq + 1)

send(ip/ACK/raw)
