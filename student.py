students = {}
logged_user = ""
logged = False

def register():
    global students
    print("--- Student Registration ---")

    username = input("Enter username: ")

    if username in students:
        print("Username already exists. Try another one.")
        return

    password = input("Enter password: ")
    name = input("Enter full name: ")
    age = input("Enter age: ")
    gender = input("Enter gender: ")
    email = input("Enter email: ")
    phone = input("Enter phone number: ")
    address = input("Enter address: ")
    course = input("Enter course: ")
    year = input("Enter year: ")
    dob = input("Enter date of birth: ")
    blood_group = input("Enter blood group: ")

    students[username] = {
        "password": password,
        "name": name,
        "age": age,
        "gender": gender,
        "email": email,
        "phone": phone,
        "address": address,
        "course": course,
        "year": year,
        "dob": dob,
        "blood_group": blood_group
    }

    print(f"Registration successful for {username}")


def login():
    global logged_user, logged
    print("--- Login ---")

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in students and students[username]["password"] == password:
        logged_user = username
        logged = True
        print(f"Login successful. Welcome {students[username]['name']}")
    else:
        print("Invalid username or password.")


def show_profile():
    global logged_user, logged

    if not logged:
        print("You must login first to view profile.")
        return

    print("--- Profile ---")
    profile = students[logged_user]

    for key, value in profile.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")


def update_profile():
    global logged_user, logged

    if not logged:
        print("Login first to update profile.")
        return

    print("--- Update Profile ---")
    profile = students[logged_user]

    for key in profile.keys():
        if key == "password":
            continue

        new_value = input(f"Enter new {key} (leave blank to keep current '{profile[key]}'): ")

        if new_value.strip() != "":
            profile[key] = new_value

    print("Profile updated successfully.")


def logout():
    global logged_user, logged

    if not logged:
        print("No user is currently logged in.")
    else:
        print(f"User {logged_user} has been logged out.")

    logged_user = ""
    logged = False


def terminate():
    print("Exiting program")
    exit()


def main():
    print("Welcome to LNCT Student System")

    while True:
        print('''
Choose option:
1. Registration
2. Login
3. Profile
4. Update profile
5. Logout
6. Main Menu
7. Exit
        ''')

        response = input("Select option (1/2/3/4/5/6/7): ")

        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == '6':
            continue 
        elif response == '7':
            terminate()
        else:
            print("Invalid choice. Please try again.")


main()
