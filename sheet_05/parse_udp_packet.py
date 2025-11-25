from struct import *

def parse_udp_packet(packet: bytes) -> tuple[int, int, int, int, bytes]:

    with open(packet, mode='rb') as file:
        packet_content = file.read()

    header = packet_content[:8]

    source_port, dest_port, length, checksum = unpack("!HHHH", header)

    data = packet_content[8:]

    return  source_port, dest_port, length, checksum, data

