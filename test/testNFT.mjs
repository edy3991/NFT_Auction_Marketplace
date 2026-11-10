import { ethers } from "hardhat"; // importa ethers direttamente

// top-level await funziona
const [deployer, user1, user2] = await ethers.getSigners();

console.log("Accounts:", deployer.address, user1.address, user2.address);

// --- Deploy NFT ---
const GamesNFT = await ethers.getContractFactory("GamesNFT");
const gameNFT = await GamesNFT.deploy("Game One", 5, "Rare");
await gameNFT.deployed();
console.log("GameNFT deployed at:", gameNFT.address);

// --- Deploy ArtNFT ---
const ArtNFT = await ethers.getContractFactory("ArtNFT");
const artNFT = await ArtNFT.deploy("Mona Lisa", 1503, "Masterpiece");
await artNFT.deployed();
console.log("ArtNFT deployed at:", artNFT.address);

// --- Deploy MusicNFT ---
const MusicNFT = await ethers.getContractFactory("MusicNFT");
const musicNFT = await MusicNFT.deploy("Song X", "Artist Y");
await musicNFT.deployed();
console.log("MusicNFT deployed at:", musicNFT.address);

// --- Deploy AuctionManager ---
const AuctionManager = await ethers.getContractFactory("AuctionManager");
const auctionManager = await AuctionManager.deploy();
await auctionManager.deployed();
console.log("AuctionManager deployed at:", auctionManager.address);

// --- Crea asta ---
const tx1 = await auctionManager.createAuction(
  gameNFT.address,
  3600,
  ethers.utils.parseEther("0.1")
);
await tx1.wait();
console.log("Auction created for GameNFT");
