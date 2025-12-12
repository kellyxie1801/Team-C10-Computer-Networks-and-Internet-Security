from struct import pack


def build_udp_packet(source_port: int, destination_port: int, data: bytes) -> bytes:
    # first we need to determine the length of the resulting datagram
    # we need to take the length of the payload
    # and the length of the header, which is 8 bytes.
    datagram_length = len(data) + 8

    # then construct the header using the struct module
    header = pack("!4H", source_port, destination_port, datagram_length, 0)

    # and add the payload at the end.
    return header + data
