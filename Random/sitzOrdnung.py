def sitzPlanErzeugen ():
    col = 5
    row = 4
    liste = []

    for _ in range(row):
        innere_liste = []
        for _ in range(col):
            innere_liste.append("-")
        liste.append(innere_liste)
    return liste

sitzPlan = sitzPlanErzeugen()

def sitzPlanÄndern (name, col, row, sitzPlan):
    sitzPlan[col][row] = name
    return sitzPlan

def sitzPlanAnzeigen(sitzPlan):
    for i in range(len(sitzPlan)):
        print(f"{i+1}. Reihe: {sitzPlan[i]}")

sitzPlanÄndern("John", 0, 0, sitzPlan)
sitzPlanÄndern("Kurosava", 3, 1, sitzPlan)
sitzPlanÄndern("Daniel",2, 2, sitzPlan)
sitzPlanÄndern("Mike", 1, 1, sitzPlan)

def nachbarnFinden(name, sitzPlan):
    schülerGefunden = False
    for row in range(len(sitzPlan)):
        for col in range(len(sitzPlan[row])):
            if sitzPlan[row][col] == name:
                if col - 1 >= 0:
                    nachbarnLeft = sitzPlan[row][col - 1]
                else:
                    nachbarnLeft = "Linke Wand"
                
                if col + 1 < len(sitzPlan[row]):
                    nachbarnRight = sitzPlan[row][col + 1]
                else:
                    nachbarnRight = "Rechte Wand"
                print(f"{name} sitzt zwischen {nachbarnLeft} (l) und {nachbarnRight} (r)")
                schülerGefunden = True
    if not schülerGefunden:
        print(f"Kein Schüler mit dem Namen {name} gefunden")
                
sitzPlanÄndern("Michael", 0, 1, sitzPlan)
sitzPlanÄndern("Julia", 0, 4, sitzPlan)
sitzPlanAnzeigen(sitzPlan)

nachbarnFinden("John", sitzPlan)
nachbarnFinden("Mike", sitzPlan)
nachbarnFinden("Kurosava", sitzPlan)
nachbarnFinden("Julia", sitzPlan)
nachbarnFinden("Joe", sitzPlan)

sitzPlanAnzeigen(sitzPlan)



