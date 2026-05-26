CYAN, GREEN, YELLOW, RED, RESET, BOLD = '\033[96m', '\033[92m', '\033[93m', '\033[91m', '\033[0m', '\033[1m'

def print_header(title):
    print(f"\n{CYAN}{BOLD}{'='*70}\n{title.center(70)}\n{'='*70}{RESET}")

def add_contact(contacts, name, phone, email, address):
    if phone in contacts:
        print(f"{RED}✖ Contact with phone number {phone} already exists.{RESET}")
        return
    contacts[phone] = {"name": name, "email": email, "address": address}
    print(f"{GREEN}✔ Contact '{name}' added successfully.{RESET}")

def view_contacts(contacts):
    if not contacts:
        print(f"{YELLOW}⚠ No contacts to display.{RESET}")
        return
    print_header("SAVED CONTACTS")
    print(f"{BOLD}{CYAN}{'Name':<20} | {'Phone':<15}{RESET}")
    print(f"{CYAN}{'-'*70}{RESET}")
    for phone, details in contacts.items():
        print(f"{details['name']:<20} | {phone:<15}")

def search_contact(contacts, query):
    results = [(details['name'], phone, details['email'], details['address']) 
               for phone, details in contacts.items() 
               if query.lower() in details['name'].lower() or query in phone]
    if results:
        print_header("SEARCH RESULTS")
        print(f"{BOLD}{CYAN}{'Name':<20} | {'Phone':<15} | {'Email':<20} | {'Address':<10}{RESET}")
        print(f"{CYAN}{'-'*70}{RESET}")
        for r in results:
            print(f"{r[0]:<20} | {r[1]:<15} | {r[2]:<20} | {r[3]:<10}")
    else:
        print(f"{YELLOW}⚠ No contacts found matching '{query}'.{RESET}")

def update_contact(contacts, phone):
    if phone not in contacts:
        print(f"{RED}✖ No contact found with phone number {phone}.{RESET}")
        return
    print_header("UPDATE CONTACT")
    name = input(f"{CYAN}➜ New name (leave blank to keep '{contacts[phone]['name']}'): {RESET}") or contacts[phone]["name"]
    email = input(f"{CYAN}➜ New email (leave blank to keep '{contacts[phone]['email']}'): {RESET}") or contacts[phone]["email"]
    address = input(f"{CYAN}➜ New address (leave blank to keep '{contacts[phone]['address']}'): {RESET}") or contacts[phone]["address"]
    contacts[phone] = {"name": name, "email": email, "address": address}
    print(f"{GREEN}✔ Contact updated successfully.{RESET}")

def delete_contact(contacts, phone):
    if phone not in contacts:
        print(f"{RED}✖ No contact found with phone number {phone}.{RESET}")
        return
    del contacts[phone]
    print(f"{GREEN}✔ Contact deleted successfully.{RESET}")

def menu():
    contacts = {}
    while True:
        print_header("CONTACT MANAGEMENT SYSTEM")
        print(f"  {YELLOW}[1]{RESET} Add New Contact")
        print(f"  {YELLOW}[2]{RESET} View Contacts")
        print(f"  {YELLOW}[3]{RESET} Search Contacts")
        print(f"  {YELLOW}[4]{RESET} Update Contact")
        print(f"  {YELLOW}[5]{RESET} Delete Contact")
        print(f"  {YELLOW}[6]{RESET} Exit\n{CYAN}{'-'*70}{RESET}")
        
        choice = input(f"{CYAN}➜ Select an option (1-6): {RESET}")

        if choice == "1":
            print_header("ADD CONTACT")
            add_contact(contacts, input(f"{CYAN}➜ Name: {RESET}"), input(f"{CYAN}➜ Phone: {RESET}"), input(f"{CYAN}➜ Email: {RESET}"), input(f"{CYAN}➜ Address: {RESET}"))
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts, input(f"{CYAN}➜ Enter name or phone to search: {RESET}"))
        elif choice == "4":
            update_contact(contacts, input(f"{CYAN}➜ Enter phone number to update: {RESET}"))
        elif choice == "5":
            delete_contact(contacts, input(f"{CYAN}➜ Enter phone number to delete: {RESET}"))
        elif choice == "6":
            print(f"{GREEN}✔ Exiting the program. Goodbye!{RESET}\n")
            break
        else:
            print(f"{RED}✖ Invalid choice. Please try again.{RESET}")

if __name__ == "__main__":
    menu()