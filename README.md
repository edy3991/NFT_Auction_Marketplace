# NFT Auction Marketplace

**University project · September 2025 · Local Ethereum blockchain**

A desktop NFT marketplace built with **Python (Tkinter and Web3.py)** and **Solidity**, using **Hardhat** to simulate an Ethereum blockchain locally. Users can select a test account, mint NFTs in three categories, list them for auction, browse auctions created by other accounts, and place bids with simulated ETH.

> **Academic context:** I developed this project in September 2025. It was particularly challenging because I chose to combine concepts and practical work from **two separate university courses into a single application**, even though this integration was **not required**. My goal was to explore how a Python desktop interface, Ethereum smart contracts, and a local blockchain could work together in one project.

## Features

- **20 local Ethereum test accounts:** Hardhat starts with 20 prefunded accounts for development and testing.
- **Account selection:** use different test wallets from the desktop application.
- **NFT creation:** mint NFTs in three categories—**Games**, **Art**, and **Music**—with category-specific attributes.
- **My NFT:** view NFTs owned by the selected account that have **not** been listed for auction.
- **Auction creation:** list an NFT for auction, choosing a starting price and duration.
- **Auction discovery:** browse auctions created by other addresses on the same local blockchain.
- **Bidding and settlement:** place bids and use the auction smart contracts to manage the auction lifecycle.

### Why test accounts instead of MetaMask?

For **purely academic reasons**, I deliberately chose **not to build a JavaScript-based web frontend or integrate MetaMask**. Instead, the application uses Python/Tkinter and the **20 demo accounts automatically provided by `npx hardhat node`**. Their addresses and test private keys are used **only on the local development blockchain** to sign transactions through Web3.py.

JavaScript/TypeScript are still used for the **Hardhat development and deployment tooling**; the decision was about the application interface and wallet integration.

## How the marketplace works

1. Start the local Hardhat blockchain. It provides 20 funded, **fake-ETH** test accounts.
2. Deploy the NFT collection contracts and the auction manager.
3. Launch the Python application and select one of the test accounts.
4. Create a Games, Art, or Music NFT. This is useful because users do not normally have NFTs available in a fresh local blockchain environment.
5. View unlisted NFTs in **My NFT**, or put one up for auction.
6. Close and reopen the application, sign in with a **different test account**, and browse the NFTs that other addresses have listed for auction. The local Hardhat node must **remain running** for its blockchain state to persist.

## Tech stack

| Layer | Technologies |
| --- | --- |
| Desktop interface | Python, Tkinter |
| Blockchain interaction | Web3.py |
| Smart contracts | Solidity, OpenZeppelin ERC-721 |
| Local blockchain and deployment | Hardhat 2, ethers.js, TypeScript |
| Development environment | Node.js, npm, Python 3 |

## Project structure

```text
.
├── contracts/               # Solidity NFT and auction contracts
│   ├── NFT.sol
│   ├── GamesNFT.sol
│   ├── ArtNFT.sol
│   ├── MusicNFT.sol
│   ├── Auction.sol
│   ├── AuctionManager.sol
│   └── FactoryNFT.sol     # Experimental alternative; not used in the current deployment
├── frontend/                # Tkinter GUI and Web3.py application logic
│   ├── login.py
│   ├── dashboard.py
│   ├── config.py
│   └── ...
├── scripts/
│   └── deploy.ts           # Deploys contracts and updates their local addresses
├── test/                    # Hardhat tests (if present)
├── hardhat.config.ts
├── package.json
├── package-lock.json
├── requirements.txt
└── README.md
```

`AuctionManager.sol` creates an `Auction` contract when a new auction is opened. The three NFT collection contracts are deployed **without minting any NFTs initially**; tokens are created through the application's mint functions as users interact with it. `FactoryNFT.sol` is included as an experimental alternative but is **not required for the current application flow**.

## Getting started

### Requirements

- **Node.js and npm**, using a Node.js version compatible with the project's **Hardhat 2.26.x** installation (Node.js **22 LTS** is a sensible starting point; avoid Node.js 25, which triggers a compatibility warning).
- **Python 3** and **pip**.
- Python with **Tkinter** support (a desktop environment is required).
- A terminal; the instructions below use macOS/Linux shell syntax.

All commands below should be run from the **project root**, unless stated otherwise.

### 1. Install dependencies

```bash
npm ci
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the environment using `.venv\\Scripts\\activate` instead. Ensure that `requirements.txt` contains the Python packages actually used by your installation, including Web3.py and GUI-related dependencies where applicable.

### 2. Start the local Ethereum blockchain — Terminal 1

```bash
npx hardhat node
```

Hardhat starts a local JSON-RPC server, normally at **`http://127.0.0.1:8545`**, and prints **20 test account addresses and private keys** with test ETH. **Keep this terminal running** while using the marketplace.

### 3. Compile and deploy the smart contracts — Terminal 2

```bash
npx hardhat compile
npx hardhat run scripts/deploy.ts --network localhost
```

The deployment script deploys **GamesNFT**, **ArtNFT**, **MusicNFT**, and **AuctionManager**. The optional **NFTFactory** deployment is intentionally disabled because it is not used by the current GUI workflow.

After a successful deployment, the script updates **`frontend/contracts.json`** with the local contract addresses. With the standard Hardhat test accounts, it also creates **`20_accounts.json`** if the file does not already exist; the Python application reads this file to obtain the selected test wallet's key.

**Both JSON files are local configuration files and should not be committed.** Never use these demo private keys to hold real assets.

### 4. Launch the application — Terminal 3

Keep the Hardhat node running. From the project root, with the Python virtual environment active:

```bash
python3 frontend/login.py
```

The login screen is the intended entry point: it selects the account required by the marketplace dashboard. Run from the **project root** rather than `frontend/`, because some Python modules use paths such as `artifacts/contracts/...` and `frontend/contracts.json` relative to the working directory.

### 5. Try a complete flow

1. Select a Hardhat test account in the login screen.
2. Create a new NFT from one of the three categories.
3. Find an unlisted NFT under **My NFT**.
4. Create an auction for that NFT.
5. Close the Python application **without stopping Hardhat**, reopen it and log in with another test account.
6. Browse the available auctions and place a bid using simulated ETH.

### Restarting the project

A restarted `npx hardhat node` normally creates a **fresh local blockchain**, so previously minted NFTs and auctions will no longer exist. Re-run the deployment command before relaunching the Python GUI to regenerate contract addresses for that node. Closing **only the Python application** does not reset the blockchain as long as the Hardhat node remains running.

## Screenshots

Screenshots of the dashboard, NFT creation, **My NFT**, auction creation, and bidding can be added to `docs/screenshots/` to demonstrate the application without requiring visitors to set up a local blockchain.

<!-- Add screenshots after saving them, for example:
![Marketplace dashboard](docs/screenshots/dashboard.png)
![NFT creation](docs/screenshots/create-nft.png)
![Auction listing](docs/screenshots/auctions.png)
-->

## Notes and limitations

This project was built as an **academic prototype**, not as a production-ready or security-audited marketplace. The blockchain, funds, and wallet accounts are for **local testing only**. Some contract functionality and security checks would need additional review before any public-network deployment. The GUI was designed for learning and functionality rather than production UI polish.

**Original development:** September 2025. **Repository publication:** later, for portfolio and educational purposes.
