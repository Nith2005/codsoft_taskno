class TodoApp:
    def __init__(self):
        self.tasks = []
        self.CYAN = '\033[96m'
        self.GREEN = '\033[92m'
        self.YELLOW = '\033[93m'
        self.RED = '\033[91m'
        self.RESET = '\033[0m'
        self.BOLD = '\033[1m'

    def display_menu(self):
        print(f"\n{self.CYAN}{self.BOLD}{'='*40}\n{'TO-DO LIST APPLICATION'.center(40)}\n{'='*40}{self.RESET}")
        print(f"  {self.YELLOW}[1]{self.RESET} View Tasks")
        print(f"  {self.YELLOW}[2]{self.RESET} Add Task")
        print(f"  {self.YELLOW}[3]{self.RESET} Update Task")
        print(f"  {self.YELLOW}[4]{self.RESET} Delete Task")
        print(f"  {self.YELLOW}[5]{self.RESET} Mark Completed")
        print(f"  {self.YELLOW}[6]{self.RESET} Exit")
        print(f"{self.CYAN}{'-'*40}{self.RESET}")

    def view_tasks(self):
        if not self.tasks:
            print(f"{self.YELLOW}⚠ Your to-do list is empty.{self.RESET}")
        else:
            print(f"\n{self.BOLD}{self.CYAN}YOUR TASKS:{self.RESET}")
            for i, task in enumerate(self.tasks, start=1):
                status = f"{self.GREEN}[✔]{self.RESET}" if task["completed"] else f"{self.RED}[ ]{self.RESET}"
                print(f"  {self.YELLOW}{i}.{self.RESET} {status} {task['title']}")

    def add_task(self):
        title = input(f"\n{self.CYAN}➜ Enter the task title: {self.RESET}").strip()
        if title:
            self.tasks.append({"title": title, "completed": False})
            print(f"{self.GREEN}✔ Task '{title}' added successfully.{self.RESET}")
        else:
            print(f"{self.RED}✖ Task title cannot be empty.{self.RESET}")

    def update_task(self):
        self.view_tasks()
        if not self.tasks: return
        try:
            task_number = int(input(f"\n{self.CYAN}➜ Enter task number to update: {self.RESET}")) - 1
            if 0 <= task_number < len(self.tasks):
                new_title = input(f"{self.CYAN}➜ Enter new title: {self.RESET}").strip()
                if new_title:
                    self.tasks[task_number]["title"] = new_title
                    print(f"{self.GREEN}✔ Task updated successfully.{self.RESET}")
                else:
                    print(f"{self.RED}✖ Task title cannot be empty.{self.RESET}")
            else:
                print(f"{self.RED}✖ Invalid task number.{self.RESET}")
        except ValueError:
            print(f"{self.RED}✖ Please enter a valid number.{self.RESET}")

    def delete_task(self):
        self.view_tasks()
        if not self.tasks: return
        try:
            task_number = int(input(f"\n{self.CYAN}➜ Enter task number to delete: {self.RESET}")) - 1
            if 0 <= task_number < len(self.tasks):
                deleted_task = self.tasks.pop(task_number)
                print(f"{self.GREEN}✔ Task '{deleted_task['title']}' deleted successfully.{self.RESET}")
            else:
                print(f"{self.RED}✖ Invalid task number.{self.RESET}")
        except ValueError:
            print(f"{self.RED}✖ Please enter a valid number.{self.RESET}")

    def mark_task_completed(self):
        self.view_tasks()
        if not self.tasks: return
        try:
            task_number = int(input(f"\n{self.CYAN}➜ Enter task number to mark as completed: {self.RESET}")) - 1
            if 0 <= task_number < len(self.tasks):
                self.tasks[task_number]["completed"] = True
                print(f"{self.GREEN}✔ Task '{self.tasks[task_number]['title']}' marked as completed.{self.RESET}")
            else:
                print(f"{self.RED}✖ Invalid task number.{self.RESET}")
        except ValueError:
            print(f"{self.RED}✖ Please enter a valid number.{self.RESET}")

    def run(self):
        while True:
            self.display_menu()
            try:
                choice = int(input(f"{self.CYAN}➜ Select an option: {self.RESET}"))
                if choice == 1: self.view_tasks()
                elif choice == 2: self.add_task()
                elif choice == 3: self.update_task()
                elif choice == 4: self.delete_task()
                elif choice == 5: self.mark_task_completed()
                elif choice == 6:
                    print(f"\n{self.GREEN}✔ Exiting the application. Goodbye!{self.RESET}\n")
                    break
                else:
                    print(f"{self.RED}✖ Invalid choice. Please try again.{self.RESET}")
            except ValueError:
                print(f"{self.RED}✖ Please enter a valid number.{self.RESET}")

if __name__ == "__main__":
    app = TodoApp()
    app.run()