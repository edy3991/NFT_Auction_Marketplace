import config


def burn_nft(contract, token_id, block):
    try:
        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(deployer, "pending")

        # preparo la transazione
        tx = contract.functions.burn(token_id).build_transaction({
            "from": deployer,
            "nonce": nonce,
            "gas": 200000,
            "gasPrice": config.w3.to_wei("10", "gwei")
        })

        signed_tx = config.w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = config.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = config.w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ NFT {token_id} bruciato! Tx: {tx_hash.hex()}")

        # rimuovi il blocchetto dalla UI
        block.destroy()

    except Exception as e:
        print(f"❌ Errore durante il burn dell’NFT {token_id}: {str(e)}")