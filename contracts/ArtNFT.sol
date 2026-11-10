// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.28;
import "./NFT.sol";

contract ArtNFT is NFTBase {
    uint public offset = 3000;
    uint public creationYear;
    string public artist;

    mapping(uint => string) public names;
    mapping(uint => uint) public creationYears;
    mapping(uint => string) public artists;
    mapping(uint => string) public emojis;

    constructor(string memory _name, uint _creationYear, string memory _artist, string memory _emoji) NFTBase(_name, "", _emoji) {
        creationYear = _creationYear;
        artist = _artist;
    }

    function mintArtNFT(
        address to,
        string memory _name,
        uint _creationYear,
        string memory _artist,
        string memory _emoji
    ) external returns (uint) {
        uint tokenId = mintNFT(to, offset); // chiama già _update in NFTBase
        names[tokenId] = _name;
        creationYears[tokenId] = _creationYear;
        artists[tokenId] = _artist;
        emojis[tokenId] = _emoji;
        return tokenId;
    }
}
