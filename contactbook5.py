import tkinter as tk
from tkinter import ttk, messagebox
import json, os

DATA_FILE = "contacts_pro.json"


# ---------------------- DATA HANDLING ----------------------

def load_contacts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []


def save_contacts():
    with open(DATA_FILE, "w") as file:
        json.dump(contacts, file, indent=4)


contacts = load_contacts()


# ---------------------- UTILITY ----------------------

def refresh_table(query=""):
    for row in contact_table.get_children():
        contact_table.delete(row)

    for i, c in enumerate(contacts):
        if query.lower() in c["name"].lower() or query in c["phone"]:
            contact_table.insert("", tk.END, values=(c["name"], c["phone"], c["email"], c["address"]))


# ---------------------- POPUP FORM ----------------------

def open_form(mode, index=None):
    popup = tk.Toplevel(root)
    popup.geometry("420x350")
    popup.title("Add Contact" if mode == "add" else "Edit Contact")
    popup.resizable(False, False)

    title = tk.Label(popup, text="Contact Details", font=("Arial", 16, "bold"))
    title.pack(pady=10)

    frame = tk.Frame(popup)
    frame.pack(pady=10)

    labels = ["Name", "Phone", "Email", "Address"]
    entries = {}

    for i, label in enumerate(labels):
        tk.Label(frame, text=label, font=("Arial", 12)).grid(row=i, column=0, pady=6, padx=10)
        entry = tk.Entry(frame, width=35)
        entry.grid(row=i, column=1)
        entries[label.lower()] = entry

    # Load values for edit mode
    if mode == "edit":
        data = contacts[index]
        entries["name"].insert(0, data["name"])
        entries["phone"].insert(0, data["phone"])
        entries["email"].insert(0, data["email"])
        entries["address"].insert(0, data["address"])

    def save_form():
        name = entries["name"].get()
        phone = entries["phone"].get()
        email = entries["email"].get()
        address = entries["address"].get()

        if not name or not phone:
            messagebox.showerror("Error", "Name & Phone are required!")
            return

        new_data = {"name": name, "phone": phone, "email": email, "address": address}

        if mode == "add":
            contacts.append(new_data)
        else:
            contacts[index] = new_data

        save_contacts()
        refresh_table()
        popup.destroy()

    tk.Button(popup, text="Save Contact", width=20, font=("Arial", 12),
              command=save_form).pack(pady=15)


# ---------------------- BUTTON FUNCTIONS ----------------------

def add_contact():
    open_form("add")


def edit_contact():
    selected = contact_table.focus()
    if not selected:
        messagebox.showwarning("Select Contact", "Select a contact to edit.")
        return

    index = contact_table.index(selected)
    open_form("edit", index)


def delete_contact():
    selected = contact_table.focus()
    if not selected:
        messagebox.showwarning("Select Contact", "Select a contact to delete.")
        return

    index = contact_table.index(selected)
    confirm = messagebox.askyesno("Delete", "Are you sure you want to delete this contact?")
    if confirm:
        contacts.pop(index)
        save_contacts()
        refresh_table()


def search_now(event=None):
    refresh_table(search_entry.get())


# ---------------------- GUI DESIGN ----------------------

root = tk.Tk()
root.title("Pro Contact Book")
root.geometry("900x550")
root.resizable(False, False)

# Colors
BG1 = "#1f1f1f"      # Sidebar color
BG2 = "#f5f5f5"      # Main background
BTN = "#303030"      # Buttons
FG = "white"

# Sidebar
sidebar = tk.Frame(root, bg=BG1, width=200)
sidebar.pack(side=tk.LEFT, fill=tk.Y)

tk.Label(sidebar, text="📖 CONTACT BOOK", bg=BG1, fg="white",
         font=("Arial", 18, "bold")).pack(pady=20)

btn_style = {"bg": BTN, "fg": FG, "font": ("Arial", 13), "width": 16, "height": 1, "bd": 0}

tk.Button(sidebar, text="➕ Add Contact", command=add_contact, **btn_style).pack(pady=10)
tk.Button(sidebar, text="✏ Edit Contact", command=edit_contact, **btn_style).pack(pady=10)
tk.Button(sidebar, text="🗑 Delete Contact", command=delete_contact, **btn_style).pack(pady=10)
tk.Button(sidebar, text="❌ Exit", command=root.quit, **btn_style).pack(pady=10)

# Main Area
main_frame = tk.Frame(root, bg=BG2)
main_frame.pack(fill=tk.BOTH, expand=True)

# Search Bar
search_frame = tk.Frame(main_frame, bg=BG2)
search_frame.pack(pady=15)

tk.Label(search_frame, text="Search:", bg=BG2, font=("Arial", 12)).pack(side=tk.LEFT)
search_entry = tk.Entry(search_frame, width=40, font=("Arial", 12))
search_entry.pack(side=tk.LEFT, padx=10)
search_entry.bind("<KeyRelease>", search_now)

# Table
columns = ("Name", "Phone", "Email", "Address")
contact_table = ttk.Treeview(main_frame, columns=columns, show="headings", height=15)

for col in columns:
    contact_table.heading(col, text=col)
    contact_table.column(col, width=170)

contact_table.pack(pady=10)

refresh_table()

root.mainloop()
