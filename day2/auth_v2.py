import sys
import bcrypt
import uuid
import time

filePath = "./auth_data_hash.txt"
logfile = "./auth.log"

class AuthServer:
    def __init__(self):
        self.user_pass_dict = readData()
        self.logs = readLogs()

    def register(self):
        print("Register a new user: ")
        username = input("Enter a username: ")
        while username in self.user_pass_dict:
            print("Username already exists. Please choose a different username.")
            username = input("Enter a username: ")

        password = bcrypt.hashpw(input("Enter a password: ").encode('utf-8'), bcrypt.gensalt())
        self.user_pass_dict[username] = password
        writeData(username, password)
        print(f"User {username} registered successfully.")

    def authenticate(self,username, password):
        if username not in self.user_pass_dict:
            return {
                "success": False,
                "message": "invalid_credentials."
            }
        
        authenticated = bcrypt.checkpw(password.encode('utf-8'), self.user_pass_dict[username])

        if authenticated:
            return {
                "success": True,
                "message": "login_successful."
            }
        else:
            return {
                "success": False,
                "message": "invalid_credentials."
            }

    def login(self):
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        result = self.authenticate(username, password)

        if result['success']:
            print(f"Welcome, {username}")
            writeLogs(time.time(), username, True, "User logged in successfully.")
        else:
            print("Invalid username or password.")
            writeLogs(time.time(), username, False, "Failed login attempt.")
    

def readData() -> dict:
    user_pass_dict = {}
    with open(filePath, 'a+') as file:
        file.seek(0)
        for line in file:                
            username, password = line.strip().split(':')
            user_pass_dict[username] = password.encode('utf-8')
    return user_pass_dict

def readLogs() -> dict:
    system_logs = {}
    with open(logfile, 'a+') as file:
        file.seek(0)
        for line in file:                
            id, timestamp, username, status, message = line.strip().split('|')
            system_logs[id] = {
                "timestamp": timestamp,
                "username": username,
                "status": status,
                "message": message
            }
    return system_logs

def writeLogs(timestamp, username, status, message):
    with open(logfile, 'a+') as file:
        file.write(f"{uuid.uuid4()}|{timestamp}|{username}|{status}|{message}\n")

def writeData(username, password):
    with open(filePath, 'a+') as file:
        file.write(f"{username}:{password.decode('utf-8')}\n")


def main_menu():
        server = AuthServer()
        while True:
            print("Welcome to the Authentication System")
            print("1. Login")
            print("2. Register")
            print("3. Exit")

            user_selection = input("Select a menu option (1-3): ")
            
            if(user_selection == "1"):
                server.login()
            elif(user_selection == "2"):
                server.register()
            elif(user_selection == "3"):
                sys.exit()
            else:
                user_selection = input("Select a valid menu option (1-3): ")

if __name__ == "__main__":
    main_menu()