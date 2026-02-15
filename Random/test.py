""" import pyttsx3
engine = pyttsx3.init()
engine.say("Hello, Valera Petrovich!")
engine.runAndWait() """

""" list = [1, 2, 3, 4, 5]
result = list.pop(0)
print(result)
print(list)
 """
""" for i in range (1, 11):
    row = ""
    for j in range (1,11):
        row += str(i*j) + "\t"
    print(row) """

fakeDist = dict(
    jobs=["Farmer", "Aeroguy", "Singer"]
)

print(f"The jobs are: {", ".join(fakeDist["jobs"])}")

person = {
 "age": 25,
 "name": "John"
}
person.update({"name":"David","job":"Student"})
print(person)