#Make an empty dictionary, ask user their name and their fav place where they want to go
# add name as key and fav place as response , ask that person if they let other person to take poll
dream_vacation = {}
polling_active = True
while polling_active:
    name = input('Whats your name? ')
    vacation = input('If you like to go on one specific place for vacation What would you go? ')

    dream_vacation[name] = vacation

    polling = input('Would you like to allow us to take poll from another person?(yes/no) ')
    if polling.lower() == 'no':
        polling_active = False

print('\n-----Polling Responses-----')
for name , vacation in dream_vacation.items():
    print(f'{name.title()} : {vacation.title()}')