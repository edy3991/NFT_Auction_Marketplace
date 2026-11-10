import tkinter as tk
from tkinter import ttk
import all_auctions, nft_details, my_timer, bid

def show_auctions(category, search_text=""):
        # Pulisci il frame
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        # Mostra le aste in base alla categoria e al testo di ricerca
        nfts_to_show = []
        auctions_details = []

        # if category == "Tutti":
        #     for cat in self.nfts:
        #         for nft in self.nfts[cat]:
        #             if search_text.lower() in nft["nome"].lower():
        #                 nfts_to_show.append(nft)
        # else:
        #     for nft in self.nfts.get(category, []):
        #         if search_text.lower() in nft["nome"].lower():
        #             nfts_to_show.append(nft)

        # Chiamo le funzioni per recuperare gli indirizzi delle aste per poi poter ottenere il tokenId degli nft e mostrare le aste corrette
        try:
            auctions_details = all_auctions.get_all_auctions_details()

        except Exception as e:
            print(str(e))
        
        try:
            nfts_to_show = nft_details.get_nft_details(auctions_details)
        except Exception as e:
            print(str(e))
        
        # print("Dettagli aste: ", auctions_details)
        # print("Dettagli nft: ", nfts_to_show)







        
        # Organizza gli NFT in una griglia
        for i, nft in enumerate(nfts_to_show):
            row = i // 5
            col = i % 5
            
            nft_frame = tk.Frame(self.scrollable_frame, bg='#21212b', padx=15, pady=15, 
                                relief="raised", bd=2)
            nft_frame.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")
            
            # Icona NFT
            icon_label = tk.Label(nft_frame, text=nft["emoji"], font=("Arial", 40), 
                                 bg='#21212b', fg="white")
            icon_label.pack(pady=10)
            
            # Nome NFT
            name_label = tk.Label(nft_frame, text=nft["name"], font=("Arial", 14, "bold"), 
                                 bg='#21212b', fg="white")
            name_label.pack(pady=5)
            
            # Offerte
            price_label = tk.Label(nft_frame, text=f"Prezzo: {nft['highestBid']} ETH", 
                                  font=("Arial", 12), bg='#21212b', fg="#00ff88")
            price_label.pack(pady=2)
            
            # Prezzo iniziale
            bids_label = tk.Label(nft_frame, text=f"Prezzo iniziale: {nft['startingPrice']} ETH", 
                                 font=("Arial", 10), bg='#21212b', fg="#a0a0a0")
            bids_label.pack(pady=2)
            
            # Scadenza
            time_label = tk.Label(nft_frame, font=("Arial", 10), bg='#21212b', fg="#ff5555")
            time_label.pack(pady=2)
            
            my_timer.update_timer(time_label, int(nft['endTime']), nft['tokenId'])

            # Pulsante Offri
            bid_button = tk.Button(nft_frame, text="Fai un'offerta", font=("Arial", 10, "bold"),
                                  bg='#3a3a4a', fg="black", relief="flat",
                                  command=lambda n=nft: bid.place_bid(n, int(nft['endTime'])))
            bid_button.pack(pady=10, ipadx=10)
            
        # Se non ci sono risultati
        if not nfts_to_show:
            self.scrollable_frame.grid_rowconfigure(0, weight=1)
            self.scrollable_frame.grid_columnconfigure(0, weight=1)

            no_results = tk.Label(
                self.scrollable_frame,
                text="Nessun'asta trovata",
                font=("Arial", 16),
                fg="white",
                bg="#0d0d12"
            )
            no_results.grid(row=0, column=0, sticky="nsew", pady=50)