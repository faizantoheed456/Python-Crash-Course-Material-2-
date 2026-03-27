#Ask the user why they are learning programming languages by using while 
# loop store each response in a while 

file_name = 'prog_lang.txt'

print("Please enter quit when you are done")

while True:

    response = input('Why you like programming? ')

    if response.lower() == 'quit':
        break

    with open(file_name, 'a') as f:
        f.write(f"{response}\n")