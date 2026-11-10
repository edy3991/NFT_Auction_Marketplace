// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.28;

import "./GamesNFT.sol";
import "./ArtNFT.sol";
import "./MusicNFT.sol";

contract NFTFactory {
    event NFTCreated(address nftAddress, string nftType, string name);
    mapping(address => address[]) public userContracts;

    function createGameNFT(string memory _name, int _level, string memory _rarity, string memory _emoji) external {
        GamesNFT nft = new GamesNFT(_name, _level, _rarity, _emoji);
        userContracts[msg.sender].push(address(nft));
        emit NFTCreated(address(nft), "GameNFT", _name);
    }

    // Funzione view per leggere tutti gli NFT creati da un utente
    function getUserNFTs(address user) external view returns(address[] memory) {
        return userContracts[user];
    }

    // commenta se devi deployare
    function createArtNFT(string memory _name, uint _creationYear, string memory _artist, string memory _emoji) external {
        ArtNFT nft = new ArtNFT(_name, _creationYear, _artist, _emoji);
        userContracts[msg.sender].push(address(nft));
        emit NFTCreated(address(nft), "ArtNFT", _name);
    }

    function createMusicNFT(string memory _name, string memory _artist, int _duration, string memory _emoji) external {
        MusicNFT nft = new MusicNFT(_name, _artist, _duration, _emoji);
        userContracts[msg.sender].push(address(nft));
        emit NFTCreated(address(nft), "MusicNFT", _name);
    }
}