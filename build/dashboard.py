import tkinter as tk
from tkinter import ttk
from web3 import Web3
import json, my_timer, bid
import pop_up, all_auctions, config, nft_details
from PIL import Image, ImageTk
from time import sleep

class NFTMarketplace:
    def __init__(self, root, owner):

        #contracts = self.load_contracts() #IMPORTANTE
        self.owner = owner
        self.root = root
        self.root.title("Etheria")
        self.root.geometry("1000x700")
        self.root.configure(bg="#74030e")

        # Titolo
        self.title_frame = tk.Frame(self.root, bg='#0d0d12')
        self.title_frame.pack(pady=20)

        self.logo_image = Image.open("build/assets/etheria.png")
        self.logo_image = self.logo_image.resize((200, 85))
        self.logo_photo = ImageTk.PhotoImage(self.logo_image)

        self.logo_label = tk.Label(self.title_frame, image=self.logo_photo, bg="#74030e")
        self.logo_label.pack(pady=20)

        
        
        self.setup_ui()

    def load_contracts(web3_provider="http://127.0.0.1:8545"):
        w3 = Web3(Web3.HTTPProvider(web3_provider))
        
        # Legge gli indirizzi dei contratti
        with open("build/contracts.json") as f:
            addresses = json.load(f)
        
        contracts = {}
        
        # Per ogni contratto, carica ABI + crea l'istanza
        for name, address in addresses.items():
            with open(f"artifacts/contracts/{name}.sol/{name}.json") as f:
                abi_json = json.load(f)
            contracts[name] = w3.eth.contract(address=address, abi=abi_json["abi"])
        
        return contracts
        
    def setup_ui(self):

        # Stato corrente
        self.current_category = "Tutti"
        self.current_search_text = ""
        
        subtitle_label = tk.Label(self.title_frame, text="Aste di NFT digitali collezionabili", 
                                 font=("Arial", 12), fg="#a0a0a0", bg='#0d0d12')
        subtitle_label.pack(pady=5)

                # --- FRAME SALDO UTENTE ---
        balance_frame = tk.Frame(self.root, bg="#0d0d12", bd=2, relief="ridge")
        balance_frame.place(relx=0.85, rely=0.02)  # in alto a destra

        balance_title = tk.Label(balance_frame, text="Saldo:", font=("Arial", 10, "bold"), fg="white", bg="#0d0d12")
        balance_title.pack(padx=5, pady=2)

        self.balance_label = tk.Label(balance_frame, font=("Arial", 12, "bold"), fg="#00ff88", bg="#0d0d12")
        self.balance_label.pack(padx=5, pady=2)

        def aggiorna_saldo():
            try:
                # legge il saldo dell'utente in wei e lo converte in ETH
                balance_wei = config.w3.eth.get_balance(self.owner)
                balance_eth = config.w3.from_wei(balance_wei, "ether")
                self.balance_label.config(text=f"{balance_eth:.4f} ETH")
            except Exception as e:
                self.balance_label.config(text=f"Errore: {str(e)}")
            
            # richiama se stessa ogni 5 secondi
            self.root.after(10000, aggiorna_saldo)

        # avvia il primo aggiornamento
        aggiorna_saldo()
        
        # Categorie
        categories_frame = tk.Frame(self.root, bg='#0d0d12')
        categories_frame.pack(pady=20)
        
        categories = ["Tutti", "Musica", "Videogiochi", "Arte"]
        self.category_buttons = []
        
        for i, category in enumerate(categories):
            btn = tk.Button(categories_frame, text=category, font=("Arial", 10, "bold"),
                           bg="#00e117", fg="black", relief="flat", width=15, height=2,
                           highlightbackground="#FF8400" if category == "Videogiochi" else "#02DFFC"
                           if category == "Musica" else "#08FF42" if category == "Arte" else "#AFB5B0",
                           command=lambda c=category: self.filter_auctions(c))
            btn.grid(row=0, column=i, padx=10)
            self.category_buttons.append(btn)






        
        # Barra di ricerca
        search_frame = tk.Frame(self.root, bg='#0d0d12')
        search_frame.pack(pady=(0, 20))
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, font=("Arial", 12), 
                               width=30, bg='#21212b', fg="white", insertbackground="black")
        search_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        search_btn = tk.Button(search_frame, text="Cerca", font=("Arial", 10, "bold"),
                              bg='#00aaff', fg="black", relief="flat",
                              command=self.search_auctions)
        search_btn.pack(side=tk.LEFT)

        # pulsanti per aggiungere NFT e creare aste (top frame)
        top_frame = tk.Frame(self.root) # creo un frame per i bottoni in alto
        top_frame.pack(side="top", fill="x", pady=10)

        self.btn_add_nft = tk.Button(top_frame, text="Add NFT", font=("Arial", 10, "bold"), command=pop_up.popup_create_nft) # aggiungi NFT alla tua collezione
        self.btn_add_nft.pack(side="left", padx=10) # posiziono il bottone a sinistra

        self.btn_add_auction = tk.Button(top_frame, text="Add auction", font=("Arial", 10, "bold"), command=pop_up.popup_create_auction) # crea un'asta
        self.btn_add_auction.pack(side="right", padx=10) # posiziono il bottone a destra
        
        # Canvas per le aste con scrollbar
        canvas_frame = tk.Frame(self.root, bg="#e2d00a")
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        canvas = tk.Canvas(canvas_frame, bg="#0d0d12", highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="right", fill="y")

        # frame scrollabile dentro il canvas
        self.scrollable_frame = tk.Frame(canvas, bg='#0d0d12')

        # creo finestra dentro il canvas
        window = canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        # aggiorna lo scrollregion quando cambia la dimensione del contenuto
        def on_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
            # forza lo scrollable_frame ad avere la stessa larghezza del canvas
            canvas.itemconfig(window, width=canvas.winfo_width())

        self.scrollable_frame.bind("<Configure>", on_configure)

        # collega la scrollbar al canvas
        canvas.configure(yscrollcommand=scrollbar.set)

        
        # Mostra tutti gli NFT inizialmente
        self.show_auctions("Tutti")
        
        # Pulsanti per vedere la cronologia delle aste e i propri NFT (bottom frame)    
        bottom_frame = tk.Frame(self.root)  # creo un frame per i bottoni in basso
        bottom_frame.pack(side="bottom", fill="x", pady=30)

        self.btn_my_nfts = tk.Button(
            bottom_frame,
            text="My NFT",
            font=("Arial", 10, "bold"),
            command=pop_up.show_my_nfts
        )
        self.btn_my_nfts.pack(pady=5)  # centrato di default dentro al frame

        # Footer
        footer_frame = tk.Frame(self.root, bg='#0d0d12')
        footer_frame.pack(pady=20)
        
        footer_label = tk.Label(footer_frame, text="© 2025 Etheria - Tutti i diritti riservati", 
                               font=("Arial", 9), fg="#666672", bg='#0d0d12')
        footer_label.pack()
    
    def show_auctions(self, category, search_text=""):
        # Pulisci il frame
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        # Mostra le aste in base alla categoria e al testo di ricerca
        nfts_to_show = []
        auctions_details = []
        category = self.current_category
        search_text = self.current_search_text

        # Chiamo le funzioni per recuperare gli indirizzi delle aste per poi poter ottenere il tokenId degli nft e mostrare le aste corrette
        try:
            auctions_details = all_auctions.get_all_auctions_details()

        except Exception as e:
            print(str(e))
        
        try:
            nfts_to_show = nft_details.get_nft_details(auctions_details)
            filtered_nfts = []
            for nft in nfts_to_show:
                if category != "Tutti" and nft["category"] != category:
                    continue
                if search_text.lower() not in nft["name"].lower():
                    continue
                filtered_nfts.append(nft)

            nfts_to_show = filtered_nfts

        except Exception as e:
            print(str(e))
        
        # print("Dettagli aste: ", auctions_details)
        # print("Dettagli nft: ", nfts_to_show)
        
        # Organizza gli NFT in una griglia
        for i, nft in enumerate(nfts_to_show):
            row = i // 5
            col = i % 5
            bg_color = (
                "#FF8400" if nfts_to_show[i]["category"] == "Videogiochi"
                else "#02DFFC" if nfts_to_show[i]["category"] == "Musica"
                else "#08FF42" if nfts_to_show[i]["category"] == "Arte"
                else "#ffffff"
            )

            
            
            nft_frame = tk.Frame(self.scrollable_frame, bg=bg_color, padx=15, pady=15, 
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

        # 🔄 Richiama la funzione ogni 5000ms (5 secondi)
        self.root.after(5000, lambda: self.show_auctions(category, search_text))
    
    def filter_auctions(self, category):
        self.current_category = category
        self.current_search_text = self.search_var.get()
        self.show_auctions(self.current_category, self.current_search_text)

        # Aggiorna lo stile dei pulsanti
        for btn in self.category_buttons:
            if btn["text"] == category:
                btn.configure(bg='#00aaff', fg='black')
            else:
                btn.configure(bg='#21212b', fg='black')
    
    def search_auctions(self):
        current_category = "Tutti"
        for btn in self.category_buttons:
            if btn.cget("bg") == '#00aaff':
                current_category = btn.cget("text")
                break
                
        self.current_search_text = self.search_var.get()
        self.show_auctions(current_category, self.search_var.get())
    

if __name__ == "__main__":
    root = tk.Tk()
    app = NFTMarketplace(root)
    root.mainloop()