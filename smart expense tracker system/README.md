# Smart Expense Tracker System

## Project Overview
The Smart Expense Tracker System is a desktop graphical user interface (GUI) application built using Python, Tkinter, and SQLite. It provides users with a comprehensive tool to record, manage, and analyze their daily expenses. Features include secure user authentication, categorized expense logging, budget setting with warnings, and export capabilities.

## Features
- **User Authentication:** Secure Login and Signup system.
- **Add Expense:** Log expenses with Amount, Category, Date, Payment Method, and Description.
- **View Expense History:** Tabular display of all expenses.
- **Delete Expense:** Remove incorrect or unwanted entries.
- **Monthly Budget Setup:** Set a monthly budget limit.
- **Budget Alerts:** Automatic warnings when spending nears or exceeds the budget.
- **Search:** Quickly find expenses by category or description.
- **Export Data:** Export expense history to a CSV file.
- **Real-time Analytics:** Dashboard showing total spent vs budget.

## Technologies Used
- **Programming Language:** Python 3
- **GUI Framework:** Tkinter (Standard Python Library)
- **Database:** SQLite3 (Standard Python Library)
- **Concepts:** Object-Oriented Programming (OOP), Exception Handling, File I/O

## Installation Steps
1. Install Python 3.x on your system (Download from python.org).
2. Ensure `sqlite3` and `tkinter` are available (they usually come pre-installed with standard Python).
3. Download or Clone the project folder.

## How to Run
1. Open a terminal or command prompt.
2. Navigate to the project directory: `cd "path/to/smart expense tracker system"`
3. Run the main file:
   ```bash
   python main.py
   ```
4. The application will launch. Register a new user and log in to start tracking expenses.

## Future Scope
- Integration with external APIs for automatic bank transaction parsing.
- Graphical charts (Pie charts, Bar graphs) using `matplotlib`.
- Cloud database integration for multi-device sync.
- Mobile application counterpart.
