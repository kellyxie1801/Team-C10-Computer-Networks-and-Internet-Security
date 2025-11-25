from struct import *

def build_udp_packet(source_port: int, destination_port: int, data: bytes) -> bytes:

    length = len(data) + 8
    csum = 0

    header = pack("!HHHH", source_port, destination_port, length, csum)

    return header + data

