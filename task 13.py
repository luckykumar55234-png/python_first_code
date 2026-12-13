
import json
from datetime import datetime

def signup():

    name = input("Enter name: ")

    if name.isalpha():
        print("Valid name")
    else:
        print("Invalid name")
        return

    age = int(input("Enter age: "))

    if age >= 18:
        print("Valid age")
    else:
        print("Invalid age")
        return

    email = input("Enter email: ")

    if "@" in email and "." in email:
        print("Valid email")
    else:
        print("Invalid email")
        return

    password = input("Enter password: ")

    if len(password) >= 6:
        print("Valid password")
    else:
        print("Password must be 6 characters")
        return

    data = {
        "name": name,
        "age": age,
        "email": email,
        "password": password,
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Signup Successful")


def login():

    email = input("Enter email: ")
    password = input("Enter password: ")

    with open("data.json", "r") as file:
        data = json.load(file)

    if email == data["email"] and password == data["password"]:
        print("Login Successful")
    else:
        print("Invalid email or password")


def search():

    name = input("Enter name: ")

    with open("data.json", "r") as file:
        data = json.load(file)

    if name == data["name"]:
        print("Search Successful")
        print(data)
    else:
        print("Name Not Found")


def menu():

    while True:

        print("1. Signup")
        print("2. Login")
        print("3. Search")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            signup()

        elif choice == "2":
            login()

        elif choice == "3":
            search()

        elif choice == "4":
            print("Thank You")
            break

        else:
            print("Invalid Choice")


menu()