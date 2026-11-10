import json
from web3 import Web3

# account che userà la GUI
wallet = None
p_key = None

# nonce per le transazioni
current_nonce = None

# connessione a Hardhat local node (puoi mettere anche Ganache o testnet)
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

def get_p_key(address):
    with open("./20_accounts.json", "r") as f:
        data = json.load(f)
        for acc in data:
            if acc["address"] == address:
                return acc["privateKey"]
    return None

# carico gamesNFT ABI dal file compilato
with open("artifacts/contracts/GamesNFT.sol/GamesNFT.json") as f1:
    games_nft_json = json.load(f1)
games_nft_abi = games_nft_json["abi"]

# carico artNFT ABI dal file compilato
with open("artifacts/contracts/ArtNFT.sol/ArtNFT.json") as f2:
    art_nft_json = json.load(f2)
art_nft_abi = art_nft_json["abi"]

# carico musicNFT ABI dal file compilato
with open("artifacts/contracts/MusicNFT.sol/MusicNFT.json") as f3:
    music_nft_json = json.load(f3)
music_nft_abi = music_nft_json["abi"]

with open("artifacts/contracts/AuctionManager.sol/AuctionManager.json") as f4:
    auction_manager_json = json.load(f4)
auction_manager_abi = auction_manager_json["abi"]

with open("artifacts/contracts/Auction.sol/Auction.json") as f:
    data = json.load(f)
auction_abi = data["abi"]

with open("build/contracts.json") as f:
    contracts = json.load(f)


# address del contratto già deployato
AUCTION_MANAGER_CONTRACT_ADDRESS = contracts["AuctionManager"]
auction_manager_contract = w3.eth.contract(address=AUCTION_MANAGER_CONTRACT_ADDRESS, abi=auction_manager_abi)


# address del contratto già deployato
GAMESNFT_CONTRACT_ADDRESS = contracts["GamesNFT"]
games_nft_contract = w3.eth.contract(address=GAMESNFT_CONTRACT_ADDRESS, abi=games_nft_abi)

# address del contratto già deployato
ARTNFT_CONTRACT_ADDRESS = contracts["ArtNFT"]
art_nft_contract = w3.eth.contract(address=ARTNFT_CONTRACT_ADDRESS, abi=art_nft_abi)

# address del contratto già deployato
MUSICNFT_CONTRACT_ADDRESS = contracts["MusicNFT"]
music_nft_contract = w3.eth.contract(address=MUSICNFT_CONTRACT_ADDRESS, abi=music_nft_abi)