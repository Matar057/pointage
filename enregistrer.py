# Utilisation des modules
import tkinter as tk
import sqlite3
import qrcode
from tkinter import messagebox
from PIL import Image, ImageTk
from datetime import datetime  

# Base de données et création de la table
conn = sqlite3.connect("Agent.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS agents(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        prenom TEXT,
        sexe TEXT,
        fonction TEXT,
        date_naissance TEXT,
        date_pointage TEXT 
    )
""")
conn.commit()

# Ajoute ici
try:
    cursor.execute("ALTER TABLE agents ADD COLUMN date_pointage TEXT")
    conn.commit()
except:
    pass 

# Fonction d'enregistrement
def enregistrer_agent():
    nom = entry_nom.get().strip()
    prenom = entry_prenom.get().strip()
    sexe = entry_sexe.get().strip()
    fonction = entry_fonction.get().strip()
    date_naissance = entry_date_naissance.get().strip()

    date_pointage = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    if nom and prenom and sexe and fonction and date_naissance:
        # Enregistrer dans la base
        cursor.execute("""
            INSERT INTO agents(nom, prenom, sexe, fonction, date_naissance, date_pointage)
            VALUES(?,?,?,?,?,?)
        """, (nom, prenom, sexe, fonction, date_naissance, date_pointage))
        conn.commit()
        agent_id = cursor.lastrowid

        # Préparer les données du QR code
        qr_data = f"ID: {agent_id}\nNom: {nom}\nPrénom: {prenom}\nSexe: {sexe}\nFonction: {fonction}\nDate de naissance: {date_naissance}\nPointage: {date_pointage}"

        # Générer le QR code
        qr = qrcode.make(qr_data)
        qr_filename = f"{agent_id}_{nom}_{prenom}_QR.png"
        qr.save(qr_filename)

        # Afficher un message de succès
        messagebox.showinfo("Succès", f"L'agent est enregistré !\nPointage : {date_pointage}\nQR code : {qr_filename}")

        # Effacer les champs
        entry_nom.delete(0, tk.END)
        entry_prenom.delete(0, tk.END)
        entry_sexe.delete(0, tk.END)
        entry_fonction.delete(0, tk.END)
        entry_date_naissance.delete(0, tk.END)

        # Afficher le QR code dans la fenêtre
        img_qr = Image.open(qr_filename)
        img_qr = img_qr.resize((150, 150))
        img_qr_tk = ImageTk.PhotoImage(img_qr)
        qr_label.configure(image=img_qr_tk)
        qr_label.image = img_qr_tk 
    else:
        messagebox.showerror("Erreur", "Veuillez remplir tous les champs !")

# L'interface graphique
fenetre = tk.Tk()
fenetre.title("Enregistrement de l'agent")
fenetre.geometry("600x350")

titre = tk.Label(fenetre, text="Formulaire d'enregistrement des agents", font=("Arial", 14, "bold"), fg="black")
titre.grid(row=0, column=1, pady=10)

# Couleurs
BG = "#fafafa"
LABEL = "#1f3b4d"
ENTRY_BG = "#e6e6e6"
BTN_OK = "#00bcd4"
BTN_QUIT = "#c0392b"
TXT = "#ffffff"
fenetre.configure(bg=BG)

# Fonts et largeur
label_font = ("Arial", 10, "bold")
entry_font = ("Arial", 10)
entry_width = 25
btn_width = 25
btn_quit_width = 15

# Labels + champs
tk.Label(fenetre, text="Nom", bg=BG, fg=LABEL, font=label_font, anchor='e').grid(row=2, column=0, pady=5, sticky='e')
entry_nom = tk.Entry(fenetre, bg=ENTRY_BG, font=entry_font, width=entry_width)
entry_nom.grid(row=2, column=1, pady=5, sticky='w')

tk.Label(fenetre, text="Prénom", bg=BG, fg=LABEL, font=label_font, anchor='e').grid(row=3, column=0, pady=5, sticky='e')
entry_prenom = tk.Entry(fenetre, bg=ENTRY_BG, font=entry_font, width=entry_width)
entry_prenom.grid(row=3, column=1, pady=5, sticky='w')

tk.Label(fenetre, text="Sexe", bg=BG, fg=LABEL, font=label_font, anchor='e').grid(row=4, column=0, pady=5, sticky='e')
entry_sexe = tk.Entry(fenetre, bg=ENTRY_BG, font=entry_font, width=entry_width)
entry_sexe.grid(row=4, column=1, pady=5, sticky='w')

tk.Label(fenetre, text="Fonction", bg=BG, fg=LABEL, font=label_font, anchor='e').grid(row=5, column=0, pady=5, sticky='e')
entry_fonction = tk.Entry(fenetre, bg=ENTRY_BG, font=entry_font, width=entry_width)
entry_fonction.grid(row=5, column=1, pady=5, sticky='w')

tk.Label(fenetre, text="Date de naissance", bg=BG, fg=LABEL, font=label_font, anchor='e').grid(row=6, column=0, pady=5, sticky='e')
entry_date_naissance = tk.Entry(fenetre, bg=ENTRY_BG, font=entry_font, width=entry_width)
entry_date_naissance.grid(row=6, column=1, pady=5, sticky='w')

# Boutons
btn_Enregistrement = tk.Button(
    fenetre,
    text="Enregistrer + QR CODE",
    bg=BTN_OK,
    fg=TXT,
    width=btn_width,
    font=("Arial", 10, "bold"),
    command=enregistrer_agent
)
btn_Enregistrement.grid(row=7, column=1, pady=10, sticky='w')

btn_Quitter = tk.Button(
    fenetre,
    text="Quitter",
    bg=BTN_QUIT,
    fg=TXT,
    width=btn_quit_width,
    font=("Arial", 10, "bold"),
    command=fenetre.destroy
)
btn_Quitter.grid(row=8, column=1, pady=5, sticky='w')

# Label vide pour le QR code
qr_label = tk.Label(fenetre, bg=BG)
qr_label.grid(row=2, column=2, rowspan=5, padx=10, pady=5)

fenetre.mainloop()
