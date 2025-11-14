import hashlib
import getpass

password_manager = {}
# username:password (key:value)

def create_account():
    username = input("Enter your desired username: ")
    password = getpass.getpass("Enter your desired password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    password_manager[username] = hashed_password

def login():
    username = input("Enter username: ")
    password = getpass.getpass("Enter your password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if username in password_manager.keys() and password_manager[username] == hashed_password:
        print(f"Login Successful, welcome to our application {username}!")
    else:
        print("Invalid username or password.")
    
def main():
    while True:
        print()
        choice = input("Enter 1 to create an account, 2 to login, or q to quit: ").lower()
        if choice == "1":
            create_account()
        elif choice == "2":
            login()
        elif choice == "q":
            break
        else:
            print()
            print("Invalid choice, please try again!")
        
if __name__ == "__main__":
    main()