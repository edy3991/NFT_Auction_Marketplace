import config

def close_auction(auction_contract, details):
    # details = (seller, nftContract, tokenId, startingPrice, highestBid, highestBidder, endTime, active)
    try:
        deployer = details[0]  # seller
        p_key = config.get_p_key(deployer)
        nonce = config.w3.eth.get_transaction_count(deployer, "pending")

        # preparo la transazione
        tx = auction_contract.functions.closeAuction().build_transaction({
            "from": deployer,
            "nonce": nonce,
            "gas": 200000,
            "gasPrice": config.w3.to_wei("10", "gwei")
        })

        signed_tx = config.w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = config.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = config.w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ Asta chiusa! Tx: {tx_hash.hex()}")

    except Exception as e:
        print(f"❌ Errore durante la chiusura dell’asta: {str(e)}")

def reclaim_auction(auction_contract, details):
    try:
        deployer = details[0]
        p_key = config.get_p_key(deployer)
        nonce = config.w3.eth.get_transaction_count(deployer, "pending")

        # preparo la transazione
        tx = auction_contract.functions.reclaim().build_transaction({
            "from": deployer,
            "nonce": nonce,
            "gas": 200000,
            "gasPrice": config.w3.to_wei("10", "gwei")
        })

        signed_tx = config.w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = config.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = config.w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ NFT reclamato! Tx: {tx_hash.hex()}")

    except Exception as e:
        print(f"❌ Errore durante il recupero dell’NFT: {str(e)}")