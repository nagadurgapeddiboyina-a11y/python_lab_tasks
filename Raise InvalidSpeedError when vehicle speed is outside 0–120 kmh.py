class InvalidSpeedError(Exception):
    pass

try:
    speed = int(input("Enter speed: "))

    if speed < 0 or speed > 120:
        raise InvalidSpeedError("Invalid Speed")

    print("Valid Speed")

except InvalidSpeedError as e:
    print(e)
