from struct import *

packet = bytes.fromhex("""
1f 90 23 82
0c 01 00 00
48 65 6c 6c
6f 20 77 6f
72 6c 64 21
""")

header = packet[:8]

source_port, dest_port, length, seqnum, version_flags = unpack("!HHBBH", header)

version = (version_flags & 0xF000) >> 12

flags = (version_flags & 0x0FFF)

print("Source Port: ", source_port, "\nDestination Port: ", dest_port, "\nLength: ", length, "\nSequence Number: ", seqnum, "\nVersion: ", version, "\nFlags: ", flags)

data = packet[8:].decode("utf8")
print("Data: ", data)