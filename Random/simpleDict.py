oxfordDict = {
    "serendipity": "The occurrence of events by chance in a happy or beneficial way.",
    "ephemeral": "Lasting for a very short time.",
    "eloquent": "Fluent or persuasive in speaking or writing.",
    "ambiguous": "Open to more than one interpretation; not having one obvious meaning.",
    "resilient": "Able to withstand or recover quickly from difficult conditions.",
    "meticulous": "Showing great attention to detail; very careful and precise.",
    "inevitable": "Certain to happen; unavoidable.",
    "candid": "Truthful and straightforward; frank.",
    "innovate": "Make changes in something established, especially by introducing new methods.",
    "vivid": "Producing powerful feelings or strong, clear images in the mind."
}



""" input = input().lower()

def dictionaryCheck (input):
    doesExist = oxfordDict.get(input)
    if doesExist:
        print(f"Meaning of word {input} is: {oxfordDict[input]}")
    else: print("Word not found!")

dictionaryCheck(input)  """

""" unorderedDict = {
    "word1": "blue",
    "word2": "red",
    "word3": "green",
    "word4": "blue",     # duplicate value
    "word5": "yellow",
    "word6": "red",      # duplicate value
    "word7": "purple",
    "word8": "green",    # duplicate value
    "word9": "black",
    "word10": "white"
}

newDict = {

}

for k,v in unorderedDict.items():
    if v not in newDict.values():
        newDict[k] = v


print(newDict) """
    


input = input()

input = input.split(" ")
print(input)
distCount = {

}

for word in input:
    if word not in distCount:
        distCount[word] = 1
    else: distCount[word] = distCount[word]+1


print(distCount) 

""" input = input()

input = "".join(input.lower())
print(input)
distCount = {

}

for char in input:
    if not char.isalpha():
        continue
    if char not in distCount:
        distCount[char] = 1
    else: distCount[char] = distCount[char]+1

for k,v in distCount.items():
    print(f"'{k}' => {v}") """

    