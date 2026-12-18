correct_username = 'admin'
correct_password = '1234'
for i in range(3):
    username = input('enter username:')
    password = input('enter password:')
    if username == correct_username and password == correct_password:
        print('login successful')
        break
    else:
        print('wrong username or password ')
else:
    print('account locked')
    