from web3 import Web3
from tkinter import messagebox
import tkinter as tk
from PIL import Image, ImageTk
from dashboard import NFTMarketplace
import json, config

st_color = "#74030e"
nd_color = "#ffd900"
bg_color = "#2c2c2c"

accounts = "./20_accounts.json"

# Connetti al nodo Hardhat
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

print("Connesso a Hardhat:", w3.is_connected())

# Mostra il primo account
if w3.is_connected():
    wallets = w3.eth.accounts
    print("Account disponibili!")
else:
    print("Errore: impossibile connettersi a Hardhat")
    #hardhat_process.terminate()
    exit()

# funzione debug: stampa il wallet scelto
def select_wallet():
    config.wallet = selected_var.get()
    messagebox.showinfo("Wallet Connesso", f"Hai scelto:\n{config.wallet}")
    print("Wallet selezionato:", config.wallet)
    config.p_key = get_private_key(config.wallet)
    print("Private Key:", config.p_key)

    root.destroy()
    root2 = tk.Tk()
    app = NFTMarketplace(root2, config.wallet)
    root2.mainloop()

def get_private_key(wallet):
    with open(accounts, "r") as f:
        data = json.load(f)
        for acc in data:
            if acc["address"].lower() == config.wallet.lower():
                return acc["privateKey"]
    return None

root = tk.Tk()
root.geometry("1000x900")
root.configure(bg=st_color)
root.title("Etheria")

# Carica l'immagine
logo_image = Image.open("build/assets/etheria.png")
logo_image = logo_image.resize((400, 200))  # ridimensiona se serve
logo = ImageTk.PhotoImage(logo_image)

# Crea un Label con l'immagine
logo_label = tk.Label(root, image=logo, bg=st_color)
logo_label.pack(pady=20)


# Frame centrale
center_frame = tk.Frame(root, bg=st_color)
center_frame.place(relx=0.5, rely=0.5, anchor="center")  # CENTRA AL CENTRO DELLO SCHERMO

# Widget dentro il frame
tk.Label(center_frame, text="Scegli un wallet come account:",
         bg=st_color, fg="black", font=("Arial", 22, "bold")).pack(pady=10)

selected_var = tk.StringVar(root)
selected_var.set(wallets[0])

wallet_menu = tk.OptionMenu(center_frame, selected_var, *wallets)
wallet_menu.config(bg="#333333", fg="white", font=("Arial", 18))
wallet_menu.pack(pady=5)

btn = tk.Button(center_frame, text="Connetti", command=select_wallet,
                bg="#555555", fg="black", font=("Arial", 19, "bold"))
btn.pack(pady=10)

root.mainloop()

# Termina Hardhat Node quando chiudi la GUI
#hardhat_process.terminate()