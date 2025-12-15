from parse_ipv4_datagram import *
from parse_udp_packet import *

_CN_lan_to_wan = {}
_CN_wan_to_lan = {}
_CN_next_port = 0 


def translate_addresses(datagram: bytes, interface: str, wan_addr: bytes) -> bytes:
    global _CN_next_port

    src_ip, dest_ip, protocol, payload  = parse_ipv4_datagram(datagram)

    src_port, dest_port, length, checksum, data = parse_udp_packet(payload)

    packet = bytearray(datagram)

    if(protocol != 17):
        return datagram 

    if (interface == "lan"):
        key = (src_ip, src_port)

        if key not in _CN_lan_to_wan:
            external_port = _CN_next_port
            _CN_next_port += 1
            _CN_lan_to_wan[key] = external_port
            _CN_wan_to_lan[external_port] = key
        else:
            external_port = _CN_lan_to_wan[key]

        packet[12:16] = wan_addr
        packet[20:22] = external_port.to_bytes(2, 'big')

    elif (interface == "wan"):
        local_ip, local_port = _CN_wan_to_lan[dest_port]

        packet[16:20] = local_ip
        packet[22:24] = local_port.to_bytes(2, 'big')

    packet[26:28] = b'\x00\x00'

    return bytes(packet)
