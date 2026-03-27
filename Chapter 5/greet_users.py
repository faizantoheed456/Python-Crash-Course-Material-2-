#Make a list of 5 usernames including admin. Loop through the loop if the username is admin print special message
#else greet users

usernames = ['faizan272' , 'aliRana' , 'dominator' , 'assLane' , 'admin']

for username in usernames:
    if username == 'admin':
        print('Hello admin, Welcome to our system. Would you like to review reports?')
    else:
        print(f'Hello {username}, Thank for logging in!!')