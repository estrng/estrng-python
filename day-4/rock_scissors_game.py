import random

choices = ["rock", "scissors", "paper"]

print("Rock, Scissors, Paper Game! \n")
print("Choose 1 for Rock \nChoose 2 for Scissors \nChoose 3 for Paper\n")
user_choice = int(input("Enter your choice: \n"))

if user_choice > 3 or user_choice < 1:
    print("Invalid choice. Please try again.")
    exit(1)

user_choice = choices[user_choice - 1]


print(f"Your choice is: {user_choice}\n")
print("Computer is choosing...\n")
computer_choice = random.choice(choices)
print(f"Computer choice is: {computer_choice}\n")

if user_choice == "rock" and computer_choice == "scissors":
    print("You win! Rock beats Scissors.")
elif user_choice == "scissors" and computer_choice == "rock":
    print("You lose! Rock beats Scissors.")
elif user_choice == "scissors" and computer_choice == "paper":
    print("You win! Scissors beats Paper.")
elif user_choice == "paper" and computer_choice == "scissors":
    print("You lose! Scissors beats Paper.")
elif user_choice == "paper" and computer_choice == "rock":
    print("You win! Paper beats Rock.")
elif user_choice == computer_choice:
    print("It's a draw! Let's go to a high noon duel.")
