import sys

filePath = "./auth_data.txt"
user_pass_dict = {}

def register():
    print("Register a new user: ")
    username = input("Enter a username: ")
    password = input("Enter a password: ")
    user_pass_dict[username] = password
    writeData(username, password)
    print(f"User {username} registered successfully.")

def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    while(user_pass_dict[username] != password):
        print("Invalid username or password.")
        username = input("Enter your username: ")
        password = input("Enter your password: ")

    print(f"Welcome, {username}")


def readData():
    with open(filePath, 'a+') as file:
        file.seek(0)
        for line in file:
            username, password = line.strip().split(':')
            user_pass_dict[username] = password

def writeData(username, password):
    with open(filePath, 'a+') as file:
        file.write(f"{username}:{password}\n")

def main_menu():
    readData()
    while True:
        print("Welcome to the Authentication System")
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        user_selection = input("Select a menu option (1-3): ")
        
        if(user_selection == "1"):
            login()
        elif(user_selection == "2"):
            register()
        elif(user_selection == "3"):
            sys.exit()
        else:
            user_selection = input("Select a valid menu option (1-3): ")

if __name__ == "__main__":
    main_menu()