import math

def are_relatively_prime(e: int, z: int) -> bool:
    return math.gcd(e, z) == 1
