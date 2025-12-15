from inet_checksum import *
from nat_wrapper import _build_random_datagram
from parse_ipv4_datagram import *
from struct import *

def modify_ipv4_datagram(datagram: bytes, new_src_addr: bytes, new_dest_addr: bytes, new_body: bytes) -> bytes:
    array_datagram = bytearray(datagram)
    array_datagram[12:16] = new_src_addr
    array_datagram[16:20] = new_dest_addr
    array_datagram[20:] = new_body
    array_datagram[10:12] = inet_checksum(array_datagram[0:20]).to_bytes(2)
    return bytes(array_datagram)




