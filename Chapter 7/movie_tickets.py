#Ask the user to enter their age, then compare the age with different ages : if age is less
#than 3(free ticket), if the age is between 3 to 12($10 for each ticket) and if age is greater
# than 12($15 for ticket). do this by using a loop

prompt = '\n-----Welcome to ticket center-----\nEnter your age to find out whats your ticket prize.\n'
prompt += 'Enter quit when you are done.\n'

active = True
while active:
    age = input(prompt)
    
    
    if age.lower() == 'quit':
        active = False
    else:
        age = int(age)
        if age < 3:
            print('Ticket is free.')
        elif age > 3 and age < 12:
            print('$10 for each ticket.')
        else:
            print('$15 for each ticket.')