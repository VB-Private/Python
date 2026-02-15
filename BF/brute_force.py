def passwortBewerten(passwort: str) -> int :
    punkte = 0
    if len(passwort) > 8:
        punkte += 1

    groß = 0
    klein = 0
    hat_ziffer = False
    hat_sonderzeichen = False
    for char in passwort:
        if char.isupper():
            groß += 1
        elif char.islower():
            klein += 1
        if char.isdigit():
            hat_ziffer = True

        # isalnum() guckt, ob welche char Sonderzeichnen ist     
        if not char.isalnum():
            hat_sonderzeichen = True

    if hat_ziffer: punkte += 1
    if klein > 0 and groß > 0: punkte += 1
    if hat_sonderzeichen: punkte += 1

    # Set löcht Duplikate
    if len(set(passwort)) > 6:
        punkte += 1


    return punkte


print(passwortBewerten("abc"))
print(passwortBewerten("abcdefghij"))
print(passwortBewerten("ab1122$$!!"))
print(passwortBewerten("aBcd1234$!)"))

