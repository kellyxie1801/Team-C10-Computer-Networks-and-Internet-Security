def build_udp_packet(source_port: int, destination_port: int, data: bytes) -> bytes:
    s_port = repr(source_port).encode("utf8")
    d_port = repr(destination_port).encode("utf8")
    length = repr(len(data)).encode("utf8")
    csum = 0
    checksum = repr(csum).encode("utf8")

    return s_port + d_port + length + checksum + data
