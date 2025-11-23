import os
from dotenv import load_dotenv
import requests
import hashlib
import struct

load_dotenv()

rpc_url = os.getenv('RPC_URL')

class BitcoinRPC:
    def __init__(self, url):
        self.url = url

    def _call(self, method, params=[]):
        payload = {
            "jsonrpc": "1.0",
            "id": "python",
            "method": method,
            "params": params
        }
        response = requests.post(self.url, json=payload)
        result = response.json()
        if 'error' in result and result['error'] is not None:
            raise Exception(f"RPC Error: {result['error']}")
        return result['result']

    def getblock(self, blockhash, verbosity=2):
        return self._call('getblock', [blockhash, verbosity])


p = BitcoinRPC(rpc_url)

# Block hash to verify
blockhash = input("Enter block hash: ")

block = p.getblock(blockhash, verbosity=2)

version = block['version']
prev_block = block['previousblockhash']
merkle_root = block['merkleroot']
timestamp = block['time']
bits = int(block['bits'], 16)
nonce = block['nonce']

header = b''
header += struct.pack('<I', version)                 
header += bytes.fromhex(prev_block)[::-1]              
header += bytes.fromhex(merkle_root)[::-1]            
header += struct.pack('<I', timestamp)                 
header += struct.pack('<I', bits)                      
header += struct.pack('<I', nonce)                    

hash_result = hashlib.sha256(hashlib.sha256(header).digest()).digest()
calculated_hash = hash_result[::-1].hex()

print(f"\n{'='*80}")
print(f"Block Header Fields:")
print(f"{'='*80}")
print(f"Version:        {version}")
print(f"Previous Block: {prev_block}")
print(f"Merkle Root:    {merkle_root}")
print(f"Timestamp:      {timestamp}")
print(f"Bits:           {hex(bits)}")
print(f"Nonce:          {nonce}")
print(f"{'='*80}")
print(f"Provided hash:   {blockhash}")
print(f"Calculated hash: {calculated_hash}")
print(f"Match: {blockhash == calculated_hash}")
print(f"{'='*80}")
