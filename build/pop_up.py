import tkinter as tk
import nft_prod as nft_prod
import config, burn
import check_auction_creation as check
from tkinter import messagebox


def popup_create_nft():
    win = tk.Toplevel()
    win.title("Crea NFT")

    tk.Label(win, text="Scegli il tipo di NFT:").pack(pady=5)

    def open_form(nft_type):
        for widget in win.winfo_children():
            widget.destroy()

        tk.Label(win, text=f"Creazione {nft_type} NFT").pack(pady=5)
        entries = {}
        errore = ""

        if nft_type == "Game":
            errore = "\"Livello\""
            tk.Label(win, text="Nome:").pack()
            entries["name"] = tk.Entry(win); entries["name"].pack()
            tk.Label(win, text="Livello:").pack()
            entries["level"] = tk.Entry(win); entries["level"].pack()
            tk.Label(win, text="Rarità:").pack()
            entries["rarity"] = tk.Entry(win); entries["rarity"].pack()
            tk.Label(win, text="Emoji:").pack()
            entries["emoji"] = tk.Entry(win); entries["emoji"].pack()

        elif nft_type == "Art":
            errore = "\"Anno creazione\""
            tk.Label(win, text="Titolo:").pack()
            entries["name"] = tk.Entry(win); entries["name"].pack()
            tk.Label(win, text="Anno creazione:").pack()
            entries["year"] = tk.Entry(win); entries["year"].pack()
            tk.Label(win, text="Artista:").pack()
            entries["artist"] = tk.Entry(win); entries["artist"].pack()
            tk.Label(win, text="Emoji:").pack()
            entries["emoji"] = tk.Entry(win); entries["emoji"].pack()

        elif nft_type == "Music":
            errore = "\"Durata\""
            tk.Label(win, text="Titolo:").pack()
            entries["name"] = tk.Entry(win); entries["name"].pack()
            tk.Label(win, text="Artista:").pack()
            entries["artist"] = tk.Entry(win); entries["artist"].pack()
            tk.Label(win, text="Durata (sec):").pack()
            entries["duration"] = tk.Entry(win); entries["duration"].pack()
            tk.Label(win, text="Emoji:").pack()
            entries["emoji"] = tk.Entry(win); entries["emoji"].pack()

        def submit():
            data = {k: v.get() for k, v in entries.items()}
            try:
                if nft_type == "Game":
                    nft_prod.create_game_nft(config.wallet, data["name"], int(data["level"]), data["rarity"], data["emoji"])
                elif nft_type == "Art":
                    nft_prod.create_art_nft(config.wallet, data["name"], int(data["year"]), data["artist"], data["emoji"])
                elif nft_type == "Music":
                    nft_prod.create_music_nft(config.wallet, data["name"], data["artist"], int(data["duration"]), data["emoji"])
            
                success_label = tk.Label(win, text="✅ Token creato con successo!", fg="green")
                success_label.pack()
                win.after(2000, win.destroy)
        
            except Exception as e:
                # Mostro messaggio di errore
                error_label = tk.Label(win, text=f"❌ Errore, inserisci un intero nel campo {errore}", fg="red")
                error_label.pack()

        tk.Button(win, text="Crea", command=submit).pack(pady=5)

    # i 3 pulsanti
    tk.Button(win, text="🎮 Game NFT", width=20, command=lambda: open_form("Game")).pack(pady=3)
    tk.Button(win, text="🎨 Art NFT", width=20, command=lambda: open_form("Art")).pack(pady=3)
    tk.Button(win, text="🎵 Music NFT", width=20, command=lambda: open_form("Music")).pack(pady=3)

def show_my_nfts():

    nft_collections = [
        ("Game", config.games_nft_contract),
        ("Music", config.music_nft_contract),
        ("Art", config.art_nft_contract)
    ]

    popup = tk.Toplevel()
    popup.title("I miei NFT")
    popup.geometry("300x600")

    # Bottone Chiudi in alto a sinistra
    # close_btn = tk.Button(popup, text="Chiudi", command=popup.destroy)
    # close_btn.grid(row=0, column=0, sticky="nw", padx=10, pady=10)

    # Frame con scrollbar
    canvas = tk.Canvas(popup)
    scrollbar = tk.Scrollbar(popup, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas)

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    has_nfts = False

    for tipo, contract in nft_collections:
        try:
            owner_tokens = contract.functions.tokensOf(config.wallet).call()
            print(f"{tipo} NFT posseduti:", owner_tokens)
        except Exception as e:
            print(f"Errore nel leggere {tipo}: {e}")
            owner_tokens = []

        for token_id in owner_tokens:
            has_nfts = True
            block = tk.Frame(scroll_frame, relief="raised", borderwidth=2, padx=10, pady=10)
            block.pack(padx=10, pady=5, fill="x")

            # --- Info NFT ---
            try:
                name = contract.functions.names(token_id).call()
            except:
                name = "N/A"
            try:
                emoji = contract.functions.emojis(token_id).call()
            except:
                emoji = "N/A"
            try:
                level = contract.functions.levels(token_id).call()
            except:
                level = None
            try:
                rarity = contract.functions.rarities(token_id).call()
            except:
                rarity = None
            try:
                year = contract.functions.creationYears(token_id).call()
            except:
                year = None
            try:
                artist = contract.functions.artists(token_id).call()
            except:
                artist = None
            try:
                duration = contract.functions.durations(token_id).call()
            except:
                duration = None

            tk.Label(block, text=f"{tipo} NFT ID: {token_id}").pack(anchor="w")
            tk.Label(block, text=f"Nome: {name}").pack(anchor="w")
            tk.Label(block, text=f"Emoji: {emoji}").pack(anchor="w")
            if level is not None:
                tk.Label(block, text=f"Livello: {level}").pack(anchor="w")
            if rarity is not None:
                tk.Label(block, text=f"Rarità: {rarity}").pack(anchor="w")
            if year is not None:
                tk.Label(block, text=f"Anno: {year}").pack(anchor="w")
            if artist is not None:
                tk.Label(block, text=f"Artista: {artist}").pack(anchor="w")
            if duration is not None:
                tk.Label(block, text=f"Durata: {duration} sec").pack(anchor="w")

            # 🔥 Bottone Burn
            burn_btn = tk.Button(
                block,
                text="🔥 Burn",
                fg="red",
                command=lambda c=contract, t=token_id, b=block: burn.burn_nft(c, t, b)
            )
            burn_btn.pack(anchor="e", pady=5)

    if not has_nfts:
        tk.Label(scroll_frame, text="Non possiedi ancora NFT 😢").pack(padx=20, pady=20)


def popup_create_auction():
    nft_type = None
    step1_win = tk.Toplevel()
    step1_win.title("Crea Asta - 1/2")

    tk.Label(step1_win, text="Inserisci informazioni dell'asta").pack(pady=10)

    tk.Label(step1_win, text="Prezzo iniziale (ETH)").pack()
    starting_price_entry = tk.Entry(step1_win)
    starting_price_entry.pack(pady=5)

    tk.Label(step1_win, text="Durata (secondi)").pack()
    duration_entry = tk.Entry(step1_win)
    duration_entry.pack(pady=5)

    def go_to_step2():
        try:
            starting_price = float(starting_price_entry.get())
            duration = int(duration_entry.get())
            if starting_price <= 0 or duration < 60:
                raise ValueError
        except ValueError:
            if duration < 60:
                messagebox.showerror("Errore", "La durata deve essere almeno 60 secondi")
            else:
                messagebox.showerror("Errore", "Inserisci valori validi per prezzo e durata")
            return

        step1_win.destroy()

        # Step 2 - Selezione NFT
        step2_win = tk.Toplevel()
        step2_win.title("Crea Asta - 2/2")
        tk.Label(step2_win, text="Seleziona l'NFT da mettere all'asta").pack(pady=10)

        selected = tk.StringVar()
        nft_collections = [
            ("Game", config.games_nft_contract),
            ("Music", config.music_nft_contract),
            ("Art", config.art_nft_contract),
        ]

        has_nfts = False

        for tipo, contract in nft_collections:
            try:
                owner_tokens = contract.functions.tokensOf(config.wallet).call()
                print(f"{tipo} NFT posseduti:", owner_tokens)
            except Exception as e:
                print(f"Errore nel leggere {tipo}: {e}")
                owner_tokens = []

            for token_id in owner_tokens:
                has_nfts = True

                # --- Info NFT ---
                try:
                    name = contract.functions.names(token_id).call()
                except:
                    name = "N/A"
                try:
                    emoji = contract.functions.emojis(token_id).call()
                except:
                    emoji = "N/A"

                # mostra lista NFT come radiobutton
                
                unique_value = f"{tipo}_{token_id}"
                tk.Radiobutton(
                    step2_win,
                    text=f"{emoji} {name} (ID: {token_id})",
                    variable=selected,
                    value=unique_value
                ).pack(anchor="w", padx=20, pady=2)

        # se non ci sono NFT disponibili
        if not has_nfts:
            tk.Label(step2_win, text="Non possiedi NFT da mettere all'asta 😢").pack(pady=20)
            tk.Button(step2_win, text="Chiudi", command=step2_win.destroy).pack(pady=10)
            return

      

        # conferma asta
        def confirm_auction():
            selected_value = selected.get()
            if not selected_value:
                messagebox.showerror("Errore", "Seleziona un NFT")
                return

            nft_type, nft_id = selected_value.split("_")
            nft_id = int(nft_id)

            # TODO: chiamata Web3 -> AuctionManager.createAuction(...)
            try:
                print(f"Creazione dell' asta: con \nNFT ID: {nft_id}\nPrezzo: {starting_price} ETH\nDurata {duration}s")
                check.auction_creation(starting_price, duration, nft_type, nft_id)
                messagebox.showinfo("Successo", f"Asta creata per NFT ID {nft_id}!")
            except Exception as e:
                messagebox.showerror("Errore", f"Errore nella creazione dell'asta: \n{e}")
            step2_win.destroy() # FORSE DA METTERE FUORI DAL TRY

        tk.Button(step2_win, text="Conferma asta", command=confirm_auction).pack(pady=10)
        tk.Button(step2_win, text="Annulla", command=step2_win.destroy).pack(pady=5)
    
    tk.Button(step1_win, text="Avanti", command=go_to_step2).pack(pady=10)
    tk.Button(step1_win, text="Annulla", command=step1_win.destroy).pack(pady=5)



