stadt_liste = ["Berlin", 3644826, 891.68]
del stadt_liste[1]

print(stadt_liste[0])

stadt_liste = ["Frankfurt","Oberhausen", "Munchen"]*2
print(stadt_liste) #verdoppelte Liste


liste = [0]*2
print(liste) #gefüllt mit Nullen

stadt_liste.append("Deutschland")
print(stadt_liste) 

stadt_liste.extend(liste)
print(stadt_liste) 

stadt_liste.remove("Frankfurt")
print(stadt_liste) 

#b)
print(id(stadt_liste))

