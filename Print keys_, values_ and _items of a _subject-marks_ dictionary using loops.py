subjects = {
    "Python": 90,
    "Java": 85,
    "HTML": 80
}

print("Keys:")
for key in subjects:
    print(key)

print("Values:")
for value in subjects.values():
    print(value)

print("Items:")
for key, value in subjects.items():
    print(key, value)
