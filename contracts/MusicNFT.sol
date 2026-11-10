// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.28;

import "./NFT.sol";

contract MusicNFT is NFTBase {
    uint public offset = 2000;
    string public artist;
    int public duration;

    mapping(uint => string) public names;
    mapping(uint => string) public artists;
    mapping(uint => int) public durations;
    mapping(uint => string) public emojis;

    constructor(string memory _name, string memory _artist, int _duration, string memory _emoji) 
    NFTBase(_name, "", _emoji) {
        artist = _artist;
        duration = _duration;
    }

    function mintMusicNFT(
        address to,
        string memory _name,
        string memory _artist,
        int _duration,
        string memory _emoji
    ) external returns (uint) {
        uint tokenId = mintNFT(to, offset); // chiama internal di NFTBase
        names[tokenId] = _name;
        artists[tokenId] = _artist;
        durations[tokenId] = _duration;
        emojis[tokenId] = _emoji;

        return tokenId;
    }
}

