# Documentation and Viva Preparation Materials

## 1. Project Flowchart (Text Representation)
```text
Start
  │
  ▼
[Initialize Database]
  │
  ▼
[Show Login/Signup Screen] ◄──────┐
  │                               │
  ▼                               │ (Logout)
[Authenticate User]               │
  │ (Success)                     │
  ▼                               │
[Open Dashboard] ─────────────────┘
  │
  ├─► [Add Expense] ──► (Save to DB, Update Total)
  │
  ├─► [Set Budget] ──► (Save to DB, Check limits)
  │
  ├─► [Search/View] ──► (Query DB, Show in Table)
  │
  ├─► [Delete Expense] ──► (Remove from DB, Update Total)
  │
  └─► [Export CSV] ──► (Generate File)
```

## 2. ER Diagram (Text Representation)
```text
[USERS]
- id (PK)
- username (Text, Unique)
- password (Text)
   │
   │ 1
   │
   │ receives
   │
   ▼ M
[EXPENSES]
- id (PK)
- user_id (FK -> users.id)
- amount (Real)
- category (Text)
- date (Text)
- payment_method (Text)
- description (Text)

[BUDGETS]
- id (PK)
- user_id (FK -> users.id)
- month_year (Text)
- limit_amount (Real)
```

## 3. System Architecture
- **Presentation Layer (GUI):** `tkinter` module. Handles user inputs and displays data. (`login.py`, `dashboard.py`)
- **Business Logic Layer:** Python classes/methods handling data processing, calculations, and rules. (`expenses.py`)
- **Data Access Layer:** Direct database interaction, executing SQL queries safely. (`database.py`)
- **Storage Layer:** Local `expense_tracker.db` SQLite database file.

## 4. Sample Screenshots Design Description
- **Login Screen:** A clean window with a centered form. Fields for username and password. Two distinct buttons for Login (Green) and Sign Up (Blue).
- **Dashboard:** 
  - **Header:** Dark blue bar with the app title, current time, and a red Logout button.
  - **Left Sidebar:** Input form for adding expenses and setting the budget.
  - **Main Area:** Two top cards showing "Total Spent" and "Budget Limit" with color-coded status text (Green for Safe, Red for Exceeded). Below is a search bar and a multi-column data table (Treeview) showing the history.

## 5. Viva Questions and Answers

**Q1: Why did you choose SQLite for the database instead of MySQL?**
*Answer:* SQLite is serverless, lightweight, and requires no configuration. Since this is a desktop application intended to run locally without needing to set up a separate database server, SQLite is the perfect fit.

**Q2: What is Tkinter and why did you use it?**
*Answer:* Tkinter is the standard GUI library for Python. I used it because it is built into Python, requires no external dependencies to be installed, and provides all the necessary widgets (labels, entry boxes, treeview) to build a professional desktop app.

**Q3: How does the application handle a scenario where the budget is exceeded?**
*Answer:* When a user adds an expense, the system calculates the monthly total and compares it against the budget limit stored in the database. If it exceeds, a warning message box pops up, and the status text on the dashboard turns red to alert the user.

**Q4: Can you explain how Object-Oriented Programming (OOP) is used in this project?**
*Answer:* I have used classes for different windows (`LoginWindow`, `DashboardWindow`) and data models (`Expense`, `ExpenseManager`). I used Encapsulation by making expense attributes private (e.g., `_amount`) and accessing them via getters.

**Q5: What happens if a user enters letters instead of numbers for the expense amount?**
*Answer:* I have implemented Exception Handling. A `try-except` block catches the `ValueError` when trying to convert the input to a float, and displays a user-friendly error popup instead of crashing the program.

## 6. Internship Report Content Summary
- **Introduction:** Objective to track personal finances.
- **Problem Statement:** Manual tracking is prone to errors.
- **System Analysis:** Requirements gathering (GUI, DB, Logic).
- **Design:** Flowcharts, DB Schema (Users, Expenses, Budgets).
- **Implementation:** Details on Tkinter layout and SQLite integration.
- **Testing:** Validating inputs, database integrity, UI responsiveness.
- **Conclusion:** Successfully built a functioning application meeting all criteria.

## 7. PPT Presentation Content Strategy
- **Slide 1: Title** (Project Name, Name, Roll No.)
- **Slide 2: Introduction** (What is the project?)
- **Slide 3: Technologies Used** (Python, Tkinter, SQLite)
- **Slide 4: Key Features** (Auth, Add/View, Budget Alerts, Export)
- **Slide 5: Architecture / ER Diagram**
- **Slide 6: Snapshots** (Show login and dashboard)
- **Slide 7: Future Scope & Conclusion**
- **Slide 8: Q&A**
