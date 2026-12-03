# Multiple Inheritance
class Father:
    def show1(self):
        print("Father Class")

class Mother:
    def show2(self):
        print("Mother Class")

class Child(Father, Mother):
    def show3(self):
        print("Child Class")

obj = Child()
obj.show1()
obj.show2()
obj.show3()

# Multilevel Inheritance
class A:
    def display(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")

class C(B):
    def print1(self):
        print("Class C")

obj1 = C()
obj1.display()
obj1.show()
obj1.print1()
