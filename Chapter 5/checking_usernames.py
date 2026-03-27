#Making a list of 5 current users, make another list with new users(two of usernames exists already) , if the usernames
#is same print an appropriate message if no print an appropriate message

current_users = ['faizan272' , 'aliRana' , 'dominator' , 'assLane' , 'admin']
new_users = ['faizan272' , 'f2024' , 'nominator' , 'asslane' , 'boobiBhai']
current_users_lower = [user.lower() for user in current_users]

for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f'Sorry the username {new_user}, already exists. Choose any other username.')
    else:
        print(f'Thanks {new_user}, for signing in.')