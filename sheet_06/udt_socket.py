from queue import SimpleQueue, Empty
from random import random, seed
from threading import Thread
from struct import pack, unpack
from zlib import crc32

# These are the probabilities of inverting the message completely or for a
# specific bit to flip. Change these for your testing. Setting both to 0 should
# create a reliable channel.
INVERSION_PROBABILITY = 0.7
BIT_ERROR_RATE = 0.01
# The higher these probabilities, the lower the throughput will be. We
# recommend to test with a maximum Bit Error Rate of 0.02.

# To make this socket to behave deterministically, uncomment the seed() call
# and (optionally) change the seed for the random number generator. The seed
# controls the sequence of random numbers generated.
# seed(b'Correct horse battery staple')

# Create two queues to use for simulating sending/receiving packets. Do not use
# these in your implementation directly. We do not guarantee that these will
# exist during grading.
_send_queue: SimpleQueue[bytes] = SimpleQueue()
_recv_queue: SimpleQueue[bytes] = SimpleQueue()


def _mangle_data(data: bytes) -> bytes:
    mangled_data = bytearray(data)
    # determine if the message should be inverted
    if random() < INVERSION_PROBABILITY:
        for i in range(len(mangled_data)):
            # invert every byte in the data
            mangled_data[i] = ~mangled_data[i] & 0xFF
    else:
        # handle each bit of the message
        for bit_idx in range(8 * len(mangled_data)):
            if random() < BIT_ERROR_RATE:
                # equivalent to byte_idx, bit_in_byte = bit_idx // 8, bit_idx % 8
                byte_idx, bit_in_byte = divmod(bit_idx, 8)
                # flip the respective bit
                mangled_data[byte_idx] ^= 1 << bit_in_byte

    return bytes(mangled_data)


def udt_send(data: bytes):
    # first, mangle the data
    mangled_data = _mangle_data(data)
    # then, put the mangled data into the send queue
    _send_queue.put(mangled_data)


def udt_recv() -> bytes:
    # get data from the recv queue,
    data = _recv_queue.get()

    # then mangle it,
    mangled_data = _mangle_data(data)

    # and return the mangled data to the client
    return mangled_data


def start_sender(data: bytes):
    # start a Thread for the sender. This just allows the sender to run concurrently
    # to your program. You DO NOT need to understand Threads. They are part of the
    # operating systems lecture.
    t = Thread(name="sender", target=_sender_main, args=(data,))
    t.start()


def _sender_main(data: bytes):
    def is_ack(acknowledgement_msg: bytes) -> bool:
        ack_chksum, ack_type = unpack("!I4s", acknowledgement_msg)
        # check if the checksum is correct
        if ack_chksum == crc32(ack_type):
            # then return if this msg is of type ACK
            if ack_type not in (b"ACK!", b"\xbe\xbc\xb4\xde"):
                print("[SENDER]", "[WARN]", "Received non corrupt acknowledgement msg with unexpected type:", type)
            return ack_type == b"ACK!"
        else:
            # if the message is corrupted, return false
            return False

    print("[SENDER]", "Sending data:", data)
    seq_no = 0
    # the index where the currently relevant data starts
    data_idx = 0

    while data_idx < len(data):
        # build the message without the checksum
        message_without_chksum = pack("!I16s", seq_no, data[data_idx : data_idx + 16])
        # then calculate the checksum
        chksum = crc32(message_without_chksum)
        # and build the data message with the checksum
        message = pack("!II16s", chksum, seq_no, data[data_idx : data_idx + 16])
        print("[SENDER]", "sending message:", message.hex(" "))
        # and put the message into the receivers recv queue
        _recv_queue.put(message)
        # Then: receive the response
        response = _send_queue.get()
        print("[SENDER]", "received response:", response.hex(" "))

        if is_ack(response):
            print("[SENDER]", "received ACK")
            # if we got an ack, advance to the next chunk of data
            seq_no = 0 if seq_no else 1
            data_idx += 16
        else:
            print("[SENDER]", "received NAK")

    # send termination message
    # build the message without the checksum
    message_without_chksum = pack("!I16s", seq_no, b"\0" * 16)
    # then calculate the checksum
    chksum = crc32(message_without_chksum)
    # and build the data message with the checksum
    message = pack("!II16s", chksum, seq_no, data[data_idx : data_idx + 16])
    print("[SENDER]", "sending message:", message.hex(" "))

    retransmit_eot = False
    while True:
        # and put the message into the receivers recv queue
        _recv_queue.put(message)
        # Then: receive the response
        try:
            response = _send_queue.get(timeout=1 if retransmit_eot else None)
        except Empty:
            print("[SENDER]", "Retransmitted end of transmission but got no response. Exiting.")
            break
        else:
            print("[SENDER]", "received response:", response.hex(" "))

        if is_ack(response):
            print("[SENDER]", "received ACK. Exiting.")
            # if we got an ack, we are finished
            break
        else:
            print("[SENDER]", "received NAK. Continue signaling EOT.")
            retransmit_eot = True
