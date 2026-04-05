"""
A simple contact book application that allows users to add,
retrieve, update, and delete contacts. Each contact consists of a name,
phone number,and an optional email address.
"""


class ContactBook:
    """a class to manage a contact book, allowing users to add, retrieve,
update, and delete contacts. Each contact consists of a name, phone number,
and an optional email address.
    """
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, phone_number, email=None):
        self.contacts[name] = {"phone": phone_number, "email": email}

    def get_contact(self, name):
        return self.contacts.get(name, "Contact not found")

    def update_contact(self, name, phone_number=None, email=None):
        if name in self.contacts:
            if phone_number is not None:
                self.contacts[name]["phone"] = phone_number
            if email is not None:
                self.contacts[name]["email"] = email
            return f"Contact '{name}' updated."
        else:
            return "Contact not found"

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            return f"Contact '{name}' deleted."
        else:
            return "Contact not found"

    def list_contacts(self):
        return self.contacts


if __name__ == "__main__":
    book = ContactBook()

    while True:
        print("\nContact Book Menu:")
        print("1. Add Contact")
        print("2. Get Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. List Contacts")
        print("6. Exit")

        choice = input("Enter your choice:")
        if choice == "6":
            print("Exiting Contact Book. Goodbye!")
            break
        elif choice == "1":
            name = input("Enter contact name: ")
            phone = input("Enter contact phone number: ")
            email = input("Enter contact email (optional): ")
            book.add_contact(name, phone, email)
            print(f"Contact '{name}' added.")
        elif choice == "2":
            name = input("Enter contact name to retrieve: ")
            contact = book.get_contact(name)
            print(contact)
        elif choice == "3":
            name = input("Enter contact name to update: ")
            phone = input("Enter new phone number (leave blank to keep current): ")
            email = input("Enter new email (leave blank to keep current): ")
            result = book.update_contact(
                name, phone if phone else None, email if email else None
            )
            print(result)
        elif choice == "4":
            name = input("Enter contact name to delete: ")
            result = book.delete_contact(name)
            print(result)
        elif choice == "5":
            contacts = book.list_contacts()
            if contacts:
                for name, info in contacts.items():
                    print(
                        f"{name}: Phone: {info['phone'] if info['phone'] else 'N/A'}, Email: {info['email'] if info['email'] else 'N/A'}"
                    )
            else:
                print("No contacts found.")
        else:
            print("Invalid choice. Please try again.")
