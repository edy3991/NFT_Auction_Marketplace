import time, config, end_auction
import tkinter as tk

def update_timer(label, end_timestamp, tokenId):
    
    now = int(time.time())
    remaining = max(end_timestamp - now, 0)

    days = remaining // 86400
    hours = (remaining % 86400) // 3600
    minutes = (remaining % 3600) // 60
    seconds = remaining % 60

    parts = []
    if days > 0:
        parts.append(f"{days}d")
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if seconds > 0 or not parts:  # mostra sempre i secondi se è l’unica parte
        parts.append(f"{seconds}s")

    label.config(text="Scade in: " + " ".join(parts))

    # richiama se stessa dopo 1 secondo
    if remaining > 0:
        label.after(1000, update_timer, label, end_timestamp, tokenId)
    else:
        label.config(text="Asta terminata")
        check_bids(tokenId, label)


def check_bids(tokenId, label):

    all_addresses = config.auction_manager_contract.functions.getAllAuctions().call()

    for addr in all_addresses:
            # if addr == "0x0000000000000000000000000000000000000000":
            #     continue

            auction_contract = config.w3.eth.contract(address=addr, abi=config.auction_abi)
            details = auction_contract.functions.getAuctionDetails().call()

            # details = (seller, nftContract, tokenId, startingPrice, highestBid, highestBidder, endTime, active)
            # Controlla se l'NFT corrisponde
            if int(details[2]) == int(tokenId):  # tokenId e active
                found = True
                break
    if not found:
        label.config(text="---")
        return

    # qui puoi aggiungere la logica per controllare le offerte
    print("Controllo delle offerte...")
    details = auction_contract.functions.getAuctionDetails().call()
    highest_bidder = details[5]
    highest_bid = details[4]

    if highest_bidder != "0x0000000000000000000000000000000000000000":
        print(f"Asta vinta da {highest_bidder} con {highest_bid} wei")
        end_auction.close_auction(auction_contract, details)
    else:
        print("Nessuna offerta valida. Restituzione NFT al venditore.")
        end_auction.reclaim_auction(auction_contract, details)
