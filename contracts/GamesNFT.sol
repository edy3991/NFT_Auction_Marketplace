// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.28;

import "./NFT.sol";

contract GamesNFT is NFTBase {
    int public level;
    string public rarity;
    uint public offset = 1000;

    mapping(uint => string) public names;
    mapping(uint => int) public levels;
    mapping(uint => string) public rarities;
    mapping(uint => string) public emojis;

    constructor(string memory _name, int _level, string memory _rarity, string memory _emoji) 
    NFTBase(_name, "", _emoji) {
        level = _level;
        rarity = _rarity;
    }

    function mintGameNFT(
        address to, 
        string memory _name,
        int _level, 
        string memory _rarity, 
        string memory _emoji
    ) 
    external returns (uint) {
        uint tokenId = mintNFT(to, offset); // chiama internal di NFTBase
        names[tokenId] = _name;
        levels[tokenId] = _level;
        rarities[tokenId] = _rarity;
        emojis[tokenId] = _emoji;

        return tokenId;
    }
}

