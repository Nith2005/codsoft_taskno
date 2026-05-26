import random

CYAN, GREEN, YELLOW, RED, RESET, BOLD, MAGENTA = '\033[96m', '\033[92m', '\033[93m', '\033[91m', '\033[0m', '\033[1m', '\033[95m'

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice: return 'tie'
    if (user_choice == 'rock' and computer_choice == 'scissors') or \
       (user_choice == 'scissors' and computer_choice == 'paper') or \
       (user_choice == 'paper' and computer_choice == 'rock'):
        return 'user'
    return 'computer'

def play_round(user_score, computer_score):
    user_choice = input(f"{CYAN}➜ Choose {BOLD}rock, paper,{RESET}{CYAN} or {BOLD}scissors{RESET}{CYAN}: {RESET}").lower()
    while user_choice not in ['rock', 'paper', 'scissors']:
        user_choice = input(f"{RED}✖ Invalid.{RESET} {CYAN}➜ Choose rock, paper, or scissors: {RESET}").lower()

    computer_choice = get_computer_choice()
    winner = determine_winner(user_choice, computer_choice)

    print(f"\n{MAGENTA}{'='*40}{RESET}")
    print(f"  {BOLD}You{RESET} chose:       {YELLOW}{user_choice.capitalize()}{RESET}")
    print(f"  {BOLD}Computer{RESET} chose:  {YELLOW}{computer_choice.capitalize()}{RESET}")
    print(f"{MAGENTA}{'-'*40}{RESET}")

    if winner == 'tie':
        print(f"  {YELLOW}⚖ It's a tie!{RESET}")
    elif winner == 'user':
        print(f"  {GREEN}★ You win this round!{RESET}")
        user_score += 1
    else:
        print(f"  {RED}☠ Computer wins this round!{RESET}")
        computer_score += 1

    print(f"{MAGENTA}{'-'*40}{RESET}")
    print(f"  {BOLD}SCORE{RESET} | You: {GREEN}{user_score}{RESET} - Computer: {RED}{computer_score}{RESET}")
    print(f"{MAGENTA}{'='*40}{RESET}\n")
    return user_score, computer_score

def play_game():
    user_score, computer_score = 0, 0
    print(f"\n{CYAN}{BOLD}{'='*40}\n{'ROCK, PAPER, SCISSORS'.center(40)}\n{'='*40}{RESET}")

    while True:
        user_score, computer_score = play_round(user_score, computer_score)
        play_again = input(f"{CYAN}➜ Play another round? (yes/no): {RESET}").lower()
        while play_again not in ['yes', 'no', 'y', 'n']:
            play_again = input(f"{RED}✖ Invalid.{RESET} {CYAN}➜ Enter yes or no: {RESET}").lower()
        if play_again in ['no', 'n']:
            break

    print(f"\n{GREEN}✔ Thanks for playing! Final Score - You: {user_score}, Computer: {computer_score}{RESET}\n")

if __name__ == "__main__":
    play_game()