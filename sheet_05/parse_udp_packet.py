from struct import *

def parse_udp_packet(packet: bytes) -> tuple[int, int, int, int, bytes]:

    header = packet[:8]

    source_port, dest_port, length, checksum = unpack("!HHHH", header)

    data = packet[8:]

    return  source_port, dest_port, length, checksum, data
