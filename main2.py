import random

number_to = random.randint(1,100)
while True:
    try:
        guess = int(input("gues  a number betwen 1 and 100:"))
        if guess < number_to:
            print("too lo")
        elif guess > number_to:
            print("to high")
        elif guess ==number_to:
            print("you win")
            break
    except ValueError:
        print("invalid inpput")
        
    