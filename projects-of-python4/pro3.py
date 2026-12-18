correct_password = "1234"
for i in range(3):
    password = input("Enter Password: ")

    if password == correct_password:
        print("Login Successful")
        break
    else:
        print("Wrong Password")
else:
    print("Account Locked")
    