import sys
import json
import random

TITLE = "Password Manager"
AUTHOR = "Magnetar15"
VERSION = 1.01



def add_account():
    while True:
        temp_username = input("Username: ").strip()
        if temp_username == "":
            print("Invalid username")
            continue
        else:
            break
    while True:
        temp_password = input("Password : ").strip()
        if len(temp_password) < 6:
            print("Invalid password")
            continue
        elif temp_password.isspace():
            print("Invalid password")
            continue
        else:
            break
    while True:
        temp_email = input("Email : ").strip()
        email_check_1 = False
        email_check_2 = False
        for i in temp_email:
            if i == "@":
                email_check_1 = True
            if i == ".":
                email_check_2 = True
        if email_check_1 and email_check_2:
            if len(temp_email) < 8:
                print("Invalid email")
                email_check_1 = False
                email_check_2 = False
                continue
            elif len(temp_email) > 35:
                print("Invalid email")
                email_check_1 = False
                email_check_2 = False
                continue
            elif temp_email.count("@") > 1:
                print("Invalid email")
                email_check_1 = False
                email_check_2 = False
                continue
            elif temp_email.count(".") > 4:
                email_check_1 = False
                email_check_2 = False
                continue
            else:
                break
        else:
            print("Invalid email")
            email_check_1 = False
            email_check_2 = False
            continue
    while True:
        print("""
        1. Game
        2. Email
        3. App
        4. Mobile App
        5. Mobile Game
        6. Other""")
        try:
            select = int(input("Select a category : "))
            if select == 1:
                temp_category = "Game"
                break
            elif select == 2:
                temp_category = "Email"
                break
            elif select == 3:
                temp_category = "App"
                break
            elif select == 4:
                temp_category = "Mobile App"
                break
            elif select == 5:
                temp_category = "Mobile Game"
                break
            elif select == 6:
                temp_category = "Other"
                break
        except ValueError:
            print("Insert a numeric value")
            continue
    while True:
        temp_id = random.randint(1000000,9999999)
        if temp_id in user["ID"]:
            continue
        else:
            break
    user["username"].append(temp_username)
    user["password"].append(temp_password)
    user["email"].append(temp_email)
    user["category"].append(temp_category)
    user["ID"].append(temp_id)
    print("Account added")
    print(f"{temp_username} - {temp_email} - {temp_category}")
    input("Press ENTER to continue")
    return

def see_accounts():
    global user
    if len(user["username"]) == 0:
        print("No accounts yet")
        input("Press ENTER to continue")
        return
    while True:
        for nr, (username, email, category, ID) in enumerate(zip(user["username"], user["email"], user["category"], user["ID"]),start=1):
            print(f"{nr}. {username} - {email} - {category}")
        try:
            option = int(input("Select an option : "))
            if option < 1 or option > len(user["ID"]):
                print("Invalid option")
                continue
            else:
                option = option - 1
                print(f"{user['username'][option]} - {user['email'][option]} - {user['category'][option]}")
                print(f"Password : {user['password'][option]}")
                input("Press ENTER to continue")
                return
        except ValueError:
            print("Insert a numeric value")
            continue

def search_account():
    if len(user["username"]) == 0:
        print("No accounts yet")
        input("Press ENTER to continue")
        return
    while True:
        print("""
        1. Search by Email
        2. Search by Username
        3. Search by ID""")
        try:
            select = int(input("Select an option : "))
            if select == 1:
                temp_email = input("Email : ").strip()
                if temp_email not in user["email"]:
                    print("No accounts using this email, please check your typing..")
                    continue
                else:
                    x = 1
                    for (username, email, category, ID) in sorted(zip(user["username"], user["email"], user["category"], user["ID"]),key=lambda x: x[1]):
                        if email == temp_email:
                            print(f"{x}. {username} - {email} - {category} - {ID}")
                            x += 1
                    input("Press ENTER to continue")
                    return
            elif select == 2:
                temp_username = input("Username : ").strip()
                if temp_username not in user["username"]:
                    print("No accounts using this username, please check your typing..")
                else:
                    x = 1
                    for (username, email, category, ID) in sorted(
                            zip(user["username"], user["email"], user["category"], user["ID"]), key=lambda x: x[0]):
                        if temp_username == username:
                            print(f"{x}. {username} - {email} - {category} - {ID}")
                            x += 1
                    input("Press ENTER to continue")
                    return
            elif select == 3:
                while True:
                    try:
                        temp_id = int(input("ID :"))
                        break
                    except ValueError:
                        print("Insert a numeric value")
                        continue
                if temp_id not in user["ID"]:
                    print("No accounts using this ID, please check your typing..")
                    continue
                for (username, email, category, ID) in zip(user["username"], user["email"], user["category"], user["ID"]):
                    if ID == temp_id:
                        print(f"{username} - {email} - {category} - {ID}")
                input("Press ENTER to continue")
                return
            else:
                print("Invalid option")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue

def delete_account():
    global user
    if len(user["username"]) == 0:
        print("No accounts yet")
        input("Press ENTER to continue")
        return
    while True:
        try:
            acc_id = int(input("ID : "))
            if acc_id not in user["ID"]:
                print("No accounts using this ID, please check your typing..")
                input("Press ENTER to continue")
                return
            else:
                for nr, id in enumerate(user["ID"]):
                    if acc_id == id:
                        temp_id = nr
                print(f"{user['username'][temp_id]} - {user['email'][temp_id]} - {user['category'][temp_id]}")
                choice = input("Are you sure you want to delete this account? (y/n)").strip().lower()
                if choice == "y":
                    user["username"].pop(temp_id)
                    user["email"].pop(temp_id)
                    user["category"].pop(temp_id)
                    user["password"].pop(temp_id)
                    user["ID"].pop(temp_id)
                    print("Account successfully deleted")
                    input("Press ENTER to continue")
                    return
                else:
                    print("Canceled")
                    input("Press ENTER to continue")
                    return
        except ValueError:
            print("Insert a numeric value")
            continue

def change_password():
    global user
    if len(user["username"]) == 0:
        print("No accounts yet")
        input("Press ENTER to continue")
        return
    while True:
        try:
            acc_id = int(input("ID : "))
            if acc_id not in user["ID"]:
                print("No accounts using this ID, please check your typing..")
                input("Press ENTER to continue")
                return
            else:
                for nr, id in enumerate(user["ID"]):
                    if acc_id == id:
                        temp_id = nr
                temp_password = input("Password : ")
                if temp_password == "":
                    print("Password cannot be empty")
                    continue
                elif len(temp_password) < 6:
                    print("Password must be at least 6 characters")
                    continue
                elif len(temp_password) > 35:
                    print("Password can't exceed 35 characters")
                    continue
                else:
                    user["password"][temp_id] = temp_password
                    print("Password successfully changed")
                    input("Press ENTER to continue")
                    return
        except ValueError:
            print("Insert a numeric value")
            continue

def filter_accounts():
    if len(user["username"]) == 0:
        print("No accounts yet")
        input("Press ENTER to continue")
        return
    while True:
        print("""
              Filter Accounts
        1. Filter by category \"Game\"
        2. Filter by category \"Email\"
        3. Filter by category \"App\"
        4. Filter by category \"Mobile App\"
        5. Filter by category \"Mobile Game\"
        6. Filter by category \"Other\"
        """)
        try:
            select = int(input("Select an option : "))
            if select == 1:
                x = 1
                print("Accounts in Category: Game")
                for username, email, category, id in zip(user["username"], user["email"], user["category"], user["ID"]):
                    if category == "Game":
                        print(f"{x}. {username} - {email} - {category} - {id}")
                        x += 1
                input("Press ENTER to continue")
                return
            elif select == 2:
                x = 1
                print("Accounts in Category: Email")
                for username, email, category, id in zip(user["username"], user["email"], user["category"], user["ID"]):
                    if category == "Email":
                        print(f"{x}. {username} - {email} - {category} - {id}")
                        x += 1
                input("Press ENTER to continue")
                return
            elif select == 3:
                x = 1
                print("Accounts in Category: App")
                for username, email, category, id in zip(user["username"], user["email"], user["category"], user["ID"]):
                    if category == "App":
                        print(f"{x}. {username} - {email} - {category} - {id}")
                        x += 1
                input("Press ENTER to continue")
                return
            elif select == 4:
                x = 1
                print("Accounts in Category: Mobile App")
                for username, email, category, id in zip(user["username"], user["email"], user["category"], user["ID"]):
                    if category == "Mobile App":
                        print(f"{x}. {username} - {email} - {category} - {id}")
                        x += 1
                input("Press ENTER to continue")
                return
            elif select == 5:
                x = 1
                print("Accounts in Category: Mobile Game")
                for username, email, category, id in zip(user["username"], user["email"], user["category"], user["ID"]):
                    if category == "Mobile Game":
                        print(f"{x}. {username} - {email} - {category} - {id}")
                        x += 1
                input("Press ENTER to continue")
                return
            elif select == 6:
                x = 1
                print("Accounts in Category: Other")
                for username, email, category, id in zip(user["username"], user["email"], user["category"], user["ID"]):
                    if category == "Other":
                        print(f"{x}. {username} - {email} - {category} - {id}")
                        x += 1
                input("Press ENTER to continue")
                return
            else:
                print("Invalid option")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue

def delete_all_data():
    global user
    user = {
        "username": [],
        "password": [],
        "email": [],
        "category": [],
        "ID": []
    }

def save_and_quit():
    global user
    with open("data.json", "w", encoding="utf-8") as data:
        json.dump(user, data, ensure_ascii=False, indent=4)
    sys.exit("See you soon")


def main_menu():
    print(TITLE)
    print("Made by", AUTHOR)
    print("Version : ", VERSION)
    while True:
        print("""
                1. Add Account
                2. See Accounts
                3. Search Account
                4. Delete Account
                5. Change account password
                6. Filter Accounts
                7. Delete ALL data
                0. Save & Quit
                """)
        try:
            select = int(input("Select an option : "))
            if select == 1:
                add_account()
                continue
            elif select == 2:
                see_accounts()
                continue
            elif select == 3:
                search_account()
                continue
            elif select == 4:
                delete_account()
                continue
            elif select == 5:
                change_password()
                continue
            elif select == 6:
                filter_accounts()
                continue
            elif select == 7:
                delete_all_data()
                continue
            elif select == 0:
                save_and_quit()
            else:
                print("Invalid option")
                continue
        except ValueError:
            print("Insert a numeric value")
            continue


if __name__ == "__main__":
    # LOAD DATA
    while True:
        try:
            with open("data.json", "r", encoding="utf-8") as data:
               user = json.load(data)
               data.close()
               break
        except FileNotFoundError:
            user = {
                "username": [],
                "password": [],
                "email": [],
                "category": [],
                "ID": []
            }
            break
    main_menu()
