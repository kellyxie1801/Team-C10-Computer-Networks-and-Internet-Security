from struct import *
from zlib import crc32

def is_corrupt(data_message: bytes) -> bool:
    
    checksum = unpack("!LL", data_message[:8])[0]
    data = data_message[4:]

    crc = crc32(data)

    return checksum != crc