stadt_liste = ["Berlin", "Hamburg", "München"]
print(f"ID vor Änderung: {id(stadt_liste)}")

# Liste verändern
stadt_liste.append("Köln")
print(f"ID nach append:  {id(stadt_liste)}")

stadt_liste.remove("Hamburg")
print(f"ID nach remove:  {id(stadt_liste)}")

stadt_liste[0] = "Frankfurt"
print(f"ID nach Index-Zugriff: {id(stadt_liste)}")

print(f"############################")

zahl = [10]
print(f"ID vor Änderung: {id(zahl)}")

# Wert "verändern"
zahl.append(20)
print(f"ID nach Änderung: {id(zahl)}")

# Originalwert nochmal zuweisen
zahl.remove(10)
print(f"ID nach Rückkehr zu 10: {id(zahl)}")


