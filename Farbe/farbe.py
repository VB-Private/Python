def bestimme_farbe():
    versicherung = input("Versicherungsart: ")
    arzneimmittel = input("Arzneimmittel: ")

    if arzneimmittel == "Betäubungsmittel":
        print("gelb")
        return

    if versicherung == "gesetzlich":
        if arzneimmittel == "verschreibungspflichtig":   
            print("rosa")
        else:
            print("grün")
    else:
        print("blau")

bestimme_farbe()
