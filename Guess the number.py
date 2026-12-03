import random
print("Welcome to Guess the number game!")
number = random.randint(1, 100)
def play_game():
    attempts = 0
    while attempts < 10:
        user_input = input("Guess a number between 1 to 100: ")
        if not user_input.isdigit():
            print("Invalid input! Please enter a valid number.\n")
            continue
        guess = int(user_input)
        attempts += 1
        if guess == number:
            print("Congratulations! You guessed the lucky number.")
            print("Attempts:", attempts)
            break
        else:
            if guess < number:
                print("Too low!")
            else:
                print("Too high!")
            if attempts < 10:
                print("Attempts left:", 10 - attempts, "Try again.\n")
            else:
                print("Sorry, you've used all your attempts. The lucky number was:", number)

play_game()