NumberToBeGuess = 365
while True:
    inp = int(input("Enter a number : "))
    if inp == 365:
        print("Wow! you did it")
        break
    elif inp > 365:
        print("Too high")
    else:
        print("too low")