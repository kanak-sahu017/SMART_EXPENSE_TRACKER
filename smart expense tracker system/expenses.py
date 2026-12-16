from database import get_connection
import sqlite3

class Expense:
    """Class representing a single expense record."""
    def __init__(self, user_id, amount, category, date, payment_method, description):
        self._user_id = user_id # Encapsulated attributes
        self._amount = amount
        self._category = category
        self._date = date
        self._payment_method = payment_method
        self._description = description

    # Getters
    def get_details(self):
        return (self._user_id, self._amount, self._category, self._date, self._payment_method, self._description)

class ExpenseManager:
    """Class to manage expense operations in the database."""
    
    @staticmethod
    def add_expense(expense_obj):
        """Adds an expense to the database."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO expenses (user_id, amount, category, date, payment_method, description)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', expense_obj.get_details())
            conn.commit()
            conn.close()
            return True
        except sqlite3.Error as e:
            print(f"Error adding expense: {e}")
            return False

    @staticmethod
    def get_expenses(user_id):
        """Retrieves all expenses for a user."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT id, amount, category, date, payment_method, description FROM expenses WHERE user_id=? ORDER BY date DESC', (user_id,))
            records = cursor.fetchall()
            conn.close()
            return records
        except sqlite3.Error as e:
            print(f"Error fetching expenses: {e}")
            return []

    @staticmethod
    def delete_expense(expense_id):
        """Deletes an expense by ID."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM expenses WHERE id=?', (expense_id,))
            conn.commit()
            conn.close()
            return True
        except sqlite3.Error as e:
            print(f"Error deleting expense: {e}")
            return False

    @staticmethod
    def search_expenses(user_id, search_term):
        """Searches expenses by category or description."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = f"%{search_term}%"
            cursor.execute('''
                SELECT id, amount, category, date, payment_method, description 
                FROM expenses 
                WHERE user_id=? AND (category LIKE ? OR description LIKE ?)
                ORDER BY date DESC
            ''', (user_id, query, query))
            records = cursor.fetchall()
            conn.close()
            return records
        except sqlite3.Error as e:
            print(f"Error searching expenses: {e}")
            return []

    @staticmethod
    def set_budget(user_id, month_year, limit_amount):
        """Sets or updates a monthly budget for a user."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            # Check if exists
            cursor.execute('SELECT id FROM budgets WHERE user_id=? AND month_year=?', (user_id, month_year))
            record = cursor.fetchone()
            if record:
                cursor.execute('UPDATE budgets SET limit_amount=? WHERE id=?', (limit_amount, record[0]))
            else:
                cursor.execute('INSERT INTO budgets (user_id, month_year, limit_amount) VALUES (?, ?, ?)', (user_id, month_year, limit_amount))
            conn.commit()
            conn.close()
            return True
        except sqlite3.Error as e:
            print(f"Error setting budget: {e}")
            return False

    @staticmethod
    def get_budget(user_id, month_year):
        """Gets the budget limit for a specific month."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT limit_amount FROM budgets WHERE user_id=? AND month_year=?', (user_id, month_year))
            record = cursor.fetchone()
            conn.close()
            return record[0] if record else 0.0
        except sqlite3.Error as e:
            print(f"Error getting budget: {e}")
            return 0.0
            
    @staticmethod
    def get_monthly_total(user_id, month_year):
        """Calculates total expenses for a specific month (YYYY-MM)."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT SUM(amount) FROM expenses WHERE user_id=? AND date LIKE ?', (user_id, f"{month_year}%"))
            total = cursor.fetchone()[0]
            conn.close()
            return total if total else 0.0
        except sqlite3.Error as e:
            print(f"Error calculating monthly total: {e}")
            return 0.0
