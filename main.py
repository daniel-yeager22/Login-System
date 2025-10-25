import tkinter as tk
from tkinter import messagebox
import os



def register_user():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    
    if os.path.exists("users.txt"):
        with open("users.txt", "r") as f:
            for line in f:
                user, _ = line.strip().split(",")
                if user == username:
                    messagebox.showerror("Error", "Username already exists!")
                    return

   
    with open("users.txt", "a") as f:
        f.write(f"{username},{password}\n")

    messagebox.showinfo("Success", "Account created successfully!")
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

def login_user():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    if not os.path.exists("users.txt"):
        messagebox.showerror("Error", "No users found. Please register first.")
        return

    with open("users.txt", "r") as f:
        for line in f:
            user, pw = line.strip().split(",")
            if user == username and pw == password:
                messagebox.showinfo("Welcome", f"Login successful! Welcome, {username}!")
                return

    messagebox.showerror("Error", "Invalid username or password!")

def switch_to_register():
    title_label.config(text="Create Account")
    login_button.pack_forget()
    switch_register_button.pack_forget()
    register_button.pack(pady=10)
    switch_login_button.pack(pady=5)
    clear_entries()

def switch_to_login():
    title_label.config(text="User Login")
    register_button.pack_forget()
    switch_login_button.pack_forget()
    login_button.pack(pady=10)
    switch_register_button.pack(pady=5)
    clear_entries()

def clear_entries():
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)



root = tk.Tk()
root.title("Login System")
root.geometry("400x350")
root.resizable(False, False)
root.config(bg="#f2f2f2")


title_label = tk.Label(root, text="User Login", font=("Arial", 20, "bold"), bg="#f2f2f2", fg="#333")
title_label.pack(pady=20)


tk.Label(root, text="Username:", font=("Arial", 12), bg="#f2f2f2").pack()
username_entry = tk.Entry(root, width=30, font=("Arial", 12))
username_entry.pack(pady=5)

tk.Label(root, text="Password:", font=("Arial", 12), bg="#f2f2f2").pack()
password_entry = tk.Entry(root, width=30, font=("Arial", 12), show="*")
password_entry.pack(pady=5)


login_button = tk.Button(root, text="Login", command=login_user, bg="#4CAF50", fg="white", width=15, font=("Arial", 12))
login_button.pack(pady=10)

switch_register_button = tk.Button(root, text="Create New Account", command=switch_to_register, bg="#2196F3", fg="white", width=20)
switch_register_button.pack(pady=5)

register_button = tk.Button(root, text="Register", command=register_user, bg="#4CAF50", fg="white", width=15, font=("Arial", 12))
switch_login_button = tk.Button(root, text="Back to Login", command=switch_to_login, bg="#9C27B0", fg="white", width=20)


root.mainloop()
