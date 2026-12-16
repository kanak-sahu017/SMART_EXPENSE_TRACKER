import tkinter as tk
from tkinter import messagebox
import sqlite3
from database import get_connection

class SignupWindow:
    def __init__(self, root, on_signup_success, on_switch_to_login):
        self.root = root
        self.root.title("Smart Expense Tracker - Sign Up")
        self.root.geometry("400x550")
        self.root.configure(bg="#f0f2f5")
        self.on_signup_success = on_signup_success
        self.on_switch_to_login = on_switch_to_login

        self.create_widgets()

    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="Sign Up", font=("Helvetica", 24, "bold"), bg="#f0f2f5", fg="#333")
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
        
        # Confirm Password
        tk.Label(form_frame, text="Confirm Password", font=("Helvetica", 12), bg="#ffffff").pack(anchor="w", pady=(10, 0))
        self.entry_confirm_password = tk.Entry(form_frame, font=("Helvetica", 12), width=25, show="*")
        self.entry_confirm_password.pack(pady=5)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="#ffffff")
        btn_frame.pack(pady=20)

        signup_btn = tk.Button(btn_frame, text="Sign Up", font=("Helvetica", 12, "bold"), bg="#2196F3", fg="white", width=15, command=self.signup)
        signup_btn.pack(pady=10)

        login_btn = tk.Button(btn_frame, text="Back to Login", font=("Helvetica", 10, "underline"), bg="#ffffff", fg="#333", bd=0, command=self.on_switch_to_login, cursor="hand2")
        login_btn.pack(pady=5)

    def signup(self):
        username = self.entry_username.get().strip()
        password = self.entry_password.get().strip()
        confirm_password = self.entry_confirm_password.get().strip()

        if not username or not password or not confirm_password:
            messagebox.showerror("Error", "Please fill in all fields.")
            return
            
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Account created successfully! You can now login.")
            self.on_signup_success()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Username already exists. Choose another.")
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {e}")
