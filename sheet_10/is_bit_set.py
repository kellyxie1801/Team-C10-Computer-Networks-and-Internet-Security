def is_bit_set(i: int, n: int) -> bool:
    return (1 & (i >> n))
