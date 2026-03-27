#Asking the user to enter their name and then write the name in a file 

prompt = input("What's your name? ")

with open('user_data.txt', 'w') as f:
    f.write(f'Name: {prompt}')