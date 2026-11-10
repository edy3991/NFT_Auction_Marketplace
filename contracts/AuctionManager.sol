// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.28;
import "./Auction.sol";

contract AuctionManager {
    uint public auctionCount;
    address[] public auctionList;
    mapping(uint => address) public auctions;

    event AuctionCreated(uint indexed auctionId, address auctionAddress, address indexed seller, address nftContract, uint startingPrice);

    // crea una nuova asta
    function createAuction(address nftContract, uint tokenId, uint duration, uint startingPrice) external returns (address) {
        auctionCount++;
        Auction newAuction = new Auction(msg.sender, nftContract, tokenId, auctionCount, duration, startingPrice);
        auctions[auctionCount] = address(newAuction);
        auctionList.push(address(newAuction));
        emit AuctionCreated(auctionCount, address(newAuction), msg.sender, nftContract, newAuction.startingPrice());
        return address(newAuction);
    }

    // ritorna l'indirizzo del contratto dell'asta dato il suo ID
    function getAuctionAddress(uint id) external view returns (address) {
        return auctions[id];
    }

    // ritorna la lista di tutte le aste create
    function getAllAuctions() external view returns (address[] memory) {
        return auctionList;
    }

    function clearAuctions() public {
        for (uint i = 0; i < auctionCount; i++) {
            delete auctions[i];
        }
        delete auctionList; // resetta anche l’array
        auctionCount = 0; // resetti il contatore
    }
}