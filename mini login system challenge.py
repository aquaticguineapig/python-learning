correct_username = 'timo'
correct_password = '991829'
attempts = 0

while attempts < 3:
    login_username = input('Enter username: ')
    login_password = input('Enter password: ')
    if login_username.lower() == correct_username:
        if login_password == correct_password:
            print('Access Granted!')
            break
        else:
            print('Access Denied')
            attempts += 1
    else:
        print('Access Denied')
        attempts += 1
print('Too many failed attempts, please try again later')
