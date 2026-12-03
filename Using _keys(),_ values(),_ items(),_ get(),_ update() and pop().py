student = {"name": "Ravi", "age": 20, "course": "CSE"}

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())
print("Get:", student.get("name"))

student.update({"age": 21})
print("Updated:", student)

student.pop("course")
print("After Pop:", student)
