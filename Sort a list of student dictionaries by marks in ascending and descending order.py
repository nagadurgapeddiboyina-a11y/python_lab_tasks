students = [
    {"name": "Ravi", "marks": 75},
    {"name": "Durga", "marks": 90},
    {"name": "Sita", "marks": 80}
]

asc = sorted(students, key=lambda x: x["marks"])
desc = sorted(students, key=lambda x: x["marks"], reverse=True)

print("Ascending:", asc)
print("Descending:", desc)
