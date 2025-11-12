import random

import random

def guess_random_numbers(chances, lower_bound, upper_bound):
    random_number = random.randint(lower_bound, upper_bound)
    print(f"The random number is {random_number}")  # Just to check (remove in real game)

    for i in range(chances):
        guess = int(input(f"Attempt {i+1}/{chances}: Guess the number between {lower_bound} and {upper_bound}: "))
        if guess == random_number:
            print("🎉 You guessed it!")
            return
        elif guess < random_number:
            print("Too low!")
        else:
            print("Too high!")

    print(f"❌ Out of chances! The number was {random_number}.")

guess_random_numbers(5, 1, 100)

