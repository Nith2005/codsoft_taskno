class SimpleCalculator:
    def __init__(self):
        self.CYAN = '\033[96m'
        self.GREEN = '\033[92m'
        self.YELLOW = '\033[93m'
        self.RED = '\033[91m'
        self.RESET = '\033[0m'
        self.BOLD = '\033[1m'

    def add(self, x, y): 
        return x + y
        
    def subtract(self, x, y): 
        return x - y
        
    def multiply(self, x, y): 
        return x * y
        
    def divide(self, x, y): 
        return "Error! Division by zero." if y == 0 else x / y

    def get_numbers(self):
        try:
            x = float(input(f"{self.CYAN}➜ Enter the first number: {self.RESET}"))
            y = float(input(f"{self.CYAN}➜ Enter the second number: {self.RESET}"))
            return x, y
        except ValueError:
            print(f"{self.RED}✖ Invalid input! Please enter numeric values.{self.RESET}")
            return None, None

    def display_menu(self):
        print(f"\n{self.CYAN}{self.BOLD}{'='*35}\n{'SIMPLE CALCULATOR'.center(35)}\n{'='*35}{self.RESET}")
        print(f"  {self.YELLOW}[1]{self.RESET} Add")
        print(f"  {self.YELLOW}[2]{self.RESET} Subtract")
        print(f"  {self.YELLOW}[3]{self.RESET} Multiply")
        print(f"  {self.YELLOW}[4]{self.RESET} Divide")
        print(f"  {self.YELLOW}[5]{self.RESET} Exit\n{self.CYAN}{'-'*35}{self.RESET}")

    def run(self):
        while True:
            self.display_menu()
            choice = input(f"{self.CYAN}➜ Select an operation (1-5): {self.RESET}")

            if choice == '5':
                print(f"{self.GREEN}✔ Thank you for using the calculator! Goodbye!{self.RESET}\n")
                break

            if choice in ['1', '2', '3', '4']:
                x, y = self.get_numbers()
                if x is None or y is None:
                    continue

                operations = {
                    '1': (self.add, "addition"),
                    '2': (self.subtract, "subtraction"),
                    '3': (self.multiply, "multiplication"),
                    '4': (self.divide, "division")
                }

                operation_func, operation_name = operations[choice]
                result = operation_func(x, y)
                print(f"\n{self.GREEN}✔ The result of the {operation_name} is: {self.BOLD}{result}{self.RESET}")
            else:
                print(f"{self.RED}✖ Invalid choice! Please select a valid operation.{self.RESET}")

if __name__ == "__main__":
    calculator = SimpleCalculator()
    calculator.run()