from zlib import crc32

def is_corrupt(data_message: bytes) -> bool:
    
    checksum, seq_num  = unpack("!LL", data_message)
    data = data_message[8:]

    crc = zlib.crc32(data)

    return checksum != crc