def verschlüsseln():
    word = input("Verschlüsseln: ")
    output = ""
    for char in word:
        if char.isupper():
            if (ord(char) + 3 > 90):
                x = ord(char) - 26 + 3
                output = output + chr(x)
            else:
                x = ord(char) + 3
                output = output + chr(x)
        elif char.islower():
            if (ord(char) + 3 > 122):
                x = ord(char) - 26 + 3
                output = output + chr(x)
            else:
                x = ord(char) + 3
                output = output + chr(x)
    print("Verschlüsseltes Wort: "+ output)            
    
def entschlüsseln():
    word = input("Entschlüsseln: ")
    output = ""
    for char in word:
        if char.isupper():
            if (ord(char) - 3 < 65):
                x = ord(char) + 26 - 3
                output = output + chr(x)
            else:
                x = ord(char) - 3
                output = output + chr(x)
        elif char.islower():
            if (ord(char) - 3 < 97):
                x = ord(char) + 26 - 3
                output = output + chr(x)
            else:
                x = ord(char) - 3
                output = output + chr(x)
    print("Entschlüsseltes Wort: "+ output)       
                
verschlüsseln()
print("######")      
entschlüsseln()