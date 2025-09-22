import random

def get_user_choice():
    while True:
        user_choice = input("\nEnter your choice (rock/paper/scissors): ").lower().strip()
        if user_choice in ['rock', 'paper', 'scissors']:
            return user_choice
        else:
            print("Invalid choice! Please enter 'rock', 'paper', or 'scissors'.")

def get_computer_choice():
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'scissors' and computer_choice == 'paper') or \
         (user_choice == 'paper' and computer_choice == 'rock'):
        return "user"
    else:
        return "computer"

def display_result(user_choice, computer_choice, winner):
    print(f"\nYou chose: {user_choice.title()}")
    print(f"Computer chose: {computer_choice.title()}")
    
    if winner == "tie":
        print("It's a tie!")
    elif winner == "user":
        print("You win this round!")
    else:
        print("Computer wins this round!")

def main():
    print("=== Rock-Paper-Scissors Game ===")
    print("Rock beats scissors, scissors beat paper, paper beats rock.")
    print("Type 'rock', 'paper', or 'scissors' to play. Type 'quit' anytime to exit.\n")
    
    user_score = 0
    computer_score = 0
    ties = 0
    
    while True:
        # Get choices
        user_choice = get_user_choice()
        if user_choice == 'quit':
            break
        
        computer_choice = get_computer_choice()
        
        # Determine and display winner
        winner = determine_winner(user_choice, computer_choice)
        display_result(user_choice, computer_choice, winner)
        
        # Update scores
        if winner == "user":
            user_score += 1
        elif winner == "computer":
            computer_score += 1
        else:
            ties += 1
        
        # Show current scores
        print(f"\nScores - You: {user_score} | Computer: {computer_score} | Ties: {ties}")
        
        # Ask to play again
        play_again = input("\nPlay another round? (y/n or quit): ").lower().strip()
        if play_again in ['n', 'no', 'quit']:
            break
    
    print(f"\nFinal Scores - You: {user_score} | Computer: {computer_score} | Ties: {ties}")
    print("Thanks for playing! Goodbye!")

if __name__ == "__main__":
    main()
