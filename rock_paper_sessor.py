import random

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

print("🎮 Rock-Paper-Scissors Game")
print("Type rock, paper, or scissors to play")

while True:
    user_choice = input("\nYour choice: ").lower()

    if user_choice not in choices:
        print("Invalid choice. Try again.")
        continue

    computer_choice = random.choice(choices)

    print("Computer choice:", computer_choice)

    if user_choice == computer_choice:
        print("Result: It's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print("Result: You win!")
        user_score += 1
    else:
        print("Result: You lose!")
        computer_score += 1

    print("Score -> You:", user_score, "| Computer:", computer_score)

    play_again = input("Play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break
