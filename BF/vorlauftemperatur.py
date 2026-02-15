def zeitfensterBestimmen (aktuelleZeit, startAbsenk = 0, endeAbsenk = 7):
    if aktuelleZeit >= startAbsenk and aktuelleZeit <= endeAbsenk: return 3
    else: return 0

def vorlaufTempBerechnen (außenTemp ,maxTemp, aktuelleZeit, temp_by_10 = 36, temp_by_0 = 45):
    if außenTemp >= maxTemp: print ("Vorlaufstemperatur ist auf 5 gesetzt"); return 5

    x = (temp_by_10-temp_by_0)/(10-0)
    vorlaufTemp = außenTemp*x + temp_by_0

    vorlaufTemp -= zeitfensterBestimmen(aktuelleZeit)

    print(f"Vorlauftemperatur ist auf {vorlaufTemp} gesetzt")
    return vorlaufTemp

vorlaufTempBerechnen(15, 20, 0)



