import tkinter as tk
from tkinter import messagebox

def bmi_berechnen():
    gewicht = float(entry_gewicht.get())
    groesse = float(entry_groesse.get())
    geschlecht = var_geschlecht.get()
    
    bmi = gewicht / (groesse * groesse)
    
    bewertung = ""
    if geschlecht == "w":
        if bmi < 19:
            bewertung = "Untergewicht"
        elif 19 <= bmi <= 24:
            bewertung = "Normalgewicht"
        else:
            bewertung = "Übergewicht"
    else: # männlich
        if bmi < 20:
            bewertung = "Untergewicht"
        elif 20 <= bmi <= 25:
            bewertung = "Normalgewicht"
        else:
            bewertung = "Übergewicht"
    
    label_ergebnis.config(text=f"BMI: {bmi:.0f}\nKategorie: {bewertung}\n")
    formel.config(text=f"Formel: {gewicht} / ({groesse} * {groesse}) = {bmi:.0f}")

# Hauptfenster
root = tk.Tk()
root.title("BMI-Rechner")
root.geometry("300x350")

# Widgets
tk.Label(root, text="Gewicht (kg):").pack(pady=5)
entry_gewicht = tk.Entry(root)
entry_gewicht.pack()

tk.Label(root, text="Größe (m, z.B. 1.75):").pack(pady=5)
entry_groesse = tk.Entry(root)
entry_groesse.pack()

tk.Label(root, text="Geschlecht:").pack(pady=5)
var_geschlecht = tk.StringVar(value="m")
tk.Radiobutton(root, text="Männlich", variable=var_geschlecht, value="m").pack()
tk.Radiobutton(root, text="Weiblich", variable=var_geschlecht, value="w").pack()

tk.Button(root, text="Berechnen", command=bmi_berechnen, bg="blue", fg="white").pack(pady=20)

label_ergebnis = tk.Label(root, text="", font=("Arial", 12, "bold"))
formel = tk.Label(root, text="", font=("Arial", 8, "bold"))
label_ergebnis.pack()
formel.pack()

root.mainloop()

