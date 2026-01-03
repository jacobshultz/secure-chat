import json

CFG_FILE_LOC = "..\\files\\config.json"

def cfg_get(key: str):
    """Returns data from config file from the specified key. Returns None if the key doesn't exist"""

    with open(CFG_FILE_LOC) as cfg:
        data = json.load(cfg)

    return data.get(key, None)