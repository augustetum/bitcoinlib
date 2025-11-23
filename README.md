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

`transaction_tax.py` skaičiuoja transakcijos mokestį, iteruojant pro visas įvestis ir sumuojant jas, o po to atemant iš visų įvesčių išvestis. Gaunamas rezultatas:
`````
Transaction Fee: 0.06534852 BTC
`````
Jis sutampa su Blockchain.com nurodytu šios 2019-09-06 transakcijos mokesčiu: Fee 0.06534852 BTC

## bloko hash tikrinimas
`check_block_hash.py` tikrina bloko hash'ą sukurdamas hash'ą tuo pačiu principu, kaip jis kuriamas realioje blokų grandinėje. Testavimui buvo naudojamas blokas, kuriame buvo įžymioji 2019-09-06 transakcija. Matome, jog hash'ai sutampa.

````
Enter block hash: 00000000000000000014fcb29e6e3b0ead3bd2e307d7f619a935f1d5323e9013

================================================================================
Block Header Fields:
================================================================================
Version:        1073733632
Previous Block: 00000000000000000011bd5a659d7eb86644579e3da466812f3d39ce46d62fb5
Merkle Root:    5c42d325609babad08921ce5bffa508a673e34af5c20ef7d552ff4199ace7243
Timestamp:      1567740605
Bits:           0x171a213e
Nonce:          4183169508
================================================================================
Provided hash:   00000000000000000014fcb29e6e3b0ead3bd2e307d7f619a935f1d5323e9013
Calculated hash: 00000000000000000014fcb29e6e3b0ead3bd2e307d7f619a935f1d5323e9013
Match: True
================================================================================
````