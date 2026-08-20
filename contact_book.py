import json
import os


FILE_NAME = "contacts.json"


class ContactBook:

    def __init__(self):
        self.contacts = self.load_contacts()

    def load_contacts(self):
        if not os.path.exists(FILE_NAME):
            return []

        with open(FILE_NAME, "r") as file:
            return json.load(file)

    def save_contacts(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.contacts, file, indent=4)

    def add_contact(self):
        name = input("Enter Name: ").strip()
        phone = input("Enter Phone: ").strip()
        email = input("Enter Email: ").strip()

        contact = {
            "name": name,
            "phone": phone,
            "email": email
        }

        self.contacts.append(contact)
        self.save_contacts()

        print("\n✅ Contact added successfully!\n")

    def view_contacts(self):
        if not self.contacts:
            print("\n❌ No contacts found.\n")
            return

        print("\n===== Contacts =====")

        for index, contact in enumerate(self.contacts, start=1):
            print(
                f"{index}. {contact['name']} | "
                f"{contact['phone']} | "
                f"{contact['email']}"
            )

        print()

    def search_contact(self):
        name = input("Enter name to search: ").strip().lower()

        for contact in self.contacts:
            if contact["name"].lower() == name:
                print("\n✅ Contact Found!")
                print(f"Name  : {contact['name']}")
                print(f"Phone : {contact['phone']}")
                print(f"Email : {contact['email']}\n")
                return

        print("\n❌ Contact not found.\n")

    def delete_contact(self):
        if not self.contacts:
            print("\n❌ No contacts found.\n")
            return

        self.view_contacts()

        try:
            choice = int(input("Enter contact number to delete: "))

            if choice < 1 or choice > len(self.contacts):
                print("\n❌ Invalid contact number.\n")
                return

            deleted = self.contacts.pop(choice - 1)
            self.save_contacts()

            print(f"\n✅ Deleted: {deleted['name']}\n")

        except ValueError:
            print("\n❌ Please enter a valid number.\n")