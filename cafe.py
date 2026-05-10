import tkinter as tk
from tkinter import messagebox

# Prix des boissons
PRIX = {
    "Cappuccino": 0.4,
    "Chocolat": 0.5,
    "Thé": 0.6
}

solde = 0.0  # argent restant

def acheter_boisson():
    global solde

    # Initialisation du solde au premier achat
    if solde == 0.0:
        try:
            solde = float(entry_montant.get())
        except ValueError:
            messagebox.showwarning("Erreur", "Veuillez entrer un montant valide")
            return

    boisson = boisson_var.get()
    prix = PRIX[boisson]

    if solde < prix:
        messagebox.showerror(
            "Solde insuffisant",
            f"Solde restant : {round(solde,2)} €\nPrix : {prix} €"
        )
        return

    # Déduction du prix
    solde = round(solde - prix, 2)

    messagebox.showinfo(
        "Boisson servie",
        f"{boisson} servie 🎉\nSolde restant : {solde} €"
    )

    if solde > 0:
        reponse = messagebox.askyesno(
            "Encore ?",
            "Voulez-vous prendre une autre boisson ?"
        )
        if not reponse:
            messagebox.showinfo("Merci", f"Monnaie rendue : {solde} €")
            solde = 0.0
            entry_montant.delete(0, tk.END)
    else:
        messagebox.showinfo("Fin", "Solde épuisé.\nMerci de votre achat !")
        entry_montant.delete(0, tk.END)

# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Distributeur de Café")
fenetre.geometry("400x350")
fenetre.config(bg="#f2f2f2")

# Titre
tk.Label(
    fenetre,
    text="Distributeur Automatique",
    font=("Arial", 18, "bold"),
    bg="#f2f2f2"
).pack(pady=10)

# Choix boisson
boisson_var = tk.StringVar(value="Cappuccino")

cadre_boisson = tk.LabelFrame(
    fenetre,
    text="Choisissez votre boisson",
    font=("Arial", 12),
    bg="#f2f2f2",
    padx=10,
    pady=10
)
cadre_boisson.pack(pady=10)

for boisson, prix in PRIX.items():
    tk.Radiobutton(
        cadre_boisson,
        text=f"{boisson} - {prix} €",
        variable=boisson_var,
        value=boisson,
        font=("Arial", 11),
        bg="#f2f2f2"
    ).pack(anchor="w")

# Montant
cadre_montant = tk.Frame(fenetre, bg="#f2f2f2")
cadre_montant.pack(pady=15)

tk.Label(
    cadre_montant,
    text="Montant inséré (€) :",
    font=("Arial", 12),
    bg="#f2f2f2"
).pack(side="left")

entry_montant = tk.Entry(cadre_montant, font=("Arial", 12), width=10)
entry_montant.pack(side="left", padx=10)

# Bouton
tk.Button(
    fenetre,
    text="Acheter",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=5,
    command=acheter_boisson
).pack(pady=20)

fenetre.mainloop()
