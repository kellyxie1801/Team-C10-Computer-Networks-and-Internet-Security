import math

def prefix_matches(prefix: bytes, prefix_length: int, address: bytes) -> bool:
    num = math.ceil(prefix_length / 8)
    shift = prefix_length % 8
    nprefix = prefix[num] << shift
    p_bits = []
    a_bits = []
    for i in range(num):
        for k in range(8):
            if (i==num):
                p_bits.append((nprefix >> k) & 1)
                a_bits.append((address[i] >> k) & 1)
                break
            p_bits.append((prefix[i] >> k) & 1)
            a_bits.append((address[i] >> k) & 1)

    for i in range(prefix_length):
        if(p_bits[i] != a_bits[i]):
            return False
        
    return True

