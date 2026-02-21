import pyodbc  # Replaced mysql.connector for SQL Server compatibility
import streamlit as st
import hashlib
from datetime import datetime

class DatabaseManager:
    """
    Manages database operations for the User Management System using SQL Server.
    """
    
    def __init__(self):
        # Update 'DRIVER' to match your SQL Server version
        # Usually '{SQL Server}' or '{ODBC Driver 17 for SQL Server}'
        self.conn_str = (
            "Driver={SQL Server};"
            "Server=localhost;"
            "Database=user_management_system;"
            "Trusted_Connection=yes;" # Uses your Windows Login
        )
        self.connection = None
    
    def get_connection(self):
        try:
            if self.connection is None:
                self.connection = pyodbc.connect(self.conn_str)
            return self.connection
        except Exception as e:
            st.error(f"Database connection failed: {e}")
            return None

    def execute_query(self, query, params=None, is_select=False):
        conn = self.get_connection()
        if conn is None: return None
        
        # Use a cursor to execute commands
        cursor = conn.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if is_select:
                # Convert results to list of dictionaries to mimic original behavior
                columns = [column[0] for column in cursor.description]
                results = [dict(zip(columns, row)) for row in cursor.fetchall()]
                return results
            else:
                conn.commit()
                return cursor.rowcount
        except Exception as e:
            st.error(f"Query failed: {e}")
            return None
        finally:
            cursor.close()

    def create_user(self, username, password):
        hashed = hashlib.sha256(password.encode()).hexdigest()
        query = "INSERT INTO users (username, password) VALUES (?, ?)"
        result = self.execute_query(query, (username, hashed))
        return result is not None

    def get_user_by_username(self, username):
        query = "SELECT id, username, password, created_at, updated_at FROM users WHERE username = ?"
        results = self.execute_query(query, (username,), is_select=True)
        return results[0] if results else None

    def verify_credentials(self, username, password):
        user = self.get_user_by_username(username)
        if user:
            hashed_input = hashlib.sha256(password.encode()).hexdigest()
            if user['password'] == hashed_input:
                return user
        return None

# Initialize manager
db_manager = DatabaseManager()

# --- Streamlit UI Example ---
st.title("User Management System")

menu = ["Login", "Register"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Register":
    st.subheader("Create New Account")
    new_user = st.text_input("Username")
    new_pass = st.text_input("Password", type='password')
    if st.button("Register"):
        if db_manager.create_user(new_user, new_pass):
            st.success("Account created!")
        else:
            st.error("Registration failed.")

elif choice == "Login":
    st.subheader("Login Section")
    username = st.text_input("Username")
    password = st.text_input("Password", type='password')
    if st.button("Login"):
        user = db_manager.verify_credentials(username, password)
        if user:
            st.success(f"Welcome {username}")
        else:
            st.error("Invalid credentials.")