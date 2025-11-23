# `rpc_example.py` example
import os
from dotenv import load_dotenv
import requests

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

    def getblockchaininfo(self):
        return self._call('getblockchaininfo')

# Create a connection to Bitcoin Core node
p = BitcoinRPC(rpc_url)
# Run the getblockchaininfo command, store the resulting data in info
info = p.getblockchaininfo()
# Retrieve the 'blocks' element from the info
print(info['blocks'])