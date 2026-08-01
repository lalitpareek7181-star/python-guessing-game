import random #random module is imported to generate random numbers


def guess_game(): # guess_game function is defined to implement the game logic
    attempts = 3
    secret = random.randint(1, 100)  # generate a random number between 1 and 100 as the secret number

    print("Welcome To Secret Number Game:")
    print("You only have 3 attempts")

    while attempts > 0:  # loop until the player has attempts left
        
        try:             # get the player's guess and handle invalid input
            choice = int(input("Guess the number (1-100): "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if choice < 1 or choice > 100: 
            print("Invalid choice. Choose a number between 1 and 100.")
            continue
   
        elif choice == secret:
            print("Correct! You won:")
            break

        elif choice < secret:
            attempts -= 1
            print(f"Too low! Attempt left: {attempts}")

        else:
            attempts -= 1
            print(f"Too high! Attempt left: {attempts}")

    if attempts == 0:
        print(f"Game Over! The secret number was {secret}")


guess_game() # call the guess_game function to start the game
