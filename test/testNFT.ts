import hre from "hardhat";

async function main() {
  const [deployer, user1, user2] = await hre.ethers.getSigners();

  console.log("Deployer:", deployer.address);
  console.log("User1:", user1.address);
  console.log("User2:", user2.address);

  // Deploy del FactoryNFT
  const FactoryNFT = await hre.ethers.getContractFactory("NFTFactory");
  const factory = await FactoryNFT.deploy();
  await factory.waitForDeployment();
  console.log("FactoryNFT deployed at:", await factory.getAddress());

  // Chiamata per far deployare un nuovo GamesNFT dal Factory
  let tx_nft_g = await factory.connect(deployer).createGameNFT("prova nft game", 0, "prova", "");
  await tx_nft_g.wait();
  let nfts1 = await factory.getUserNFTs(deployer.address);
  console.log("NFTs deployed at:", nfts1);

  // Chiamata per far deployare un nuovo ArtNFT dal Factory
  let tx_nft_a = await factory.connect(deployer).createArtNFT("prova nft art", 1, "prova", "");
  await tx_nft_a.wait();
  let nfts2 = await factory.getUserNFTs(deployer.address);
  console.log("NFTs deployed at:", nfts2);

  // Chiamata per far deployare un nuovo MusicNFT dal Factory
  let tx_nft_m = await factory.connect(deployer).createMusicNFT("prova nft music", "prova", 2, "");
  await tx_nft_m.wait();
  let nfts3 = await factory.getUserNFTs(deployer.address);
  console.log("NFTs deployed at:", nfts3);

  // --- Deploy AuctionManager ---
  const AuctionManager = await hre.ethers.getContractFactory("AuctionManager");
  const auctionManager = await AuctionManager.deploy();
  await auctionManager.waitForDeployment();
  console.log("AuctionManager deployed at:", await auctionManager.getAddress());

  // --- Create Auction 1---
  const tx_au_1 = await auctionManager.createAuction(
    await nfts1.getAddress(),
    3600, // durata in s
    hre.ethers.parseEther("0.1") // prezzo iniziale in wei
  );
  await tx1.wait();
  console.log("Auction created for GameNFT");

  const auctions1 = await auctionManager.getAllAuctionAddresses();
  const auctionAddress1 = auctions1[auctions1.length - 1]; // l’ultima creata
  const Auction1 = await ethers.getContractFactory("Auction");
  const auction1 = Auction1.attach(auctionAddress1);

  // --- Create Auction 2---
  const tx_au_2 = await auctionManager.createAuction(
    await nfts2.getAddress(),
    50, // durata in s
    hre.ethers.parseEther("0.5") // prezzo iniziale in wei
  );
  await tx1b.wait();
  console.log("Auction created for ArtNFT");

  const auctions2 = await auctionManager.getAllAuctionAddresses();
  const auctionAddress2 = auctions1[auctions1.length - 1]; // l’ultima creata
  const Auction2 = await ethers.getContractFactory("Auction");
  const auction2 = Auction1.attach(auctionAddress1);


  // Recupero degli indirizzi delle aste create
  const auctions_addr: string[] = await auctionManager.getAllAuctions();
  console.log("Auction addresses:", auctions_addr);

  // Itero su tutte le aste per leggere i dettagli
  for (const addr of auctions_addr) {
    console.log("\nAuction at:", addr);

    // Attacca al contratto Auction (devi avere l’ABI dell’Auction singola)
    const Auction = await ethers.getContractFactory("Auction");
    const auction = Auction.attach(addr);

    // Esempio: leggi alcuni dettagli
    const owner = await auction.owner();
    const nftAddress = await auction.nftAddress();
    const tokenId = await auction.tokenId();
    const highestBid = await auction.highestBid();

    console.log("  Owner:", owner);
    console.log("  NFT:", nftAddress);
    console.log("  Token ID:", tokenId.toString());
    console.log("  Highest Bid:", highestBid.toString());
  }

  // User1 fa bid su asta 1
  const tx2 = await auction1.connect(user1).placeBid({ value: hre.ethers.parseEther("0.15") });
  await tx2.wait();
  console.log("User1 placed bid 0.15 ETH");

  // User2 fa bid su asta 1 più alto
  const tx3 = await auction1.connect(user2).placeBid({ value: hre.ethers.parseEther("0.20") });
  await tx3.wait();
  console.log("User2 placed bid 0.20 ETH");

  // User1 fa withdraw perché è stato superato
  const tx4 = await auction1.connect(user1).withdraw();
  await tx4.wait();
  console.log("User1 withdrew pending returns");

  // Chiudi asta e User2 riceve NFT
  const tx5 = await auction1.connect(user2).closeAuction();
  await tx5.wait();
  console.log("Auction closed");

  // Dopo che l’asta è scaduta, il proprietario può reclamare l’NFT se non ci sono stati offerenti
  const tx6 = await auction2.connect(deployer).reclaim();
  await tx6.wait();

  const auctions = await auctionManager.getAllAuctions();
  console.log("All auctions:", auctions);
}

main().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
