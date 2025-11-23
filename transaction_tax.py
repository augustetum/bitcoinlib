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

    def getrawtransaction(self, txid, verbose=True):
        return self._call('getrawtransaction', [txid, verbose])


p = BitcoinRPC(rpc_url)

txid = "4410c8d14ff9f87ceeed1d65cb58e7c7b2422b2d7529afc675208ce2ce09ed7d"

tx = p.getrawtransaction(txid, verbose=True)

total_input = 0
for vin in tx['vin']:
    prev_tx = p.getrawtransaction(vin['txid'], verbose=True)
    total_input += prev_tx['vout'][vin['vout']]['value']

total_output = sum(vout['value'] for vout in tx['vout'])

fee = total_input - total_output

print(f"\nTransaction Fee: {fee:.8f} BTC")
