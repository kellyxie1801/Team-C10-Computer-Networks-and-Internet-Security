from struct import *
from parse_udp_packet import *
import sys

with open(sys.argv[1], mode='rb') as file:
    packet_content = file.read()

source_port, dest_port, length, checksum, data = parse_udp_packet(packet_content)

print("UDP datagram from: ", source_port, "\nto: ", dest_port, "\nlength: ", length, "\nchecksum: ", checksum, "\ndata: ", bytes.hex(data), sep="")
