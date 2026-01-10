import emoji
from cfg_mgr import cfg_get
import math
import secrets
from sympy import isprime


def encrypt(plaintext: str, key: tuple) -> str:
    plaintext = emoji.demojize(plaintext)   # remove emojis

    (p, N) = key

    # add padding to message to make it fit the block size
    block_size = cfg_get("block_size")
    if len(plaintext) % block_size != 0:
        nulls = '\0' * (block_size - (len(plaintext) % block_size))
        plaintext += nulls

    ciphertext = ""
    for i in range(0, len(plaintext), block_size): # for each block in the text
        # horner's method ex; if block size is 32:
        # b31*x^31 + b30*x^30 + ... + b1*x^1 + b0 = M (message block)
        # where b is the current byte (char) and x is 128
        block = plaintext[i:i+block_size]
        M: int = 0   # current block as a number
        for j, b in enumerate(block): # create block M
            M += ord(b) * (128 ** (block_size - j - 1))

        # convert M to cyphertext C and store the block in the encrypted file
        # C = M^p % N
        C = pow(M, p, N)
        ciphertext += str(C) + "\n"

    return ciphertext


def decrypt(ciphertext: str, key: tuple) -> str:

    (s, N) = key
    
    plaintext = ""
    for C in reversed(ciphertext.splitlines()):
        # convert C back to M using C^s % N
        M = pow(int(C), s, N)

        # reverse horner's method to convert back into text
        for _ in range(cfg_get("block_size")):
            byte = M % 128
            M -= byte
            M //= 128

            plaintext = chr(byte) + plaintext
        
    plaintext = plaintext.rstrip('\0')
    return emoji.emojize(plaintext)

def make_keys() -> tuple:
    # find primes X and Y
    x = _get_prime(2048)
    y = _get_prime(2048)

    # derrive N and PHI
    N = x * y
    x -= 1
    y -= 1
    PHI = x * y

    # find public key, prime p : GCD(PHI, p) = 1
    p = None
    while True:
        p = _get_prime(2048)

        if(math.gcd(PHI, p) == 1):
            break

    # derive private (secret) key s : ps % PHI = 1
    s = pow(p, -1, PHI)

    pub = (p, N)
    priv = (s, N)

    return (priv, pub)    

def _get_prime(bit_length):
    """Generate a probable prime of the given bit length"""
    while True:
        candidate = secrets.randbits(bit_length) | (1 << bit_length - 1) | 1
        if isprime(candidate):
            return candidate