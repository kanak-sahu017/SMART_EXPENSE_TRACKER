import tkinter as tk
from tkinter import messagebox
import sqlite3
from database import get_connection

class LoginWindow:
    def __init__(self, root, on_login_success, on_switch_to_signup):
        self.root = root
        self.root.title("Smart Expense Tracker - Login")
        self.root.geometry("400x500")
        self.root.configure(bg="#f0f2f5")
        self.on_login_success = on_login_success # Callback to open dashboard
        self.on_switch_to_signup = on_switch_to_signup # Callback to open signup

        self.create_widgets()

    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="Expense Tracker", font=("Helvetica", 24, "bold"), bg="#f0f2f5", fg="#333")
        title_label.pack(pady=40)

        # Frame for form
        form_frame = tk.Frame(self.root, bg="#ffffff", padx=20, pady=20, bd=1, relief=tk.RAISED)
        form_frame.pack(pady=10)

        # Username
        tk.Label(form_frame, text="Username", font=("Helvetica", 12), bg="#ffffff").pack(anchor="w")
        self.entry_username = tk.Entry(form_frame, font=("Helvetica", 12), width=25)
        self.entry_username.pack(pady=5)

        # Password
        tk.Label(form_frame, text="Password", font=("Helvetica", 12), bg="#ffffff").pack(anchor="w", pady=(10, 0))
        self.entry_password = tk.Entry(form_frame, font=("Helvetica", 12), width=25, show="*")
        self.entry_password.pack(pady=5)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="#ffffff")
        btn_frame.pack(pady=20)

        login_btn = tk.Button(btn_frame, text="Login", font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white", width=15, command=self.login)
        login_btn.pack(pady=10)

        signup_btn = tk.Button(btn_frame, text="Don't have an account? Sign Up", font=("Helvetica", 10, "underline"), bg="#ffffff", fg="#333", bd=0, command=self.on_switch_to_signup, cursor="hand2")
        signup_btn.pack(pady=5)

    def login(self):
        username = self.entry_username.get().strip()
        password = self.entry_password.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM users WHERE username=? AND password=?", (username, password))
            user = cursor.fetchone()
            conn.close()

            if user:
                user_id = user[0]
                messagebox.showinfo("Success", f"Welcome, {username}!")
                self.on_login_success(user_id, username)
            else:
                messagebox.showerror("Error", "Invalid username or password.")
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {e}")
