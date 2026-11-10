import json
from web3 import Web3
import config


# connessione a Hardhat local node (puoi mettere anche Ganache o testnet)
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))




def create_game_nft(wallet: str, name: str, level: int, rarity: str, emoji: str):
    # in molti ERC721, la funzione mint accetta un tokenURI (es. metadati IPFS)
    try:
        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(wallet, "pending")
        
        # preparo la transazione
        tx = config.games_nft_contract.functions.mintGameNFT(deployer, name, level, rarity, emoji).build_transaction({
            "from": wallet,
            "nonce": nonce,
            "gas": 2000000,
            "gasPrice": w3.to_wei("10", "gwei")
        })

        # firmo e invio
        signed_tx = w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ NFT creato con tokenId {receipt['logs'][0]['data']}")
        nonce += 1

    except Exception as e:
        print("❌ Errore durante la creazione di Games NFT:", str(e))



def create_art_nft(wallet: str, name: str, year: int, artist: str, emoji: str):
    # in molti ERC721, la funzione mint accetta un tokenURI (es. metadati IPFS)
    try:
        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(wallet, "pending")

        # preparo la transazione
        tx = config.art_nft_contract.functions.mintArtNFT(deployer, name, year, artist, emoji).build_transaction({
            "from": wallet,
            "nonce": nonce,
            "gas": 2000000,
            "gasPrice": w3.to_wei("10", "gwei")
        })

        # firmo e invio
        signed_tx = w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ NFT creato con tokenId {receipt['logs'][0]['data']}")
        nonce += 1

    except Exception as e:
        print("❌ Errore durante la creazione di Art NFT:", str(e))



def create_music_nft(wallet: str, name: str, artist: str, duration: int, emoji: str):
    # in molti ERC721, la funzione mint accetta un tokenURI (es. metadati IPFS)
    try:
        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(wallet, "pending")

        # preparo la transazione
        tx = config.music_nft_contract.functions.mintMusicNFT(deployer, name, artist, duration, emoji).build_transaction({
            "from": wallet,
            "nonce": nonce,
            "gas": 2000000,
            "gasPrice": w3.to_wei("10", "gwei")
        })

        # firmo e invio
        signed_tx = w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ NFT creato con tokenId {receipt['logs'][0]['data']}")
        nonce += 1

    except Exception as e:
        print("❌ Errore durante la creazione di Music NFT:", str(e))
