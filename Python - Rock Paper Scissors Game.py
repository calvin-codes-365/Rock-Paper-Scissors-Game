import random
print("Lets play Rock, Paper, Scissors!")

while True:
    user_choice = input("Enter your choice (rock, paper, or scissors): ").lower()
    if user_choice not in['rock', 'paper', 'scissors']:
        print("Invalid choice! Please entor rock, paper, or scissors")
        continue

    computer_choice = random.choice(['rock', 'paper', 'scissors'])
    print("You chose:", user_choice)
    print("Computer chose:", computer_choice)

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice== 'paper' and computer_choice == 'rock') or \
         (user_choice== 'scissors' and computer_choice == 'paper'):
        print("You win!")
    else: 
        print("Computers wins!")

    play_agian = input("Do you wish to play again? (yes/no): ").lower()
    if play_agian != 'yes':
        print("Thanks for playing!")
    else:
        print("Thanks for playing")
        break

    