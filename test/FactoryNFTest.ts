import hre from "hardhat";

async function main() {
  const [deployer] = await hre.ethers.getSigners();
  console.log("Deploying with account:", deployer.address);

  // Deploy del FactoryNFT
  const FactoryNFT = await hre.ethers.getContractFactory("NFTFactory");
  const factory = await FactoryNFT.deploy();
  await factory.waitForDeployment();
  console.log("FactoryNFT deployed at:", await factory.getAddress());

  // NFT base deploy
  // const NFTBaseFactory = await ethers.getContractFactory("NFTBase"); 
  // const nftBase = await NFTBaseFactory.deploy(
  //   "TestNFT",       // _name
  //   "TNFT",          // _symbol
  //   "🎨"             // _emoji
  // );
  
  // await nftBase.deployed();
  // console.log("NFTBase deployed at:", nftBase.address);

  // Chiamata per far deployare un nuovo GamesNFT dal Factory
  let tx1 = await factory.connect(deployer).createGameNFT("prova nft game", 0, "prova", "");
  // let tx1 = await factory.connect(deployer).createGameNFT("prova nft game", 0, "prova", "");
  await tx1.wait();
  let nfts = await factory.getUserNFTs(deployer.address);
  console.log("NFTs deployed at:", nfts);

  // Chiamata per far deployare un nuovo ArtNFT dal Factory
  let tx2 = await factory.connect(deployer).createArtNFT("prova nft art", 1, "prova", "");
  let receipt2 = await tx2.wait();
  let event2 = receipt2.events?.find((e: any) => e.event === "NFTCreated");
  console.log("New ArtNFT deployed at:", event2.args?.nftAddress);

  // // Chiamata per far deployare un nuovo MusicNFT dal Factory
  let tx3 = await factory.connect(deployer).createMusicNFT("prova nft music", "prova", 2, "");
  let receipt3 = await tx3.wait();
  let event3 = receipt3.events?.find((e: any) => e.event === "NFTCreated");
  console.log("New MusicNFT deployed at:", event3.args?.nftAddress);

  // Eventuale deploy AuctionManager nello stesso script
  const AuctionManager = await hre.ethers.getContractFactory("AuctionManager");
  const auctionManager = await AuctionManager.deploy();
  await auctionManager.waitForDeployment();
  console.log("AuctionManager deployed at:", await auctionManager.getAddress());


}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
