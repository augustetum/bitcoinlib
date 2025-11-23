# `rpc_block.py` example
import os
from dotenv import load_dotenv
import requests

load_dotenv()

rpc_url = os.getenv('RPC_URL')

# Helper class to make RPC calls via HTTPS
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

    def getblockhash(self, height):
        return self._call('getblockhash', [height])

    def getblock(self, blockhash):
        return self._call('getblock', [blockhash])

    def getrawtransaction(self, txid):
        return self._call('getrawtransaction', [txid])

    def decoderawtransaction(self, raw_tx):
        return self._call('decoderawtransaction', [raw_tx])

p = BitcoinRPC(rpc_url)
print("Connected successfully!")
# The block height where Alice's transaction was recorded
blockheight = 277316
# Get the block hash of block with height 277316
blockhash = p.getblockhash(blockheight)
# Retrieve the block by its hash
block = p.getblock(blockhash)
# Element tx contains the list of all transaction IDs in the block
transactions = block['tx']
block_value = 0
total_txs = len(transactions)
print(f"Processing {total_txs} transactions...")

# Iterate through each transaction ID in the block
for i, txid in enumerate(transactions, 1):
    if i % 10 == 0:  # Print progress every 10 transactions
        print(f"Progress: {i}/{total_txs} transactions processed...")
    tx_value = 0
    # Retrieve the raw transaction by ID
    raw_tx = p.getrawtransaction(txid)
    # Decode the transaction
    decoded_tx = p.decoderawtransaction(raw_tx)
    # Iterate through each output in the transaction
    for output in decoded_tx['vout']:
        # Add up the value of each output
        tx_value = tx_value + output['value']
    # Add the value of this transaction to the total
    block_value = block_value + tx_value

print(f"\nTotal output value (in BTC) in block #277316: {block_value}")