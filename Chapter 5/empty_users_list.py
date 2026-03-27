#Make sure the list is not empty, if it is print the appropriate message

usernames = []

if usernames:
    for username in usernames:
        print(f'Hello {username}, Thank for logging in!!')
else:
    print(f"We need users.")