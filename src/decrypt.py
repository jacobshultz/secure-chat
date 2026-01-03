from cfg_mgr import cfg_get
import os
import json
import emoji
from pathlib import Path

def decrypt_most_recent() -> str:
    # get key
    s = None
    N = None
    file_path = os.path.join(cfg_get("output_dir"), "private_key.json")
    with open(file_path) as f:
        (s, N) = json.load(f)

    
    # grab most recent encryption message
    latest = max(Path(cfg_get("output_dir")).glob("*.txt"), key=lambda p: p.stat().st_mtime)
    with open(latest) as f:
        msg = ""
        for C in reversed(f.readlines()):
            # convert C back to M using C^s % N
            M = pow(int(C), s, N)

            # reverse horner's method to convert back into text
            for _ in range(cfg_get("block_size")):
                byte = M % 128
                M -= byte
                M //= 128

                msg = chr(byte) + msg
        
        msg = msg.rstrip('\0')
        return emoji.emojize(msg)
