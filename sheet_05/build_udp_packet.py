from struct import *

def build_udp_packet(source_port: int, destination_port: int, data: bytes) -> bytes:

    csum = 0

    header = pack("!HHHH", source_port, destination_port, len(data), csum)

    return header + data

