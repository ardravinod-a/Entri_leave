import sqlite3
conn = sqlite3.connect('leave_final1.db')
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")
cursor.execute('''
               CREATE TABLE IF NOT EXISTS login (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               username TEXT NOT NULL UNIQUE,
               password TEXT NOT NULL,
               role TEXT CHECK(role IN ('user', 'admin')) NOT NULL DEFAULT 'user'
               )
               ''')
cursor.execute('''
                CREATE TABLE IF NOT EXISTS emp_profile (
                emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL,
                FOREIGN KEY (emp_id) REFERENCES login(id)
                )
                ''')
cursor.execute('''
               CREATE TABLE IF NOT EXISTS leave_reasons (
               leave_id INTEGER PRIMARY KEY AUTOINCREMENT,
               emp_id INTEGER,
               reason TEXT NOT NULL,
               no_of_days INTEGER NOT NULL,
               start_date TEXT NOT NULL,
               end_date TEXT NOT NULL,
               status TEXT DEFAULT 'Pending',
               description TEXT,
               FOREIGN KEY (emp_id) REFERENCES login(id)
               )
               ''')
def register_user(username, password, role='user'):
    cursor.execute('INSERT INTO login (username, password, role) VALUES (?, ?, ?)', (username, password, role))
    conn.commit()
    print("Registration successful!")

def login_user(username, password):
    cursor.execute('SELECT id, role FROM login WHERE username = ? AND password = ?', (username, password))
    user_data = cursor.fetchone()
    if user_data:
        return user_data  
    else:
        print("Login failed. Please check your username and password.")
        return None


def insert_login(username, password, role='user'):
    cursor.execute('INSERT INTO login (username, password, role) VALUES (?, ?, ?)', (username, password, role))
    conn.commit()
    print("Login details inserted successfully.")

def insert_leave_reason(emp_id, reason, no_of_days, start_date, end_date, status='Pending', description=None):
    cursor.execute('INSERT INTO leave_reasons (emp_id, reason, no_of_days, start_date, end_date, status, description) VALUES (?, ?, ?, ?, ?, ?, ?)', 
               (emp_id, reason, no_of_days, start_date, end_date, 'Pending', description))

    conn.commit()
    print("Leave reason inserted successfully.")

def view_leave_reasons():
    cursor.execute('SELECT * FROM leave_reasons')
    reasons = cursor.fetchall()
    for reason in reasons:
        print(reason)

def view_status(emp_id):
    cursor.execute('SELECT emp_id, status FROM leave_reasons')
    statuses = cursor.fetchall()
    for status in statuses:
        emp_id, status_text = status
        print(f"Employee ID: {emp_id}, Status: {status_text}")

def update_status(leave_id, status):
    cursor.execute('UPDATE leave_reasons SET status = ? WHERE leave_id = ?', (status, leave_id))

    conn.commit()
    print(f"Status for Employee ID  {leave_id} updated to {status}.")

def update_reasons(emp_id, reason, no_of_days, start_date, end_date):
    cursor.execute('''
                   UPDATE leave_reasons 
                   SET reason = ?, no_of_days = ?, start_date = ?, end_date = ? 
                   WHERE emp_id = ?
                   ''', (reason, no_of_days, start_date, end_date, emp_id))
    conn.commit()
    print("Leave reason updated successfully.")

def insert_emp_profile(emp_id, name, email, phone):
    cursor.execute('INSERT INTO emp_profile (emp_id, name, email, phone) VALUES (?, ?, ?, ?)', 
                   (emp_id, name, email, phone))
    conn.commit()
    print("Employee profile inserted successfully!")


def view_emp_profiles():
    cursor.execute('SELECT * FROM emp_profile')
    profiles = cursor.fetchall()
    for profile in profiles:
        print(profile)


def user_menu(emp_id):
    while True:
        print("\n User Menu ")
        print("1. Apply Leave")
        print("2. View My Leave Status")
        print("3. Logout")

        choice = input("Enter choice: ")
        if choice == "1":
            reason = input("Enter leave reason: ")
            no_of_days = int(input("Enter number of days: "))
            start_date = input("Enter start date (YYYY-MM-DD): ")
            end_date = input("Enter end date (YYYY-MM-DD): ")
            description = input("Enter description (optional): ")
            insert_leave_reason(emp_id, reason, no_of_days, start_date, end_date, description)
        elif choice == "2":
            view_status(emp_id)
        elif choice == "3":
            break
        else:
            print("Invalid choice!")

def admin_menu():
    while True:
        print("\n  Admin Menu ")
        print("1. View All Leave Requests")
        print("2. Update Leave Status")
        print("3. Logout")

        choice = input("Enter choice: ")
        if choice == "1":
            view_leave_reasons()
        elif choice == "2":
            leave_id = int(input("Enter Leave ID to update: "))
            new_status = input("Enter new status (Approved/Rejected): ")
            update_status(leave_id, new_status)
        elif choice == "3":
            break
        else:
            print("Invalid choice!")


def main():
    while True:
        print("\n Leave Management System ")
        print("1. Register User")
        print("2. Login")
        print("3. Add Employee Profile")
        print("4. View Employee Profiles")
        print("5. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            role = input("Enter role (user/admin): ")
            register_user(username, password, role)
        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            user = login_user(username, password)
            if user:
                user_id, role = user
                print(f"Login successful! Role: {role}")
                if role == "user":
                    user_menu(user_id)
                elif role == "admin":
                    admin_menu()
        elif choice == "3":
            emp_id = int(input("Enter Employee ID (same as login id): "))
            name = input("Enter name: ")
            email = input("Enter email: ")
            phone = input("Enter phone: ")
            insert_emp_profile(emp_id, name, email, phone)
        elif choice == "4":
            view_emp_profiles()
        elif choice == "5":
            print("Exiting...")
            conn.close()
            break
        else:
            print("Invalid choice!")
main()
conn.close() 
