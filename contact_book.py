# ==========================
# CONTACT BOOK APPLICATION
# ==========================

CONTACTS_FILE = "contacts.txt"

# --------------------------
# Add a new contact
# --------------------------
def add_contact():
    print("\n--- Add Contact ---")
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email (optional): ")

    contact_line = f"{name}|{phone}|{email}\n"

    with open(CONTACTS_FILE, "a") as file:
        file.write(contact_line)

    print("✅ Contact added successfully!")


# --------------------------
# View all contacts
# --------------------------
def view_contacts():
    print("\n--- All Contacts ---")
    try:
        with open(CONTACTS_FILE, "r") as file:
            lines = file.readlines()

        if not lines:
            print("No contacts found.")
            return

        for index, line in enumerate(lines, start=1):
            line = line.strip()
            name, phone, email = line.split("|")
            print(f"{index}. Name: {name} | Phone: {phone} | Email: {email}")

    except FileNotFoundError:
        print("No contacts file found yet. Try adding a contact first!")


# --------------------------
# Search for a contact
# --------------------------
def search_contacts():
    print("\n--- Search Contacts ---")
    search_term = input("Enter name to search: ").lower()

    try:
        with open(CONTACTS_FILE, "r") as file:
            lines = file.readlines()

        found = False
        for line in lines:
            line = line.strip()
            name, phone, email = line.split("|")
            if search_term in name.lower():
                print(f"Name: {name} | Phone: {phone} | Email: {email}")
                found = True

        if not found:
            print("No matching contacts found.")

    except FileNotFoundError:
        print("No contacts file found yet. Try adding a contact first!")


# --------------------------
# Show menu
# --------------------------
def show_menu():
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Exit")


# --------------------------
# Main program loop
# --------------------------
def main():
    print("Welcome to the Contact Book!")

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contacts()
        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please try again.")


# Run the program
if __name__ == "__main__":
    main()
