Valid = False
while not Valid:
    number = int(input("Please enter 1-255"))
    if number >= 1 and number <= 255:
        Valid = True