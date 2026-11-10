import config
from web3 import Web3

def get_all_auctions_details():
    all_addresses = config.auction_manager_contract.functions.getAllAuctions().call()

    # se vuoi resettare le aste (per test)
    # config.auction_manager_contract.functions.clearAuctions().transact({'from': config.wallet})

    print("Indirizzi delle aste trovate:", all_addresses)
    auction_details_list = []

    for addr in all_addresses:
        # creo un oggetto Contract per ogni asta
        auction_contract = config.w3.eth.contract(address=addr, abi=config.auction_abi)

        if addr == "0x0000000000000000000000000000000000000000":
            continue
        
        
        # leggo i dettagli
        details = auction_contract.functions.getAuctionDetails().call()
        # details sarà una tupla: (seller, nftContract, tokenId, startingPrice, highestBid, highestBidder, endTime, active)
        
        auction_details_list.append({
            "seller": details[0],
            "nftContract": details[1],
            "tokenId": details[2],
            "startingPrice": details[3] / 10**18,
            "highestBid": details[4] / 10**18,
            "highestBidder": details[5],
            "endTime": details[6],
            "active": details[7],
            "auctionContract": auction_contract
        })

    return auction_details_list
    # adesso auction_details_list contiene tutte le aste con i metadati
    
    
