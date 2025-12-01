from struct import *
from zlib import crc32

def is_corrupt(data_message: bytes) -> bool:
    
    checksum = unpack("!L", data_message[:4])
    data = data_message[4:]

    crc = crc32(data)

    return checksum != crc