# python-bitcoinlib testavimas

## testinių failų rezultatai

rpc_block.py rezultatas
`````
Total output value (in BTC) in block #277316: 10322.07722534
`````

rpc_example.py rezultatas
`````
928389
`````

rpc_transaction.py rezultatas
``````
1GdK9UzpHBzqzX2A9JFP3Di4weBwqgmoQA 0.015
1Cdid9KFAaatwczBwBttQcwXYCpvK8h7FK 0.0845
``````

## transakcijos mokesčio skaičiavimas

`transaction_tax.py` skaičiuoja transakcijos mokestį, iteruojant pro visas išvestis ir po to atemant vžiš visų įvesčių išvestis. Gaunamas rezultatas:
`````
Transaction Fee: 0.06534852 BTC
`````
Jis sutampa su Blockchain.com nurodytu šios 2019-09-06 transakcijos mokesčiu: Fee 0.06534852 BTC