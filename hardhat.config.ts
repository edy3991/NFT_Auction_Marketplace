import { HardhatUserConfig } from "hardhat/config";
import "@nomicfoundation/hardhat-toolbox";
//import "@nomicfoundation/hardhat-ignition";
import { task } from "hardhat/config";
import { HardhatRuntimeEnvironment } from "hardhat/types";



const config: HardhatUserConfig = {
  solidity: "0.8.28",
  networks: {
    sepolia: {
      url: process.env.SEPOLIA_RPC_URL || "",
      accounts: process.env.SEPOLIA_PRIVATE_KEY ? [process.env.SEPOLIA_PRIVATE_KEY] : [],
    },
  },
};

export default config;

task("accounts-json", "Print accounts in JSON")
  .setAction(async (_, hre: HardhatRuntimeEnvironment) => {
    const accounts = await hre.ethers.getSigners();
    const result: { address: string; privateKey: string }[] = [];

    for (let i = 0; i < accounts.length; i++) {
      const pk = hre.network.config.accounts[i];
      result.push({ address: await accounts[i].getAddress(), privateKey: pk });
    }

    console.log(JSON.stringify(result, null, 2));
  });




// import type { HardhatUserConfig } from "hardhat/config";

// import hardhatToolboxMochaEthersPlugin from "@nomicfoundation/hardhat-toolbox-mocha-ethers";
// import { configVariable } from "hardhat/config";

// const config: HardhatUserConfig = {
//   plugins: [hardhatToolboxMochaEthersPlugin],
//   solidity: {
//     profiles: {
//       default: {
//         version: "0.8.28",
//       },
//       production: {
//         version: "0.8.28",
//         settings: {
//           optimizer: {
//             enabled: true,
//             runs: 200,
//           },
//         },
//       },
//     },
//   },
//   networks: {
//     hardhatMainnet: {
//       type: "edr-simulated",
//       chainType: "l1",
//     },
//     hardhatOp: {
//       type: "edr-simulated",
//       chainType: "op",
//     },
//     sepolia: {
//       type: "http",
//       chainType: "l1",
//       url: configVariable("SEPOLIA_RPC_URL"),
//       accounts: [configVariable("SEPOLIA_PRIVATE_KEY")],
//     },
//   },
// };

// export default config;
