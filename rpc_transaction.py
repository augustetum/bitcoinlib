# `rpc_transaction.py` example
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

    def getrawtransaction(self, txid):
        return self._call('getrawtransaction', [txid])

    def decoderawtransaction(self, raw_tx):
        return self._call('decoderawtransaction', [raw_tx])

# Create a connection to Bitcoin Core node
p = BitcoinRPC(rpc_url)
# Alice's transaction ID
txid = "0627052b6f28912f2703066a912ea577f2ce4da4caa5a5fbd8a57286c345c2f2"
# First, retrieve the raw transaction in hex
raw_tx = p.getrawtransaction(txid)
# Decode the transaction hex into a JSON object
decoded_tx = p.decoderawtransaction(raw_tx)
# Retrieve each of the outputs from the transaction
for output in decoded_tx['vout']:
    print(output['scriptPubKey']['address'], output['value'])