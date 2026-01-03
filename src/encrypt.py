import json
import os
import emoji
from datetime import datetime
from cfg_mgr import cfg_get


def encrypt(msg: str):
    msg = emoji.demojize(msg)   # remove emojis

    # need pub key
    p = None
    N = None
    file_path = os.path.join(cfg_get("output_dir"), "public_key.json")
    with open(file_path) as f:
        (p, N) = json.load(f)

    # add padding to message to make it fit the block size
    block_size = cfg_get("block_size")
    if len(msg) % block_size != 0:
        nulls = '\0' * (block_size - (len(msg) % block_size))
        msg += nulls

    file_name = datetime.now().strftime("%Y%m%d%H%M%S")
    file_path = os.path.join(cfg_get("output_dir"), f"{file_name}.txt")
    with open(file_path, "w") as f:
        for i in range(0, len(msg), block_size): # for each block in the text
            # horner's method ex; if block size is 32:
            # b31*x^31 + b30*x^30 + ... + b1*x^1 + b0 = M (message block)
            # where b is the current byte (char) and x is 128
            block = msg[i:i+block_size]
            M: int = 0   # current block as a number
            for j, b in enumerate(block): # create block M
                M += ord(b) * (128 ** (block_size - j - 1))

            # convert M to cyphertext C and store the block in the encrypted file
            # C = M^p % N
            C = pow(M, p, N)
            f.write(str(C) + "\n")