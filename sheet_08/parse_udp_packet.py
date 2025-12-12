from struct import unpack


def parse_udp_packet(packet: bytes) -> tuple[int, int, int, int, bytes]:
    # for the header we only need to call `unpack` with the right struct format.
    header_data = unpack(
        "!"  # we are dealing with network ordered data
        "4H",  # the header consists of 4 unsigned 2 byte integer (i.e., short)
        packet[:8],
    )
    assert len(packet) == header_data[2]
    # the body is the rest of the packet, i.e., everything from the eight byte on
    body = packet[8:]
    # append the tuple containing only `body` to the results from the header
    # to get the tuple we want to return.
    return header_data + (body,)
