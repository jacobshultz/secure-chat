import math
import json
import os
import secrets
from sympy import isprime
from cfg_mgr import cfg_get

def make_keys():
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

    # store keys to files
    _save_json("public_key", p, N)
    _save_json("private_key", s, N)

def _save_json(f_name, key, num):
    """Saves the int to the file specified in filename within hardcoded dir"""
    file_path = os.path.join(cfg_get("output_dir"), f"{f_name}.json")
    with open(file_path, "w") as f:
        json.dump([key, num], f)

def _get_prime(bit_length):
    """Generate a probable prime of the given bit length"""
    while True:
        candidate = secrets.randbits(bit_length) | (1 << bit_length - 1) | 1
        if isprime(candidate):
            return candidate