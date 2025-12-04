import json
import csv
from pathlib import Path

CONTACTS_JSON = "contacts.json"
CSV_EXPORT = "contacts_export.csv"
APP_PASSWORD = "1234"  # change this if you want your own password


# --------------------------
# Helpers: load & save
# --------------------------
def load_contacts():
    """Load contacts from the JSON file, return a list."""
    path = Path(CONTACTS_JSON)
    if not path.exists():
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except json.JSONDecodeError:
        # If file is corrupted or empty, start fresh
        return []


def save_contacts(contacts):
    """Save list of contacts to the JSON file."""
    with open(CONTACTS_JSON, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2)


# --------------------------
# Add contact (with duplicate check)
# --------------------------
def add_contact():
    print("\n--- Add Contact ---")
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email (optional): ").strip()

    contacts = load_contacts()

    # Check duplicates by name + phone
    for c in contacts:
        if c["name"].lower() == name.lower() and c["phone"] == phone:
            print("Contact with this name and phone already exists.")
            choice = input("Do you want to update it instead? (y/n): ").lower()
            if choice == "y":
                c["email"] = email or c["email"]
                save_contacts(contacts)
                print("✅ Contact updated.")
            else:
                print("❌ No changes made.")
            return

    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("✅ Contact added successfully!")


# --------------------------
# View contacts (with sorting)
# --------------------------
def view_contacts(sort_by="name"):
    print("\n--- All Contacts ---")
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
        return

    if sort_by == "name":
        contacts.sort(key=lambda c: c["name"].lower())
    elif sort_by == "recent":
        # keep original order (assuming append = recent)
        pass
    elif sort_by == "phone":
        contacts.sort(key=lambda c: c["phone"])

    for idx, c in enumerate(contacts, start=1):
        print(f"{idx}. Name: {c['name']} | Phone: {c['phone']} | Email: {c.get('email', '')}")


# --------------------------
# Search contacts (by name/phone/email)
# --------------------------
def search_contacts():
    print("\n--- Search Contacts ---")
    print("1. Search by name")
    print("2. Search by phone")
    print("3. Search by email")
    choice = input("Choose option (1-3): ").strip()

    term = input("Enter search term: ").strip().lower()
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
        return

    matches = []
    for c in contacts:
        if choice == "1" and term in c["name"].lower():
            matches.append(c)
        elif choice == "2" and term in c["phone"].lower():
            matches.append(c)
        elif choice == "3" and term in c.get("email", "").lower():
            matches.append(c)

    if not matches:
        print("No matching contacts found.")
        return

    for idx, c in enumerate(matches, start=1):
        print(f"{idx}. Name: {c['name']} | Phone: {c['phone']} | Email: {c.get('email', '')}")


# --------------------------
# Helper: select a contact by number
# --------------------------
def select_contact(prompt="Select contact by number: "):
    contacts = load_contacts()
    if not contacts:
        print("No contacts to choose from.")
        return None, contacts

    for idx, c in enumerate(contacts, start=1):
        print(f"{idx}. Name: {c['name']} | Phone: {c['phone']} | Email: {c.get('email', '')}")

    try:
        num = int(input(prompt))
    except ValueError:
        print("Invalid number.")
        return None, contacts

    if not (1 <= num <= len(contacts)):
        print("Number out of range.")
        return None, contacts

    return num - 1, contacts


# --------------------------
# Delete contact
# --------------------------
def delete_contact():
    print("\n--- Delete Contact ---")
    index, contacts = select_contact()
    if index is None:
        return

    contact = contacts[index]
    confirm = input(f"Are you sure you want to delete {contact['name']}? (y/n): ").lower()
    if confirm == "y":
        contacts.pop(index)
        save_contacts(contacts)
        print("🗑️ Contact deleted.")
    else:
        print("Deletion cancelled.")


# --------------------------
# Update contact
# --------------------------
def update_contact():
    print("\n--- Update Contact ---")
    index, contacts = select_contact()
    if index is None:
        return

    contact = contacts[index]
    print("Leave blank to keep existing value.")
    new_name = input(f"New name ({contact['name']}): ").strip()
    new_phone = input(f"New phone ({contact['phone']}): ").strip()
    new_email = input(f"New email ({contact.get('email', '')}): ").strip()

    if new_name:
        contact["name"] = new_name
    if new_phone:
        contact["phone"] = new_phone
    if new_email:
        contact["email"] = new_email

    contacts[index] = contact
    save_contacts(contacts)
    print("✅ Contact updated.")


# --------------------------
# Export to CSV
# --------------------------
def export_to_csv():
    print("\n--- Export to CSV ---")
    contacts = load_contacts()
    if not contacts:
        print("No contacts to export.")
        return

    with open(CSV_EXPORT, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email"])
        for c in contacts:
            writer.writerow([c["name"], c["phone"], c.get("email", "")])

    print(f"✅ Contacts exported to {CSV_EXPORT}")


# --------------------------
# Show simple stats / analytics
# --------------------------
def show_stats():
    print("\n--- Contacts Stats ---")
    contacts = load_contacts()
    if not contacts:
        print("No contacts available.")
        return

    total = len(contacts)
    domains = {}
    for c in contacts:
        email = c.get("email", "")
        if "@" in email:
            domain = email.split("@")[-1].lower()
            domains[domain] = domains.get(domain, 0) + 1

    print(f"Total contacts: {total}")
    if domains:
        print("Email domains:")
        for d, count in domains.items():
            print(f"  {d}: {count}")
    else:
        print("No email addresses stored.")


# --------------------------
# Menu + Login
# --------------------------
def show_menu():
    print("\n===== Advanced Contact Book =====")
    print("1. Add Contact")
    print("2. View Contacts (sorted by name)")
    print("3. View Contacts (recent first)")
    print("4. View Contacts (sorted by phone)")
    print("5. Search Contacts")
    print("6. Update Contact")
    print("7. Delete Contact")
    print("8. Export to CSV")
    print("9. Show Stats")
    print("10. Exit")


def login():
    print("Welcome to the Secure Contact Book")
    for _ in range(3):
        pwd = input("Enter password: ")
        if pwd == APP_PASSWORD:
            print("✅ Access granted.\n")
            return True
        else:
            print("❌ Wrong password.")

    print("Too many failed attempts. Exiting.")
    return False


def main():
    if not login():
        return

    while True:
        show_menu()
        choice = input("Enter your choice (1-10): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts(sort_by="name")
        elif choice == "3":
            view_contacts(sort_by="recent")
        elif choice == "4":
            view_contacts(sort_by="phone")
        elif choice == "5":
            search_contacts()
        elif choice == "6":
            update_contact()
        elif choice == "7":
            delete_contact()
        elif choice == "8":
            export_to_csv()
        elif choice == "9":
            show_stats()
        elif choice == "10":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
