from time import sleep
from struct import pack, unpack
from typing import Sequence
from random import randrange, randbytes, choice
from socket import inet_ntoa, inet_aton
from pprint import pprint
from argparse import ArgumentParser

from parse_udp_packet import parse_udp_packet
from build_udp_packet import build_udp_packet
from inet_checksum import inet_checksum

from translate_addresses import translate_addresses


# the local addresses used, currently from the network 10.67.78.0/24
_local_ips: Sequence[bytes] = b"\nCN\x01", b"\nCN\x0f", b"\nCN\x42", b"\nCN+", b"\nCN\x7f", b"\nCN\xf0"
_local_subnet_len = 24
# the ports used by the simulated clients
_local_ports: Sequence[int] = 42, 1234, 1337, 2048, 10000, 65500


def _build_ip_packet(src_addr: bytes, dst_addr: bytes, proto: int, data: bytes, *, dont_fragment=False, evil=False) -> bytes:
    # total length is data length + 8 bytes for UDP header
    ver_ihl = (4 << 4) | 5
    length = len(data) + 5 * 4
    flags = 0 | (evil << 15) | (dont_fragment << 14)
    rand = randbytes(2)
    header = pack("!2BH2sH2BH4s4s", ver_ihl, 0, length, rand, flags, 25, proto, 0, src_addr, dst_addr)
    chksum = inet_checksum(header)
    header = pack("!2BH2sH2BH4s4s", ver_ihl, 0, length, rand, flags, 25, proto, chksum, src_addr, dst_addr)
    packet = header + data

    # pprint(locals())
    return packet


def _build_random_datagram() -> bytes:
    host_addr = choice(_local_ips)
    host_port = choice(_local_ports)

    dest_addr = randbytes(4)
    dest_port = randrange(1000, 64000)

    data = randbytes(64)

    udp_pkt = build_udp_packet(host_port, dest_port, data)

    return _build_ip_packet(host_addr, dest_addr, 17, udp_pkt, evil=randrange(42) == 0)


def _is_addr_in_subnet(addr: bytes, subnet_ip: bytes, subnet_len: int) -> bool:
    (prefix_as_int,) = unpack("!I", subnet_ip)
    (address_as_int,) = unpack("!I", addr)

    # we build the bit-mask for the corresponding prefix_length
    # using bit shifting magic
    prefix_mask = -1 << (32 - subnet_len)

    return (prefix_as_int & prefix_mask) == (address_as_int & prefix_mask)


def _log_dgram_info(datagram: bytes, pretext) -> None:
    src_addr = inet_ntoa(datagram[12:16])
    dst_addr = inet_ntoa(datagram[16:20])

    user_data = datagram[(datagram[0] & 15) << 2 :]

    src_port, dest_port, *_ = parse_udp_packet(user_data)

    print(pretext, f"{src_addr:>15}:{str(src_port):<5} -> {dst_addr}:{dest_port}")


def _respond(datagram: bytes) -> bytes:
    mod_datagram = bytearray(datagram)
    # swap ip addresses
    mod_datagram[12:16] = datagram[16:20]
    mod_datagram[16:20] = datagram[12:16]

    offset = (datagram[0] & 0xF) * 4

    # swap udp_ports
    mod_datagram[offset : offset + 2] = datagram[offset + 2 : offset + 4]
    mod_datagram[offset + 2 : offset + 4] = datagram[offset : offset + 2]

    # the checksum remains valid

    return bytes(mod_datagram)


def main():
    # parse command line arguments using the argparse module
    parser = ArgumentParser()
    parser.add_argument("-v", "--verbose", action="store_true")
    parser.add_argument("-w", "--wan-addr", default="42.42.42.42", type=inet_aton)

    args = parser.parse_args()
    print(args)
    quiet = not args.verbose
    wan_addr = args.wan_addr
    print("Started simulation")
    while True:
        # generate a random packet from the local network
        rand_data = _build_random_datagram()
        _log_dgram_info(rand_data, "sent from local network:        ")

        if not quiet:
            hexdump = "\n".join(rand_data[i : i + 4].hex(" ") for i in range(0, len(rand_data), 4))
            print("datagram content:", hexdump, sep="\n")

        data = translate_addresses(rand_data, "lan", wan_addr)
        _log_dgram_info(data, "received from NAT-function:     ")
        if not quiet:
            hexdump = "\n".join(data[i : i + 4].hex(" ") for i in range(0, len(data), 4))
            print("datagram content:", hexdump, sep="\n")
        response = _respond(data)
        _log_dgram_info(response, "sent from remote network:       ")
        if not quiet:
            hexdump = "\n".join(response[i : i + 4].hex(" ") for i in range(0, len(response), 4))
            print("datagram content:", hexdump, sep="\n")

        data = translate_addresses(response, "wan", wan_addr)
        _log_dgram_info(data, "received from NAT-function:     ")
        if not quiet:
            hexdump = "\n".join(data[i : i + 4].hex(" ") for i in range(0, len(data), 4))
            print("datagram content:", hexdump, sep="\n")
        sleep(1)


if __name__ == "__main__":
    main()
