class Student:
    age= 2
    def __init__(self, age, name):
        self.age = age
        self.name = name
    name = "John"


newStudent = Student(4, "Mark")
# print(newStudent.age, newStudent.name)

class Car:
    def __init__(self, model="BMW", year=2024):
        self.model = model
        self.year = year

    def changeModel(self, model):
        self.model = model

myBMW = Car()
print(myBMW.model)
myBMW.changeModel("Mercedes")
print(myBMW.model)

class Person: 
    def __init__(self, name, age) -> None:
        self.name = name
        self.age = age


    def greet(self):
        print(f"Hi there {self.name}!")


nico = Person("Nico", 23)
nico.greet()