username = input("Choose a username: ")
password = input("Choose a password: ")

if len(password) >= 4:
    print("Registration successful!")
    print("Welcome", username)
else:
    print("Password must be at least 4 characters!")