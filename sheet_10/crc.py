from convert_and_pad import *
from is_bit_set import *

def crc(data: bytes, generator: int, generator_length: int) -> int:
    D = convert_and_pad(data, generator_length)

    while D.bit_length() >= generator_length + 1:
        top = D.bit_length() - 1
        shift = top - generator_length

        for i in range(generator_length + 1):
            if is_bit_set(generator, generator_length - i):
                D ^= 1 << (shift + generator_length - i)

    return D
