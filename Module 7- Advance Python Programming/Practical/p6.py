# Write a Python program to create a class and access its properties using an object.

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f"Name: {self.name}, Age: {self.age}")

s1 = Student("Vishal", 21)
s1.show()
