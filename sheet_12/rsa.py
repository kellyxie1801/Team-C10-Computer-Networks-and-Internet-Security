def encrypt(key: tuple[int, int], m: int) -> int:
    n, e = key
    c = pow(m, e, n)
    return c

def decrypt(key: tuple[int, int], c: int) -> int:
    n, d = key
    m = pow(c, d, n)
    return m
