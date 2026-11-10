// SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.28;
//import "./NFT.sol";
import "@openzeppelin/contracts/token/ERC721/ERC721.sol";

contract Auction {
  uint public auctionID;
  address public seller;
  address public nftContract;
  uint public duration;
  uint public endTime;
  bool public initialized;
  bool public closed;
  uint public tokenId;

  uint public startingPrice;
  address public highestBidder;
  uint public highestBid;
 

  mapping(address => uint) public pendingReturns;

  event AuctionInitialized(uint256 indexed auctionID, address indexed seller, address nftContract, uint256 duration);
  event NewBid(uint256 indexed auctionID, address indexed bidder, uint256 amount);
  event Withdrawn(uint256 indexed auctionID, address indexed bidder, uint256 amount);
  event AuctionClosed(uint256 indexed auctionID, address winner, uint256 amount);
  event NFTReclaimed(uint256 indexed auctionID);

  modifier onlySeller() {
    require(msg.sender == seller, "Not seller!");
    _; // placeholder serve a fare capire che, una volta eseguito il require, deve eseguire il resto della funzione chiamante
  }

  modifier onlyInitialized() {
    require(initialized, "Not initialized!");
    _;
  }

  constructor(address _seller, address _nftContract, uint _tokenId, uint _auctionID, uint _duration, uint _startingPrice) {
    seller = _seller;
    nftContract = _nftContract;
    tokenId = _tokenId;
    auctionID = _auctionID;
    duration = _duration;
    startingPrice = _startingPrice;
    highestBid = _startingPrice;
    highestBidder = address(0);
    endTime = block.timestamp + duration;
    // NOTE: seller must transfer the NFT to this contract, then call confirmDeposit()
  }

    // Seller calls this AFTER having transferred the NFT to this contract
  function confirmDeposit() external onlySeller {
    require(!initialized, "Already initialized!");
    IERC721 nft = IERC721(nftContract); // nftContract = address del contratto NFT
    require(nft.ownerOf(tokenId) == address(this), "NFT not deposited!");
    initialized = true;
    endTime = block.timestamp + duration;
    emit AuctionInitialized(auctionID, seller, nftContract, duration);
  }

  // piazza un'offerta: solo con ETH
    function placeBid() external payable onlyInitialized {
        require(block.timestamp < endTime, "Auction ended");
        require(msg.value > highestBid, "Bid too low");

        if (highestBidder != address(0)) {
            pendingReturns[highestBidder] += highestBid; // pull pattern
        }

        highestBid = msg.value;
        highestBidder = msg.sender;
        emit NewBid(auctionID, msg.sender, msg.value);
    }

    // funzione che permette di ritirare le offerte precedenti
    function withdraw() external {
        uint256 amount = pendingReturns[msg.sender];
        require(amount > 0, "No funds to withdraw");
        pendingReturns[msg.sender] = 0;
        payable(msg.sender).transfer(amount);
        emit Withdrawn(auctionID, msg.sender, amount);
    }

    // chiude l'asta dopo endTime
    function closeAuction() external onlyInitialized {
        require(block.timestamp >= endTime, "Auction not finished");
        require(!closed, "Already closed");

        closed = true; 

        if (highestBidder != address(0)) {
            // trasferisce l'NFT al miglior offerente
            IERC721 nft = IERC721(nftContract); // nftContract = address del contratto NFT
            nft.safeTransferFrom(address(this), highestBidder, tokenId, "");

            // trasferisce i fondi al venditore
            (bool sent, ) = payable(seller).call{value: highestBid}("");
            require(sent, "Failed to send funds to seller");

            emit AuctionClosed(auctionID, highestBidder, highestBid);
        } else {
            //  nessun offerta, NFT rimane al venditore
            emit AuctionClosed(auctionID, address(0), 0);
        }
    }

    // il venditore riceve il suo NFT indietro solo se non c'è stata alcuna offerta e il tempo è scaduto
    function reclaim() external onlySeller {
        require(closed || (initialized && block.timestamp >= endTime), "Not reclaimable yet");
        require(IERC721(nftContract).ownerOf(tokenId) == address(this), "NFT not deposited here");
        IERC721 nft = IERC721(nftContract); // nftContract = address del contratto NFT
        nft.safeTransferFrom(address(this), seller, tokenId, "");
        emit NFTReclaimed(auctionID);
    }

    function getAuctionDetails() external view returns (
      address seller_,
      address nftContract_,
      uint tokenId_,
      uint startingPrice_,
      uint highestBid_,
      address highestBidder_,
      uint endTime_,
      bool active_) 
    {
      return (seller, nftContract, tokenId, startingPrice, highestBid, highestBidder, endTime, initialized && !closed);
    }

}