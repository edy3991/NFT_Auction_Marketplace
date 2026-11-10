import { ethers, network } from "hardhat";
import fs from "fs";
import path from "path";

type ContractKey = "Factory" | "AuctionManager" | "GamesNFT" | "ArtNFT" | "MusicNFT";

async function main() {
  // La GUI Python e' configurata per il nodo Hardhat locale.
  if (network.name !== "localhost") {
    throw new Error("Usa: npx hardhat run scripts/deploy.ts --network localhost");
  }

  const [deployer] = await ethers.getSigners();
  console.log(`Account del deploy: ${deployer.address}`);

  const addresses = {} as Record<ContractKey, string>;

  async function deploy(name: string, key: ContractKey, args: unknown[] = []) {
    console.log(`\nDeploy di ${name}...`);
    const factory = await ethers.getContractFactory(name);
    const contract = await factory.deploy(...args);
    await contract.waitForDeployment();

    const address = await contract.getAddress();
    const code = await ethers.provider.getCode(address);
    if (code === "0x") {
      throw new Error(`${name}: non risulta codice all'indirizzo ${address}`);
    }

    addresses[key] = address;
    console.log(`${key}: ${address}`);
  }

  // Questi sono contratti-collezione VUOTI: i costruttori NON mintano NFT.
  // Le stringhe impostano il nome ERC721 / valori iniziali, non creano token.
  await deploy("GamesNFT", "GamesNFT", ["Games NFT", 0, "", ""]);
  await deploy("ArtNFT", "ArtNFT", ["Art NFT", 0, "", ""]);
  await deploy("MusicNFT", "MusicNFT", ["Music NFT", "", 0, ""]);

  // AuctionManager crea nuovi Auction soltanto a ogni nuova asta.
  await deploy("AuctionManager", "AuctionManager");

  // Questa Factory e' usata per creare altri contratti NFT dinamicamente.
  // Su Hardhat locale puo' richiedere allowUnlimitedContractSize: true.
  //await deploy("NFTFactory", "Factory");

  // Scrivi il JSON solo se TUTTI i deploy sono riusciti.
  const output = path.resolve(process.cwd(), "build", "contracts.json");
  const tmp = `${output}.tmp`;
  fs.writeFileSync(tmp, JSON.stringify(addresses, null, 2) + "\n", "utf8");
  fs.renameSync(tmp, output);

  console.log(`\nOK: aggiornato ${output}`);

  // Il frontend usa 20_accounts.json per firmare le transazioni locali.
  // Se manca, ricreiamo SOLTANTO gli account di test standard di Hardhat.
  // Non sostituiamo mai un file di account gia' esistente.
  const accountsPath = path.resolve(process.cwd(), "20_accounts.json");
  if (!fs.existsSync(accountsPath)) {
    const mnemonic = "test test test test test test test test test test test junk";
    const accounts = Array.from({ length: 20 }, (_, i) => {
      const wallet = ethers.HDNodeWallet.fromPhrase(
        mnemonic,
        "",
        `m/44'/60'/0'/0/${i}`
      );
      return { address: wallet.address, privateKey: wallet.privateKey };
    });

    if (accounts[0].address.toLowerCase() !== deployer.address.toLowerCase()) {
      console.warn(
        "20_accounts.json mancante. Non posso generarlo automaticamente: " +
        "il nodo non usa gli account standard di Hardhat."
      );
    } else {
      fs.writeFileSync(accountsPath, JSON.stringify(accounts, null, 2) + "\n", {
        encoding: "utf8",
        mode: 0o600,
      });
      console.log("Creato 20_accounts.json con le sole chiavi di TEST di Hardhat.");
    }
  }

  console.log("Avvia la GUI dalla cartella principale del progetto.");
}

main().catch((err) => {
  console.error("\nDeployment fallito:", err);
  console.error("contracts.json non viene aggiornato se il deploy e' incompleto.");
  process.exitCode = 1;
});
