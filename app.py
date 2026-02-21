import pyodbc
import streamlit as st
import hashlib

class DatabaseManager:
    def __init__(self):
        # Server='.' refers to your local SQL Server instance
        self.conn_str = (
            "Driver={SQL Server};"
            "Server=.;" 
            "Database=user_management_system;"
            "Trusted_Connection=yes;"
        )
    
    def get_connection(self):
        try:
            return pyodbc.connect(self.conn_str)
        except Exception as e:
            st.error(f"Database connection failed: {e}")
            return None

    def execute_query(self, query, params=None, is_select=False):
        conn = self.get_connection()
        if not conn: return None
        
        cursor = conn.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if is_select:
                columns = [column[0] for column in cursor.description]
                return [dict(zip(columns, row)) for row in cursor.fetchall()]
            else:
                conn.commit()
                return cursor.rowcount
        except Exception as e:
            st.error(f"SQL Error: {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    def create_user(self, username, password):
        hashed = hashlib.sha256(password.encode()).hexdigest()
        query = "INSERT INTO users (username, password) VALUES (?, ?)"
        return self.execute_query(query, (username, hashed))

    def verify_credentials(self, username, password):
        query = "SELECT password FROM users WHERE username = ?"
        results = self.execute_query(query, (username,), is_select=True)
        if results:
            stored_password = results[0]['password']
            hashed_input = hashlib.sha256(password.encode()).hexdigest()
            return stored_password == hashed_input
        return False

# --- UI FUNCTIONS ---
def show_welcome(username): # FIXED: Added parentheses and colon
    st.success(f"Welcome back, {username}!")
    st.balloons()
    if st.button("Log Out"):
        st.rerun()

# --- MAIN INTERFACE ---
db = DatabaseManager()

st.set_page_config(page_title="User System", page_icon="🔐")
st.title("User Management System")

tab1, tab2 = st.tabs(["Login", "Register"])

with tab1:
    u_login = st.text_input("Username", key="l_user")
    p_login = st.text_input("Password", type="password", key="l_pass")
    if st.button("Sign In"):
        if db.verify_credentials(u_login, p_login):
            show_welcome(u_login)
        else:
            st.error("Invalid Username or Password")

with tab2:
    u_reg = st.text_input("Choose Username", key="r_user")
    p_reg = st.text_input("Choose Password", type="password", key="r_pass")
    if st.button("Register"):
        if u_reg and p_reg:
            if db.create_user(u_reg, p_reg):
                st.success("Registration successful! You can now Login.")
            else:
                st.error("Registration failed. Username might be taken.")
        else:
            st.warning("Please fill in all fields.")