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
            ack_type = b'ACK!'
            checksum = crc32(ack_type)
            ack = pack('!I4s', checksum, ack_type)
            udt_send(ack)
            break
    
        if(is_corrupt(packet)):
            ack_type = b'NAK!'
            checksum = crc32(ack_type)
            nak = pack('!I4s', checksum, ack_type)
            udt_send(nak)
            continue
        
        if(seq_num == expected_seq):
            ack_type = b'ACK!'
            checksum = crc32(ack_type)
            ack = pack('!I4s', checksum, ack_type)
            udt_send(ack)
            message.extend(data)
            expected_seq = (expected_seq + 1) % 2
        else:
            ack_type = b'ACK!'
            checksum = crc32(ack_type)
            ack = pack('!I4s', checksum, ack_type)
            udt_send(ack)
        
    
    return bytes(message)

start_sender(b"TheFiveBoxingWizardsJumpQuickly")
received_data = rdt_recv()  # <-- this will now start receiving and ACKing packets
print("Received:", received_data)
