def prefix_matches(prefix: bytes, prefix_length: int, address: bytes) -> bool:
    num = int((prefix_length + 7)/ 8)
    p_bits = []
    a_bits = []
    for i in range(num):

        for k in range(8):

            if len(p_bits) == prefix_length:
                break
            
            bit_index = 7 - k

            p_bits.append((prefix[i] >> bit_index) & 1)
            a_bits.append((address[i] >> bit_index) & 1)

    for i in range(prefix_length):
        if(p_bits[i] != a_bits[i]):
            return False
        
    return True
