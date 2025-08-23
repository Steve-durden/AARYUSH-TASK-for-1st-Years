import random

# Possible choices
choices = ["rock", "paper", "scissors"]

# Score tracking
score = {"player": 0, "computer": 0, "draws": 0}


def display_menu():
    print("\n--- Rock, Paper, Scissors ---")
    print("Type 'rock', 'paper', or 'scissors' to play.")
    print("Type 'score' to see current score.")
    print("Type 'exit' to quit the game.\n")

def get_player_choice():
    while True:
        choice = input("Your move: ").strip().lower()
        if choice in choices or choice in ["exit", "score"]:
            return choice
        else:
            print("Invalid input. Please choose Rock, Paper, or Scissors.")


def get_computer_choice():
    return random.choice(choices)


def determine_winner(player, computer):
    if player == computer:
        return "draw"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"


def update_score(winner):
    if winner == "player":
        score["player"] += 1
    elif winner == "computer":
        score["computer"] += 1
    else:
        score["draws"] += 1


def show_score():
    print("\n--- Current Score ---")
    print(f"You: {score['player']} | Computer: {score['computer']} | Draws: {score['draws']}\n")


def main():
    display_menu()
    while True:
        player_choice = get_player_choice()

        if player_choice == "exit":
            print("Thanks for playing! Final score:")
            show_score()
            break
        elif player_choice == "score":
            show_score()
            continue

        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice.capitalize()}")

        winner = determine_winner(player_choice, computer_choice)

        if winner == "draw":
            print("It's a draw!")
        elif winner == "player":
            print("You win this round!")
        else:
            print("Computer wins this round!")

        update_score(winner)
        show_score()


if __name__ == "__main__":
    main()