#Login system simulation
#credentials -> username: admin | password: 1234
#5 attempts only
#keep asking until if username/password is incorrect,
#if 5 failed attempts - lock account

correct_username = "admin"
correct_password = "1234"

attempts = 0
max_attempts = 5

username = ""
password = ""

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "" or password == "":
        print("Username or password cannot be empty")
    elif not (username == correct_username and password == correct_password):
        print("Invalid username or password")
        attempts += 1
        print(f"Attempts left: {max_attempts - attempts}")
    else:
        print("Login successful")
        break
    

if(attempts == max_attempts):
    print("Account locked")

