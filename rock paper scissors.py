import random

choices = ["Rock", "Paper", "Scissors",]

user_choice = input("Rock, Paper, or Scissors?: ").capitalize()

while user_choice not in choices:
    print("Invalid choice!")
    user_choice = input("Rock, paper, or scissors?: ").capitalize()

computer_choice = random.choice(choices)
print(f"You chose {user_choice}")
print(f"Computer chose {computer_choice}")

if user_choice == computer_choice:
    print('Draw')

elif (user_choice == "Rock"     and computer_choice == "Scissors") or \
     (user_choice == "Scissors" and computer_choice == "Paper")    or \
     (user_choice == "Paper"    and computer_choice == "Rock"):
    print("You win!")

else:
    print("Computer wins!")