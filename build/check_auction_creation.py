import json, config
from web3 import Web3
from web3.contract import Contract
from web3._utils.events import get_event_data

def address_rescue(receipt: dict) -> str:
    # costruisci il filtro con l'ABI dell'evento
    event_abi = config.auction_manager_contract.events.AuctionCreated().abi
    logs = receipt['logs']

    auction_address = None
    for log in logs:
        try:
            event = get_event_data(config.w3.codec, event_abi, log)
            auction_address = event['args']['auctionAddress']
        except:
            continue

    if auction_address is None:
        raise Exception("Non ho trovato l'indirizzo dell'Auction nel receipt!")

    print(f"🏷️ Indirizzo Auction: {auction_address}")
    return auction_address 

def auction_creation(starting_price: float, duration: int, nft_type: str, nft_id: int):

    try:
        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(deployer, "pending")
        nft_contract_address = (config.GAMESNFT_CONTRACT_ADDRESS if nft_type == "Game" 
        else config.MUSICNFT_CONTRACT_ADDRESS if nft_type == "Music" 
        else config.ARTNFT_CONTRACT_ADDRESS)

        # preparo la transazione
        tx = config.auction_manager_contract.functions.createAuction(
            nft_contract_address,  # indirizzo del contratto NFT
            nft_id,                                 # tokenId dell'NFT da mettere all'asta (deve essere posseduto da chi crea l'asta)
            duration,                               # durata dell'asta in minuti (es. 0.1 = 6 secondi per test)
            Web3.to_wei(starting_price, "ether")         # prezzo di partenza in wei (es. 0.01 ETH)
        ).build_transaction({
            "from": deployer,
            "nonce": nonce,
            "gas": 2000000,
            "gasPrice": config.w3.to_wei("10", "gwei")
        })

        # firmo e invio
        signed_tx = config.w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = config.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = config.w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ Asta inizializzata con successo! Transaction hash: {tx_hash.hex()}")
        nonce += 1
        auction_address = address_rescue(receipt)
        approve_nft(auction_address, nft_contract_address, nft_id)

    except Exception as e:
        print("❌ Errore durante la creazione dell'asta:", str(e))

def approve_nft(auction_address: str, nft_contract_address: str, nft_id: int):
    try:
        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(deployer, "pending")
        nft_contract = (config.games_nft_contract if nft_contract_address == config.GAMESNFT_CONTRACT_ADDRESS
        else config.music_nft_contract if nft_contract_address == config.MUSICNFT_CONTRACT_ADDRESS
        else config.art_nft_contract if nft_contract_address == config.ARTNFT_CONTRACT_ADDRESS
        else None)

        if nft_contract is None:
            raise Exception("Indirizzo contratto NFT non valido")
        
        print(f"Approvo l' NFT ID {nft_id} per l'asta {auction_address}")

        # preparo la transazione
        tx = nft_contract.functions.approve(
            auction_address,  # indirizzo del contratto dell'asta
            nft_id            # tokenId dell'NFT da mettere all'asta (deve essere posseduto da chi crea l'asta)
        ).build_transaction({
            "from": deployer,
            "nonce": nonce,
            "gas": 2000000,
            "gasPrice": config.w3.to_wei("10", "gwei")
        })

        # firmo e invio
        signed_tx = config.w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = config.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = config.w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ NFT ID {nft_id} approvato! Transaction hash: {tx_hash.hex()}")
        nonce += 1
        send_nft_to_auction(auction_address, nft_contract, nft_id)

    except Exception as e:
        print("❌ Errore durante l'approvazione dell'NFT:", str(e))


def send_nft_to_auction(auction_address: str, nft_contract: Contract, nft_id: int):
    try:
        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(deployer, "pending")
        print(f"Invio dell' NFT ID {nft_id} all'asta {auction_address}")

        # preparo la transazione
        tx = nft_contract.functions.transferFrom(
            deployer,        # chi invia l'NFT (deve essere il proprietario)
            auction_address,  # indirizzo del contratto dell'asta
            nft_id            # tokenId dell'NFT da mettere all'asta (deve essere posseduto da chi crea l'asta)
        ).build_transaction({
            "from": deployer,
            "nonce": nonce,
            "gas": 2000000,
            "gasPrice": config.w3.to_wei("10", "gwei")
        })

        # firmo e invio
        signed_tx = config.w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = config.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = config.w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ NFT ID {nft_id} inviato all'asta! Transaction hash: {tx_hash.hex()}")
        nonce += 1
        confirm_deposit(auction_address)

    except Exception as e:
        print("❌ Errore durante l'invio dell'NFT all'asta:", str(e))

        # rimuovi il token dalla lista degli NFT disponibili (solo per lato frontend)


def confirm_deposit(auction_address: str):
    try:
        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(deployer, "pending")

        auction_contract = config.w3.eth.contract(address=auction_address, abi=config.auction_abi)

        # preparo la transazione
        tx = auction_contract.functions.confirmDeposit().build_transaction({
            "from": deployer,
            "nonce": nonce,
            "gas": 2000000,
            "gasPrice": config.w3.to_wei("10", "gwei")
        })

        # firmo e invio
        signed_tx = config.w3.eth.account.sign_transaction(tx, private_key=p_key)
        tx_hash = config.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = config.w3.eth.wait_for_transaction_receipt(tx_hash)

        print(f"✅ Deposito confermato! Transaction hash: {tx_hash.hex()}")
        nonce += 1

    except Exception as e:
        print("❌ Errore durante la conferma del deposito:", str(e))