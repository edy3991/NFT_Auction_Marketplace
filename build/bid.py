import tkinter as tk
from tkinter import messagebox
import config, time

def place_bid(nft, endTime):
        
        if endTime < int(time.time()):
            messagebox.showerror("Errore", "L'asta è terminata, non puoi più fare offerte.")
            return
        else:
            # Finestra di dialogo per fare un'offerta
            bid_window = tk.Toplevel()
            bid_window.title(f"Offerta per {nft['name']}")
            bid_window.geometry("400x300")
            bid_window.configure(bg='#0d0d12')
            bid_window.resizable(False, False)
            
            # Centra la finestra
            bid_window.grab_set()
            
            # Contenuto della finestra
            title_label = tk.Label(bid_window, text=f"Fai un'offerta per:", 
                                font=("Arial", 16, "bold"), fg="white", bg='#0d0d12')
            title_label.pack(pady=10)
            
            nft_label = tk.Label(bid_window, text=nft["name"], font=("Arial", 14), 
                                fg="#00ff88", bg='#0d0d12')
            nft_label.pack()
            
            price_label = tk.Label(bid_window, text=f"Prezzo attuale: {nft['highestBid']}", 
                                font=("Arial", 12), fg="white", bg='#0d0d12')
            price_label.pack(pady=10)
            
            bid_frame = tk.Frame(bid_window, bg='#0d0d12')
            bid_frame.pack(pady=20)
            
            tk.Label(bid_frame, text="La tua offerta (ETH):", font=("Arial", 10), 
                    fg="white", bg='#0d0d12').pack()
            
            bid_var = tk.StringVar(value=nft['highestBid'])
            bid_entry = tk.Entry(bid_frame, textvariable=bid_var, font=("Arial", 12), 
                                justify="center", bg='#21212b', fg="white", insertbackground="white")
            bid_entry.pack(pady=10)
            
            # Pulsanti
            btn_frame = tk.Frame(bid_window, bg='#0d0d12')
            btn_frame.pack(pady=20)
            
            confirm_btn = tk.Button(btn_frame, text="Conferma Offerta", font=("Arial", 10, "bold"),
                                bg='#00aaff', fg="black", relief="flat", width=15,
                                command=lambda: confirm_bid(nft, bid_var.get(), bid_window))
            confirm_btn.pack(side=tk.LEFT, padx=10)
            
            cancel_btn = tk.Button(btn_frame, text="Annulla", font=("Arial", 10, "bold"),
                                bg='#ff5555', fg="black", relief="flat", width=15,
                                command=bid_window.destroy)
            cancel_btn.pack(side=tk.LEFT, padx=10)
    

def confirm_bid(nft, amount, window):
    try:
        bid_amount = float(amount)
        current_price = float(nft['highestBid'])

        if bid_amount <= current_price:
            messagebox.showerror("Errore", f"L'offerta deve essere maggiore del prezzo corrente ({nft['highestBid']})")
            return

        deployer = config.wallet
        p_key = config.p_key
        nonce = config.w3.eth.get_transaction_count(deployer, "pending")

        # Recupera tutte le aste
        all_addresses = config.auction_manager_contract.functions.getAllAuctions().call()
        nft_id = nft['tokenId']
        found = False

        for addr in all_addresses:

            auction_contract = config.w3.eth.contract(address=addr, abi=config.auction_abi)
            details = auction_contract.functions.getAuctionDetails().call()
            # details = (seller, nftContract, tokenId, startingPrice, highestBid, highestBidder, endTime, active)
            # Controlla se l'NFT corrisponde
            if int(details[2]) == int(nft_id) and details[7]:  # tokenId e active
                found = True

                tx = auction_contract.functions.placeBid().build_transaction({
                    "from": deployer,
                    "value": config.w3.to_wei(str(bid_amount), "ether"),
                    "nonce": nonce,
                    "gas": 200_000,
                    "gasPrice": config.w3.to_wei("10", "gwei")
                })

                signed_tx = config.w3.eth.account.sign_transaction(tx, private_key=p_key)
                tx_hash = config.w3.eth.send_raw_transaction(signed_tx.raw_transaction)
                receipt = config.w3.eth.wait_for_transaction_receipt(tx_hash)

                messagebox.showinfo("Offerta Confermata",
                                    f"Hai offerto {bid_amount} ETH per {nft['name']}!\nTx: {tx_hash.hex()}")
                window.destroy()
                break

        if not found:
            messagebox.showerror("Errore", "Non è stata trovata l'asta per questo NFT o l'asta non è attiva.")

    except ValueError:
        messagebox.showerror("Errore", "Inserisci un importo valido")
    except Exception as e:
        messagebox.showerror("Errore Blockchain", f"Impossibile piazzare l'offerta:\n{str(e)}")
