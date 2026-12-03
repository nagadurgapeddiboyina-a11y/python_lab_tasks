class Student:
    def __init__(self):
        self.__age = 18

    def get_age(self):
        return self.__age

    def set_age(self, age):
        self.__age = age

s1 = Student()

print("Old Age:", s1.get_age())

s1.set_age(19)

print("New Age:", s1.get_age())
