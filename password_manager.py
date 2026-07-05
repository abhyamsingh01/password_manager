import json
import os
from cryptography.fernet import Fernet

def load_key():
    if not os.path.exists("secret.key"):
        key = Fernet.generate_key()
        with open("secret.key", "wb") as key_file:
            key_file.write(key)
    return open("secret.key", "rb").read()

key = load_key()
fernet = Fernet(key)
FILE_NAME = "passwords.json"

def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f)

def load_data():
    if not os.path.exists(FILE_NAME):
        return {}
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def add_password(service, password):
    data = load_data()
    encrypted_pwd = fernet.encrypt(password.encode()).decode()
    data[service] = encrypted_pwd
    save_data(data)
    print(f" Password for {service} saved successfully!")

def get_password(service):
    data = load_data()
    if service in data:
        decrypted_pwd = fernet.decrypt(data[service].encode()).decode()
        print(f" Password for {service}: {decrypted_pwd}")
    else:
        print(" Service not found.")

if __name__ == "__main__":
    action = input("Kya karna hai? (add/view): ").lower()
    if action == "add":
        s = input("Service name: ")
        p = input("Password: ")
        add_password(s, p)
    elif action == "view":
        s = input("Service name: ")
        get_password(s)