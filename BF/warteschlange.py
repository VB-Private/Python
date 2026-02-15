schlange = 0
essen_pro_minute = 5
start_schueler = 15

for minute in range(20):
    neu_ankommend = start_schueler - minute
    
    if neu_ankommend < 0:
        neu_ankommend = 0
        
    schlange += neu_ankommend
    
    schlange -= essen_pro_minute
    
    if schlange < 0:
        schlange = 0
        
    print(f"Minute {minute + 1}: {neu_ankommend} neue Schüler, Schlange: {schlange}")

print(f"\nNach 20 Minuten stehen noch {schlange} Schüler in der Schlange.")