# These are the probabilities of inverting the message completely or for a specific
# bit to flip. Change these for your testing. Setting both to 0 should create a
# reliable channel.
from queue import SimpleQueue, Empty
from random import Random
from struct import unpack, pack
from threading import Thread
from zlib import crc32


class GradingHelper:
    __inv_prop: float
    __ber: float
    __rng: Random
    __send_queue: SimpleQueue[bytes]
    __recv_queue: SimpleQueue[bytes]

    def __init__(self, inversion_probability, bit_error_rate, random_seed=None):
        self.__inv_prop = inversion_probability
        self.__ber = bit_error_rate
        self.__rng = Random(random_seed)
        self.__send_queue = SimpleQueue()
        self.__recv_queue = SimpleQueue()

    @property
    def inversion_probability(self):
        return self.__inv_prop

    @property
    def bit_error_rate(self):
        return self.__ber

    def random(self) -> float:
        return self.__rng.random()

    def send(self, data: bytes):
        self.__send_queue.put(data)

    def recv(self, timeout=None) -> bytes:
        return self.__recv_queue.get(timeout=timeout)

    def sender_main(self, data: bytes):
        def is_ack(acknowledgement_msg: bytes) -> bool:
            ack_chksum, ack_type = unpack("!I4s", acknowledgement_msg)
            # check if the checksum is correct
            if ack_chksum == crc32(ack_type):
                # then return if this msg is of type ACK
                return ack_type == b"ACK!"
            else:
                # if the message is corrupted, return false
                return False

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
            # and put the message into the receivers recv queue
            self.__recv_queue.put(message)
            # Then: receive the response
            response = self.__send_queue.get()

            if is_ack(response):
                # if we got an ack, advance to the next chunk of data
                seq_no = 0 if seq_no else 1
                data_idx += 16

        # send termination message
        # build the message without the checksum
        message_without_chksum = pack("!I16s", seq_no, b"\0" * 16)
        # then calculate the checksum
        chksum = crc32(message_without_chksum)
        # and build the data message with the checksum
        message = pack("!II16s", chksum, seq_no, data[data_idx : data_idx + 16])

        retransmit_eot = False
        while True:
            # and put the message into the receivers recv queue
            self.__recv_queue.put(message)
            # Then: receive the response
            try:
                response = self.__send_queue.get(timeout=1 if retransmit_eot else None)
            except Empty:
                break

            if is_ack(response):
                # if we got an ack, we are finished
                break
            else:
                retransmit_eot = True


config: GradingHelper | None = None


def set_config(conf: GradingHelper):
    global config
    if config is None:
        config = conf
    else:
        raise RuntimeError("Config is already set. Nice Try!")


def __mangle_data(data: bytes) -> bytes:
    mangled_data = bytearray(data)
    # determine if the message should be inverted
    if config.random() < config.inversion_probability:
        for i in range(len(mangled_data)):
            # invert every byte in the data
            mangled_data[i] = ~mangled_data[i] & 0xFF
    else:
        # handle each bit of the message
        for bit_idx in range(8 * len(mangled_data)):
            if config.random() < config.bit_error_rate:
                # equivalent to byte_idx, bit_in_byte = bit_idx // 8, bit_idx % 8
                byte_idx, bit_in_byte = divmod(bit_idx, 8)
                # flip the respective bit
                mangled_data[byte_idx] ^= 1 << bit_in_byte

    return bytes(mangled_data)


def udt_send(data: bytes):
    if not config:
        raise RuntimeError("No config set")
    # first, mangle the data
    mangled_data = __mangle_data(data)
    # then, put the mangled data into the send queue
    config.send(mangled_data)


def udt_recv() -> bytes:
    if not config:
        raise RuntimeError("No config set")
    # get data from the recv queue,
    data = config.recv()

    # then mangle it,
    mangled_data = __mangle_data(data)

    # and return the mangled data to the client
    return mangled_data


def start_sender(data: bytes): ...


def start_grading_sender(data: bytes):
    if config is None:
        raise RuntimeError("No config set")
    else:
        # start a Thread for the sender. This just allows the sender to run concurrently
        # to your program. You DO NOT need to understand Threads. They are part of the
        # operating systems lecture.
        t = Thread(name="sender", target=config.sender_main, args=(data,))
        t.start()
