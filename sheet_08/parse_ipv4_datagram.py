from struct import *

def parse_ipv4_datagram(datagram: bytes) -> tuple[bytes, bytes, int, bytes]:

    source_address = datagram[12:16]
    destination_address = datagram[16:20]
    b_ver_num = datagram[9:10]
    ver_num = unpack("!B", b_ver_num)[0]
    upper_level_data = datagram[20:]
    return source_address, destination_address, ver_num, upper_level_data