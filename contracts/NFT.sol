// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.28;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";

contract NFTBase is ERC721 {
    uint public nextTokenId;
    string public emoji;

    mapping(uint => string) private _tokenURIs;

    // --- Nuovi mapping e array per tracciare token per owner ---
    mapping(address => uint[]) private ownedTokens;
    mapping(uint => uint) private ownedTokensIndex; // tokenId -> index nell'array

    constructor(string memory _name, string memory _symbol, string memory _emoji) ERC721(_name, _symbol) {
        emoji = _emoji;
    }

    // --- Mint ---
    function mintNFT(address to, uint nft_offset) internal returns (uint) {
        uint tokenId = nextTokenId + nft_offset;
        _safeMint(to, tokenId);
        nextTokenId++;
        return tokenId;
    }

    // --- Burn ---
    function burn(uint tokenId) external {
        require(ownerOf(tokenId) == msg.sender, "Solo proprietario");
        _burn(tokenId);
    }

    // --- Override di _update (OpenZeppelin v5.x) ---
    function _update(address to, uint256 tokenId, address auth) internal override returns (address) {
        address from = super._update(to, tokenId, auth);

        if (from != address(0)) {
            _removeToken(from, tokenId);
        }
        if (to != address(0)) {
            _addToken(to, tokenId);
        }

        return from;
    }

    // --- Gestione array owner ---
    function _addToken(address to, uint tokenId) private {
        ownedTokensIndex[tokenId] = ownedTokens[to].length;
        ownedTokens[to].push(tokenId);
    }

    function _removeToken(address from, uint tokenId) private {
        uint lastTokenIndex = ownedTokens[from].length - 1;
        uint tokenIndex = ownedTokensIndex[tokenId];

        if (tokenIndex != lastTokenIndex) {
            uint lastTokenId = ownedTokens[from][lastTokenIndex];
            ownedTokens[from][tokenIndex] = lastTokenId;
            ownedTokensIndex[lastTokenId] = tokenIndex;
        }

        ownedTokens[from].pop();
        delete ownedTokensIndex[tokenId];
    }

    // --- Funzione pubblica per ottenere token di un owner ---
    function tokensOf(address owner) external view returns (uint[] memory) {
        return ownedTokens[owner];
    }
}
