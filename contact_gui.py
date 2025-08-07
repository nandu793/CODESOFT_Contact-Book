import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

CONTACT_FILE = "contacts.json"

# Load contacts from JSON
def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        return []
    with open(CONTACT_FILE, "r") as f:
        return json.load(f)

# Save contacts to JSON
def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

# Main GUI class
class ContactBookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book")
        self.root.geometry("500x400")

        self.contacts = load_contacts()

        # UI elements
        tk.Button(root, text="Add Contact", width=15, command=self.add_contact).grid(row=0, column=0, padx=10, pady=10)
        tk.Button(root, text="View Contacts", width=15, command=self.view_contacts).grid(row=0, column=1, padx=10)
        tk.Button(root, text="Search Contact", width=15, command=self.search_contact).grid(row=1, column=0, padx=10)
        tk.Button(root, text="Update Contact", width=15, command=self.update_contact).grid(row=1, column=1, padx=10)
        tk.Button(root, text="Delete Contact", width=15, command=self.delete_contact).grid(row=2, column=0, padx=10)

        self.listbox = tk.Listbox(root, width=60, height=15)
        self.listbox.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

        self.view_contacts()

    def add_contact(self):
        name = simpledialog.askstring("Name", "Enter contact name:")
        if not name:
            return
        phone = simpledialog.askstring("Phone", "Enter phone number:")
        email = simpledialog.askstring("Email", "Enter email:")
        address = simpledialog.askstring("Address", "Enter address:")

        self.contacts.append({
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        })
        save_contacts(self.contacts)
        self.view_contacts()
        messagebox.showinfo("Success", "Contact added.")

    def view_contacts(self):
        self.listbox.delete(0, tk.END)
        for i, contact in enumerate(self.contacts):
            self.listbox.insert(tk.END, f"{i+1}. {contact['name']} - {contact['phone']}")

    def search_contact(self):
        query = simpledialog.askstring("Search", "Enter name or phone to search:")
        if not query:
            return
        results = [c for c in self.contacts if query.lower() in c["name"].lower() or query in c["phone"]]
        self.listbox.delete(0, tk.END)
        if results:
            for contact in results:
                self.listbox.insert(tk.END, f"{contact['name']} - {contact['phone']}")
        else:
            self.listbox.insert(tk.END, "No contact found.")

    def update_contact(self):
        index = simpledialog.askinteger("Update", "Enter contact index (1, 2, ...):")
        if index is None or index < 1 or index > len(self.contacts):
            messagebox.showerror("Error", "Invalid index.")
            return

        contact = self.contacts[index - 1]
        name = simpledialog.askstring("Name", "Update name:", initialvalue=contact["name"])
        phone = simpledialog.askstring("Phone", "Update phone:", initialvalue=contact["phone"])
        email = simpledialog.askstring("Email", "Update email:", initialvalue=contact["email"])
        address = simpledialog.askstring("Address", "Update address:", initialvalue=contact["address"])

        self.contacts[index - 1] = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }
        save_contacts(self.contacts)
        self.view_contacts()
        messagebox.showinfo("Updated", "Contact updated successfully.")

    def delete_contact(self):
        index = simpledialog.askinteger("Delete", "Enter contact index to delete:")
        if index is None or index < 1 or index > len(self.contacts):
            messagebox.showerror("Error", "Invalid index.")
            return
        deleted = self.contacts.pop(index - 1)
        save_contacts(self.contacts)
        self.view_contacts()
        messagebox.showinfo("Deleted", f"Deleted contact: {deleted['name']}")

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBookApp(root)
    root.mainloop()
