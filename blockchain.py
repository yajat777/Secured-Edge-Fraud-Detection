import hashlib
import json
import time

blockchain = []

def create_block(data):
    prev_hash = blockchain[-1]["hash"] if blockchain else "0"

    block = {
        "index": len(blockchain),
        "timestamp": time.time(),
        "data": data,
        "prev_hash": prev_hash
    }

    block_string = json.dumps(block, sort_keys=True).encode()
    block["hash"] = hashlib.sha256(block_string).hexdigest()

    blockchain.append(block)

def get_chain():
    return blockchain