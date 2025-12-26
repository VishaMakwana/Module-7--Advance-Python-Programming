# Write Python programs to demonstrate different types of inheritance (single, multiple,
# multilevel, etc.).

# Single Inheritance
class A:
    def displayA(self):
        print("This is class A")

class B(A):
    def displayB(self):
        print("This is class B")

obj = B()
obj.displayA()
obj.displayB()

# Multilevel Inheritance
class A:
    def methodA(self):
        print("Method A")

class B:
    def methodB(self):
        print("Method B")

class C(A, B):
    def methodC(self):
        print("Method C")

obj = C()
obj.methodA()
obj.methodB()
obj.methodC()

# Multilevel Inheritance
class A:
    def showA(self):
        print("Class A")

class B(A):
    def showB(self):
        print("Class B")

class C(B):
    def showC(self):
        print("Class C")

obj = C()
obj.showA()
obj.showB()
obj.showC()


