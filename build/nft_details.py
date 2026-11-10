import config
from web3 import Web3
import requests

def get_nft_details(auctions_details):
    nfts_to_show = []

    for auction in auctions_details:
        try:
            token_id = auction['tokenId']
            nft_contract_address = auction['nftContract']

            # Determina il contratto NFT e la categoria
            if nft_contract_address == config.GAMESNFT_CONTRACT_ADDRESS:
                nft_contract = config.games_nft_contract
                category = "Videogiochi"

                nfts_to_show.append({
                "tokenId": token_id,
                "category": category,
                "name": nft_contract.functions.names(token_id).call(),
                "level": nft_contract.functions.levels(token_id).call(),
                "rarity": nft_contract.functions.rarities(token_id).call(),
                "emoji": nft_contract.functions.emojis(token_id).call(),
                "seller": auction['seller'],
                "highestBidder": auction['highestBidder'],
                "startingPrice": auction['startingPrice'],
                "highestBid": auction['highestBid'],
                "endTime": auction['endTime'],
                "active": auction['active']
                })

            elif nft_contract_address == config.MUSICNFT_CONTRACT_ADDRESS:
                nft_contract = config.music_nft_contract
                category = "Musica"

                nfts_to_show.append({
                "tokenId": token_id,
                "category": category,
                "name": nft_contract.functions.names(token_id).call(),
                "artist": nft_contract.functions.artists(token_id).call(),
                "duration": nft_contract.functions.durations(token_id).call(),
                "emoji": nft_contract.functions.emojis(token_id).call(),
                "seller": auction['seller'],
                "highestBidder": auction['highestBidder'],
                "startingPrice": auction['startingPrice'],
                "highestBid": auction['highestBid'],
                "endTime": auction['endTime'],
                "active": auction['active']
                })

            elif nft_contract_address == config.ARTNFT_CONTRACT_ADDRESS:
                nft_contract = config.art_nft_contract
                category = "Arte"

                nfts_to_show.append({
                "tokenId": token_id,
                "category": category,
                "name": nft_contract.functions.names(token_id).call(),
                "creationYear": nft_contract.functions.creationYears(token_id).call(),
                "artist": nft_contract.functions.artists(token_id).call(),
                "emoji": nft_contract.functions.emojis(token_id).call(),
                "seller": auction['seller'],
                "highestBidder": auction['highestBidder'],
                "startingPrice": auction['startingPrice'],
                "highestBid": auction['highestBid'],
                "endTime": auction['endTime'],
                "active": auction['active']
                })

            else:
                raise Exception(f"Contratto non riconosciuto: {nft_contract_address}")

            

            


        except Exception as e:
            print(f"Errore nel recupero NFT {token_id}: {str(e)}")

    return nfts_to_show

