import tkinter as tk
from database import initialize_database
from login import LoginWindow
from signup import SignupWindow
from dashboard import DashboardWindow

class MainApp:
    def __init__(self, root):
        self.root = root
        # Initialize the database on startup
        initialize_database()
        self.show_login()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_window()
        LoginWindow(self.root, self.on_login_success, self.show_signup)

    def show_signup(self):
        self.clear_window()
        SignupWindow(self.root, self.show_login, self.show_login)

    def on_login_success(self, user_id, username):
        self.clear_window()
        DashboardWindow(self.root, user_id, username, self.show_login)

if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()
