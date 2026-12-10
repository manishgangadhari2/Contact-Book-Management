
import tkinter as tk
from tkinter import messagebox
import json
import os

FILE = "contacts.json"

def load_contacts():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {}

def save_contacts():
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()

    if not name or not phone:
        messagebox.showwarning("Warning", "Fill all details")
        return

    contacts[name] = phone
    save_contacts()
    show_contacts()
    clear()
    messagebox.showinfo("Success", "Contact Added!")

def show_contacts():
    contact_list.delete(0, tk.END)
    for name, phone in contacts.items():
        contact_list.insert(tk.END, name + " - " + phone)

def search_contact():
    name = name_entry.get().strip()
    if name in contacts:
        messagebox.showinfo("Contact", contacts[name])
    else:
        messagebox.showerror("Error", "Contact Not Found")

def update_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()

    if name in contacts and phone:
        contacts[name] = phone
        save_contacts()
        show_contacts()
        clear()
        messagebox.showinfo("Success", "Contact Updated!")
    else:
        messagebox.showerror("Error", "Contact Not Found")

def delete_contact():
    name = name_entry.get().strip()

    if name in contacts:
        del contacts[name]
        save_contacts()
        show_contacts()
        clear()
        messagebox.showinfo("Success", "Contact Deleted!")
    else:
        messagebox.showerror("Error", "Contact Not Found")

def clear():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

contacts = load_contacts()

root = tk.Tk()
root.title("Contact Book Management")
root.geometry("500x600")
root.configure(bg="#eaf2f8")

tk.Label(
    root,
    text="CONTACT BOOK",
    font=("Arial", 24, "bold"),
    bg="#eaf2f8",
    fg="#154360"
).pack(pady=20)

tk.Label(root, text="Contact Name",
         bg="#eaf2f8").pack()

name_entry = tk.Entry(root, width=35, font=("Arial", 12))
name_entry.pack(pady=5)

tk.Label(root, text="Phone Number",
         bg="#eaf2f8").pack()

phone_entry = tk.Entry(root, width=35, font=("Arial", 12))
phone_entry.pack(pady=5)

buttons = [
    ("Add Contact", add_contact),
    ("View Contacts", show_contacts),
    ("Search Contact", search_contact),
    ("Update Contact", update_contact),
    ("Delete Contact", delete_contact),
    ("Clear", clear)
]

for text, command in buttons:
    tk.Button(
        root,
        text=text,
        command=command,
        width=22,
        bg="#2874a6",
        fg="white",
        font=("Arial", 10, "bold")
    ).pack(pady=5)

contact_list = tk.Listbox(
    root,
    width=48,
    height=10,
    font=("Arial", 11)
)
contact_list.pack(pady=15)

show_contacts()

root.mainloop()
