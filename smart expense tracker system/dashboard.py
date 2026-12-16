import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import csv
from expenses import Expense, ExpenseManager

class DashboardWindow:
    def __init__(self, root, user_id, username, on_logout):
        self.root = root
        self.user_id = user_id
        self.username = username
        self.on_logout = on_logout
        
        self.root.title(f"Smart Expense Tracker - Dashboard ({self.username})")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f4f6f9")
        
        # Colors
        self.bg_color = "#f4f6f9"
        self.primary_color = "#2c3e50"
        self.accent_color = "#3498db"
        self.danger_color = "#e74c3c"
        self.success_color = "#2ecc71"
        self.warning_color = "#f39c12"

        self.setup_ui()
        self.refresh_data()

    def setup_ui(self):
        # Header Frame
        header_frame = tk.Frame(self.root, bg=self.primary_color, height=80)
        header_frame.pack(fill=tk.X)
        
        title_lbl = tk.Label(header_frame, text="Smart Expense Tracker", font=("Helvetica", 20, "bold"), bg=self.primary_color, fg="white")
        title_lbl.pack(side=tk.LEFT, padx=20, pady=20)
        
        # Date & Time display
        self.time_lbl = tk.Label(header_frame, text="", font=("Helvetica", 12), bg=self.primary_color, fg="white")
        self.time_lbl.pack(side=tk.RIGHT, padx=20, pady=20)
        self.update_time()

        logout_btn = tk.Button(header_frame, text="Logout", bg=self.danger_color, fg="white", font=("Helvetica", 10, "bold"), command=self.on_logout)
        logout_btn.pack(side=tk.RIGHT, padx=10, pady=25)

        # Main Content Frame
        content_frame = tk.Frame(self.root, bg=self.bg_color)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Left Column - Input Form & Budget
        left_col = tk.Frame(content_frame, bg=self.bg_color, width=300)
        left_col.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 20))

        self.setup_input_form(left_col)
        self.setup_budget_section(left_col)

        # Right Column - Data & Dashboard
        right_col = tk.Frame(content_frame, bg=self.bg_color)
        right_col.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.setup_analytics_section(right_col)
        self.setup_table_section(right_col)

    def update_time(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_lbl.config(text=now)
        self.root.after(1000, self.update_time)

    def setup_input_form(self, parent):
        frame = tk.LabelFrame(parent, text="Add New Expense", font=("Helvetica", 12, "bold"), bg=self.bg_color, padx=10, pady=10)
        frame.pack(fill=tk.X, pady=(0, 20))

        # Variables
        self.var_amount = tk.StringVar()
        self.var_category = tk.StringVar()
        self.var_date = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.var_payment = tk.StringVar()
        self.var_desc = tk.StringVar()

        categories = ["Food", "Shopping", "Travel", "Bills", "Entertainment", "Health", "Other"]
        payments = ["Cash", "Credit Card", "Debit Card", "UPI", "Bank Transfer"]

        # Fields
        tk.Label(frame, text="Amount (₹):", bg=self.bg_color).grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(frame, textvariable=self.var_amount).grid(row=0, column=1, sticky="ew", pady=5)

        tk.Label(frame, text="Category:", bg=self.bg_color).grid(row=1, column=0, sticky="w", pady=5)
        ttk.Combobox(frame, textvariable=self.var_category, values=categories, state="readonly").grid(row=1, column=1, sticky="ew", pady=5)

        tk.Label(frame, text="Date (YYYY-MM-DD):", bg=self.bg_color).grid(row=2, column=0, sticky="w", pady=5)
        tk.Entry(frame, textvariable=self.var_date).grid(row=2, column=1, sticky="ew", pady=5)

        tk.Label(frame, text="Payment Method:", bg=self.bg_color).grid(row=3, column=0, sticky="w", pady=5)
        ttk.Combobox(frame, textvariable=self.var_payment, values=payments, state="readonly").grid(row=3, column=1, sticky="ew", pady=5)

        tk.Label(frame, text="Description:", bg=self.bg_color).grid(row=4, column=0, sticky="w", pady=5)
        tk.Entry(frame, textvariable=self.var_desc).grid(row=4, column=1, sticky="ew", pady=5)

        # Add Button
        tk.Button(frame, text="Add Expense", bg=self.success_color, fg="white", font=("Helvetica", 10, "bold"), command=self.add_expense).grid(row=5, column=0, columnspan=2, pady=15, sticky="ew")

    def setup_budget_section(self, parent):
        frame = tk.LabelFrame(parent, text="Monthly Budget Setup", font=("Helvetica", 12, "bold"), bg=self.bg_color, padx=10, pady=10)
        frame.pack(fill=tk.X)

        self.var_budget = tk.StringVar()
        
        tk.Label(frame, text="Set Budget (₹):", bg=self.bg_color).grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(frame, textvariable=self.var_budget, width=15).grid(row=0, column=1, sticky="w", pady=5, padx=5)
        
        tk.Button(frame, text="Save", bg=self.accent_color, fg="white", command=self.save_budget).grid(row=0, column=2, sticky="ew", pady=5)

    def setup_analytics_section(self, parent):
        frame = tk.Frame(parent, bg=self.bg_color)
        frame.pack(fill=tk.X, pady=(0, 20))

        # Total Expense Card
        card1 = tk.Frame(frame, bg="white", bd=1, relief=tk.RAISED, padx=20, pady=15)
        card1.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        tk.Label(card1, text="Total Spent This Month", font=("Helvetica", 10), bg="white", fg="gray").pack()
        self.lbl_total_spent = tk.Label(card1, text="₹0.00", font=("Helvetica", 20, "bold"), bg="white", fg=self.primary_color)
        self.lbl_total_spent.pack()

        # Budget Card
        card2 = tk.Frame(frame, bg="white", bd=1, relief=tk.RAISED, padx=20, pady=15)
        card2.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        tk.Label(card2, text="Monthly Budget Limit", font=("Helvetica", 10), bg="white", fg="gray").pack()
        self.lbl_budget_limit = tk.Label(card2, text="₹0.00", font=("Helvetica", 20, "bold"), bg="white", fg=self.primary_color)
        self.lbl_budget_limit.pack()
        
        self.lbl_budget_status = tk.Label(card2, text="Status: OK", font=("Helvetica", 10), bg="white", fg=self.success_color)
        self.lbl_budget_status.pack()

    def setup_table_section(self, parent):
        frame = tk.Frame(parent, bg=self.bg_color)
        frame.pack(fill=tk.BOTH, expand=True)

        # Toolbar
        toolbar = tk.Frame(frame, bg=self.bg_color)
        toolbar.pack(fill=tk.X, pady=(0, 10))

        self.var_search = tk.StringVar()
        tk.Entry(toolbar, textvariable=self.var_search, width=30).pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(toolbar, text="Search", bg=self.accent_color, fg="white", command=self.search_expense).pack(side=tk.LEFT)
        tk.Button(toolbar, text="Clear Search", command=self.refresh_data).pack(side=tk.LEFT, padx=10)
        
        tk.Button(toolbar, text="Export CSV", bg=self.success_color, fg="white", command=self.export_csv).pack(side=tk.RIGHT)
        tk.Button(toolbar, text="Delete Selected", bg=self.danger_color, fg="white", command=self.delete_expense).pack(side=tk.RIGHT, padx=10)

        # Table (Treeview)
        cols = ("ID", "Amount", "Category", "Date", "Payment", "Description")
        self.tree = ttk.Treeview(frame, columns=cols, show="headings")
        
        # Define headings
        for col in cols:
            self.tree.heading(col, text=col)
            if col == "ID":
                self.tree.column(col, width=50, anchor=tk.CENTER)
            elif col == "Amount":
                self.tree.column(col, width=100, anchor=tk.E)
            elif col == "Date":
                self.tree.column(col, width=100, anchor=tk.CENTER)
            else:
                self.tree.column(col, width=150)

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def add_expense(self):
        try:
            amount = float(self.var_amount.get())
            if amount <= 0:
                raise ValueError("Amount must be positive.")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numeric amount.")
            return

        category = self.var_category.get()
        date = self.var_date.get()
        payment = self.var_payment.get()
        desc = self.var_desc.get()

        if not category or not date or not payment:
            messagebox.showerror("Missing Info", "Please fill all required fields (Category, Date, Payment).")
            return

        expense = Expense(self.user_id, amount, category, date, payment, desc)
        if ExpenseManager.add_expense(expense):
            messagebox.showinfo("Success", "Expense added successfully!")
            self.var_amount.set("")
            self.var_desc.set("")
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to add expense.")

    def delete_expense(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select an expense to delete.")
            return
            
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this record?"):
            item = self.tree.item(selected_item)
            exp_id = item['values'][0]
            
            if ExpenseManager.delete_expense(exp_id):
                messagebox.showinfo("Success", "Expense deleted.")
                self.refresh_data()
            else:
                messagebox.showerror("Error", "Failed to delete.")

    def search_expense(self):
        query = self.var_search.get().strip()
        if not query:
            self.refresh_data()
            return
            
        records = ExpenseManager.search_expenses(self.user_id, query)
        self.populate_table(records)

    def save_budget(self):
        try:
            limit = float(self.var_budget.get())
            if limit < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid budget amount.")
            return
            
        month_year = datetime.now().strftime("%Y-%m")
        if ExpenseManager.set_budget(self.user_id, month_year, limit):
            messagebox.showinfo("Success", "Budget updated.")
            self.refresh_data()

    def refresh_data(self):
        # Fetch expenses
        records = ExpenseManager.get_expenses(self.user_id)
        self.populate_table(records)
        
        # Update Analytics
        month_year = datetime.now().strftime("%Y-%m")
        total_spent = ExpenseManager.get_monthly_total(self.user_id, month_year)
        budget = ExpenseManager.get_budget(self.user_id, month_year)
        
        self.lbl_total_spent.config(text=f"₹{total_spent:.2f}")
        self.lbl_budget_limit.config(text=f"₹{budget:.2f}")
        self.var_budget.set(str(budget))
        
        # Budget Warning Logic
        if budget > 0:
            percentage = (total_spent / budget) * 100
            if total_spent > budget:
                self.lbl_budget_status.config(text=f"EXCEEDED ({percentage:.1f}%)", fg=self.danger_color)
                messagebox.showwarning("Budget Alert", "You have exceeded your monthly budget!")
            elif percentage >= 90:
                self.lbl_budget_status.config(text=f"Warning ({percentage:.1f}%)", fg=self.warning_color)
            else:
                self.lbl_budget_status.config(text=f"Safe ({percentage:.1f}%)", fg=self.success_color)
        else:
             self.lbl_budget_status.config(text="Budget not set", fg="gray")

    def populate_table(self, records):
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Insert new records
        for record in records:
            self.tree.insert("", tk.END, values=record)

    def export_csv(self):
        records = ExpenseManager.get_expenses(self.user_id)
        if not records:
            messagebox.showinfo("Export", "No data to export.")
            return
            
        filepath = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if filepath:
            try:
                with open(filepath, 'w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    writer.writerow(["ID", "Amount", "Category", "Date", "Payment Method", "Description"])
                    writer.writerows(records)
                messagebox.showinfo("Success", "Data exported successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export: {e}")
