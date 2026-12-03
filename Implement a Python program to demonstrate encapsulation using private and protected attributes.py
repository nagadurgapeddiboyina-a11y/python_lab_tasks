class Student:
    def __init__(self):
        self._age = 18
        self.__name = "Durga"

    def display(self):
        print("Name:", self.__name)
        print("Age:", self._age)

s1 = Student()
s1.display()
