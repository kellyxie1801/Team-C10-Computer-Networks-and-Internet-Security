import secrets
from random import *
from are_relatively_prime import *

def generate_keypair(p: int, q: int) -> tuple[tuple[int, int],tuple[int, int]]:
    n = p*q
    z = (p-1)*(q-1)
    while True:
        e = secrets.randbelow(n)
        if(e > 3 and are_relatively_prime(e,z)):
            break
    k = randint(1,10)
    d = (1/e) % z
    return ((n,e),(n,d))
