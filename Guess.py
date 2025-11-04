import random

print("Let's play The Number Guessing game!")
number = random.randint(1, 100)
attempts = 7

for i in range(1, attempts + 1):
    maybe = input("Enter a number between 1 and 100: ")
    try:
        maybe = int(maybe)
    except:
        continue

    if maybe == number:
        print("Well done! You guessed the number!")
        break
    elif maybe < number:
        print("Too low!")
    else:
        print("Too high!")

if maybe != number:
    print("Game over! The number was:", number)