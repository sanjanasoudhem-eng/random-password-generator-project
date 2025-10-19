import tkinter as tk
from tkinter import messagebox
import string
import secrets


def generate_password():
    try:
        length = int(length_entry.get())
        if length < 4:
            messagebox.showwarning("Invalid Input", "Password length must be at least 4.")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for password length.")
        return

    char_pool = ""
    selected_sets = []

    if var_lower.get():
        selected_sets.append(string.ascii_lowercase)
        char_pool += string.ascii_lowercase
    if var_upper.get():
        selected_sets.append(string.ascii_uppercase)
        char_pool += string.ascii_uppercase
    if var_digits.get():
        selected_sets.append(string.digits)
        char_pool += string.digits
    if var_symbols.get():
        selected_sets.append(string.punctuation)
        char_pool += string.punctuation

    if not char_pool:
        messagebox.showwarning("No Selection", "Select at least one character type!")
        return

    # Ensure password includes at least one of each chosen type
    password_chars = [secrets.choice(char_set) for char_set in selected_sets]

    # Fill the remaining characters randomly
    remaining_length = length - len(password_chars)
    password_chars += [secrets.choice(char_pool) for _ in range(remaining_length)]

    # Shuffle for randomness
    secrets.SystemRandom().shuffle(password_chars)

    password = ''.join(password_chars)
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def copy_password():
    password = password_entry.get()
    if not password:
        messagebox.showinfo("Info", "No password to copy!")
        return
    root.clipboard_clear()
    root.clipboard_append(password)
    messagebox.showinfo("Copied", "Password copied to clipboard!")

def reset_fields():
    length_entry.delete(0, tk.END)
    length_entry.insert(0, "12")
    password_entry.delete(0, tk.END)
    var_lower.set(True)
    var_upper.set(True)
    var_digits.set(True)
    var_symbols.set(True)
    var_show.set(False)
    toggle_show()  # ensure hidden after reset

def toggle_show():
    # If var_show is True, show text; otherwise mask with '*'
    if var_show.get():
        password_entry.config(show='')
    else:
        password_entry.config(show='*')

# GUI Setup
root = tk.Tk()
root.title("🔐 Efficient Password Generator")
root.geometry("420x360")
root.config(bg="#f5f5f5")

# Title
tk.Label(root, text="Secure Password Generator", font=("Arial",10, "bold"), bg="#f5f5f5", fg="#333").pack(pady=10)

# Length input
tk.Label(root, text="Password Length:", bg="#f5f5f5", fg="#333").pack()
length_entry = tk.Entry(root, justify='center', font=("Arial", 12))
length_entry.insert(0, "12")
length_entry.pack(pady=5)

# Character type options
frame = tk.Frame(root, bg="#f5f5f5")
frame.pack(pady=10)

var_lower = tk.BooleanVar(value=True)
var_upper = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

tk.Checkbutton(frame, text="Lowercase (a-z)", variable=var_lower, bg="#f5f5f5").grid(row=0, column=0, sticky='w', padx=10)
tk.Checkbutton(frame, text="Uppercase (A-Z)", variable=var_upper, bg="#f5f5f5").grid(row=1, column=0, sticky='w', padx=10)
tk.Checkbutton(frame, text="Digits (0-9)", variable=var_digits, bg="#f5f5f5").grid(row=0, column=1, sticky='w', padx=10)
tk.Checkbutton(frame, text="Symbols (!@#...)", variable=var_symbols, bg="#f5f5f5").grid(row=1, column=1, sticky='w', padx=10)

# Buttons
tk.Button(root, text="Generate Password", command=generate_password, bg="#4CAF50", fg="white",
          font=("Arial", 11), width=20).pack(pady=10)

# Password entry (starts hidden)
password_entry = tk.Entry(root, font=("Consolas", 13), justify='center', width=30, show='*')
password_entry.pack(pady=5)

# Show/Hide checkbox
var_show = tk.BooleanVar(value=False)
show_cb = tk.Checkbutton(root, text="Show password", variable=var_show, command=toggle_show, bg="#f5f5f5")
show_cb.pack()

# Copy and Reset buttons
button_frame = tk.Frame(root, bg="#f5f5f5")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Copy", command=copy_password, bg="#2196F3", fg="white", width=10).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Reset", command=reset_fields, bg="#f44336", fg="white", width=10).grid(row=0, column=1, padx=5)

# Footer
tk.Label(root, text="Developed with 💻 Python & Tkinter", bg="#f5f5f5", fg="#666", font=("Arial", 9)).pack(side="bottom", pady=10)

root.mainloop()