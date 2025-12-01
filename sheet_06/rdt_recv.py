from udt_socket import *
from is_corrupt import *
from extract_data import *
from zlib import *
from struct import *

def rdt_recv() -> bytes:
    
    expected_seq = 0
    message = bytearray()

    while True:
        packet = udt_recv()
        seq_num, data = extract_data(packet)

        if(data == b'\x00' * 16):
            break

        if(is_corrupt(packet) or seq_num != expected_seq):
            ack_type = b'\xbe\xbc\xb4\xde'
            checksum = crc32(ack_type)
            nak = pack('!I4s', checksum, ack_type)
            udt_send(nak)
        else:
            ack_type = b'ACK!'
            checksum = crc32(ack_type)
            ack = pack('!I4s', checksum, ack_type)
            udt_send(ack)
            message.extend(data)
            expected_seq = (expected_seq + 1) % 2 
        
    
    return bytes(message)
