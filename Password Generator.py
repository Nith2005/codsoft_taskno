import random
import string

CYAN, GREEN, YELLOW, RED, RESET, BOLD = '\033[96m', '\033[92m', '\033[93m', '\033[91m', '\033[0m', '\033[1m'

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

def main():
    print(f"\n{CYAN}{BOLD}{'='*40}\n{'SECURE PASSWORD GENERATOR'.center(40)}\n{'='*40}{RESET}")
    while True:
        try:
            length = int(input(f"{CYAN}➜ Enter the desired password length: {RESET}"))
            if length <= 0:
                print(f"{YELLOW}⚠ Please enter a positive number.{RESET}")
                continue
            break
        except ValueError:
            print(f"{RED}✖ Invalid input! Please enter a valid numeric length.{RESET}")

    password = generate_password(length)
    print(f"\n{GREEN}✔ Password successfully generated:{RESET}")
    print(f"{CYAN}{'-'*40}{RESET}")
    print(f"  {BOLD}{YELLOW}{password}{RESET}")
    print(f"{CYAN}{'-'*40}{RESET}\n")

if __name__ == "__main__":
    main()