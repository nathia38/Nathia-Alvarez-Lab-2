import random


game_number = random.randint(1, 10)
guess_count = 0

while True:
    guess = int(input("Guess a number 1-10: "))
    guess_count += 1

    if guess > game_number:
        print("Too high")
    elif guess < game_number:
        print("Too low")
    else:
        print("It took you {guess_count} guesses.")
        if guess_count == 1:
            print("You're cheating")
        elif guess_count <= 3:
            print("Good job")
        else:
            print("That is awful.")
        break
            
