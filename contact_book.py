import json
import csv
import os
from typing import List, Dict, Optional


class Contact:
    """Represents a contact with name, phone, and email."""
    
    def __init__(self, name: str, phone: str, email: str):
        self.name = name
        self.phone = phone
        self.email = email
    
    def to_dict(self) -> Dict[str, str]:
        """Convert contact to dictionary."""
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, str]) -> 'Contact':
        """Create contact from dictionary."""
        return cls(data["name"], data["phone"], data["email"])
    
    def __str__(self) -> str:
        return f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}"


class ContactBook:
    """Manages a collection of contacts."""
    
    def __init__(self):
        self.contacts: List[Contact] = []
    
    def add_contact(self, name: str, phone: str, email: str) -> None:
        """Add a new contact."""
        contact = Contact(name, phone, email)
        self.contacts.append(contact)
        print(f"Contact '{name}' added successfully.")
    
    def edit_contact(self, index: int, name: Optional[str] = None, 
                     phone: Optional[str] = None, email: Optional[str] = None) -> bool:
        """Edit an existing contact by index."""
        if 0 <= index < len(self.contacts):
            contact = self.contacts[index]
            if name is not None:
                contact.name = name
            if phone is not None:
                contact.phone = phone
            if email is not None:
                contact.email = email
            print(f"Contact '{contact.name}' updated successfully.")
            return True
        else:
            print("Invalid contact index.")
            return False
    
    def delete_contact(self, index: int) -> bool:
        """Delete a contact by index."""
        if 0 <= index < len(self.contacts):
            contact = self.contacts.pop(index)
            print(f"Contact '{contact.name}' deleted successfully.")
            return True
        else:
            print("Invalid contact index.")
            return False
    
    def list_contacts(self) -> None:
        """List all contacts."""
        if not self.contacts:
            print("No contacts found.")
            return
        
        print("\nContacts:")
        print("-" * 50)
        for i, contact in enumerate(self.contacts):
            print(f"{i}: {contact}")
    
    def save_to_csv(self, filename: str) -> None:
        """Save contacts to a CSV file."""
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=["name", "phone", "email"])
            writer.writeheader()
            for contact in self.contacts:
                writer.writerow(contact.to_dict())
        print(f"Contacts saved to {filename}")
    
    def load_from_csv(self, filename: str) -> None:
        """Load contacts from a CSV file."""
        if not os.path.exists(filename):
            print(f"File {filename} not found.")
            return
        
        self.contacts.clear()
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                contact = Contact.from_dict(row)
                self.contacts.append(contact)
        print(f"Contacts loaded from {filename}")
    
    def save_to_json(self, filename: str) -> None:
        """Save contacts to a JSON file."""
        data = [contact.to_dict() for contact in self.contacts]
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        print(f"Contacts saved to {filename}")
    
    def load_from_json(self, filename: str) -> None:
        """Load contacts from a JSON file."""
        if not os.path.exists(filename):
            print(f"File {filename} not found.")
            return
        
        self.contacts.clear()
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            for item in data:
                contact = Contact.from_dict(item)
                self.contacts.append(contact)
        print(f"Contacts loaded from {filename}")


def main():
    """Main function to run the Contact Book CLI."""
    contact_book = ContactBook()
    
    # Try to load existing contacts from default files
    if os.path.exists("contacts.json"):
        contact_book.load_from_json("contacts.json")
    elif os.path.exists("contacts.csv"):
        contact_book.load_from_csv("contacts.csv")
    
    while True:
        print("\nContact Book Menu:")
        print("1. Add Contact")
        print("2. Edit Contact")
        print("3. Delete Contact")
        print("4. List Contacts")
        print("5. Save Contacts (CSV)")
        print("6. Save Contacts (JSON)")
        print("7. Load Contacts (CSV)")
        print("8. Load Contacts (JSON)")
        print("9. Exit")
        
        choice = input("Enter your choice (1-9): ").strip()
        
        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()
            contact_book.add_contact(name, phone, email)
        
        elif choice == "2":
            contact_book.list_contacts()
            if contact_book.contacts:
                try:
                    index = int(input("Enter contact index to edit: "))
                    name = input("Enter new name (or press Enter to keep current): ").strip()
                    phone = input("Enter new phone (or press Enter to keep current): ").strip()
                    email = input("Enter new email (or press Enter to keep current): ").strip()
                    
                    # Pass None for fields that weren't changed
                    contact_book.edit_contact(
                        index, 
                        name if name else None, 
                        phone if phone else None, 
                        email if email else None
                    )
                except ValueError:
                    print("Invalid index. Please enter a number.")
        
        elif choice == "3":
            contact_book.list_contacts()
            if contact_book.contacts:
                try:
                    index = int(input("Enter contact index to delete: "))
                    contact_book.delete_contact(index)
                except ValueError:
                    print("Invalid index. Please enter a number.")
        
        elif choice == "4":
            contact_book.list_contacts()
        
        elif choice == "5":
            filename = input("Enter CSV filename (default: contacts.csv): ").strip()
            if not filename:
                filename = "contacts.csv"
            contact_book.save_to_csv(filename)
        
        elif choice == "6":
            filename = input("Enter JSON filename (default: contacts.json): ").strip()
            if not filename:
                filename = "contacts.json"
            contact_book.save_to_json(filename)
        
        elif choice == "7":
            filename = input("Enter CSV filename to load: ").strip()
            if not filename:
                filename = "contacts.csv"
            contact_book.load_from_csv(filename)
        
        elif choice == "8":
            filename = input("Enter JSON filename to load: ").strip()
            if not filename:
                filename = "contacts.json"
            contact_book.load_from_json(filename)
        
        elif choice == "9":
            # Save contacts before exiting
            contact_book.save_to_json("contacts.json")
            print("Contacts saved. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()