students = {
    1: {"name": "Ravi", "marks": 85},
    2: {"name": "Durga", "marks": 90},
    3: {"name": "Sita", "marks": 80}
}

for roll, details in students.items():
    print("Name:", details["name"])
    print("Marks:", details["marks"])
