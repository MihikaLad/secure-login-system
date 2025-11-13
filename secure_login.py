import bcrypt
import json
import os

USER_FILE = "users.json"

# ---------- Utility Functions ---------- #

def load_users():
    """Load users from a JSON file."""
    if not os.path.exists(USER_FILE):
        return {}
    with open(USER_FILE, "r") as file:
        return json.load(file)

def save_users(users):
    """Save users to a JSON file."""
    with open(USER_FILE, "w") as file:
        json.dump(users, file, indent=4)

def hash_password(password):
    """Hash the password securely."""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(stored_password, provided_password):
    """Verify if a provided password matches the stored hash."""
    return bcrypt.checkpw(provided_password.encode('utf-8'), stored_password.encode('utf-8'))

# ---------- Main Features ---------- #

def register_user():
    users = load_users()
    username = input("Enter a username: ").strip()
    if username in users:
        print("⚠️ Username already exists! Try another.")
        return

    password = input("Enter a password: ").strip()
    if len(password) < 8:
        print("❌ Password too short! Use at least 8 characters.")
        return

    hashed = hash_password(password)
    users[username] = hashed
    save_users(users)
    print("✅ Registration successful! You can now log in.")

def login_user():
    users = load_users()
    username = input("Enter your username: ").strip()
    password = input("Enter your password: ").strip()

    if username not in users:
        print("❌ No such user found!")
        return

    if verify_password(users[username], password):
        print(f"✅ Login successful! Welcome, {username} 🎉")
    else:
        print("🚫 Incorrect password!")

def show_menu():
    print("\n🔐 Secure Login System")
    print("----------------------")
    print("1️⃣ Register")
    print("2️⃣ Login")
    print("3️⃣ Exit")

    choice = input("Enter choice: ").strip()
    if choice == "1":
        register_user()
    elif choice == "2":
        login_user()
    elif choice == "3":
        print("👋 Goodbye!")
        exit()
    else:
        print("❌ Invalid choice!")

# ---------- Main Program ---------- #

if __name__ == "__main__":
    print("=== Welcome to Secure Login System ===")
    while True:
        show_menu()
