#Make a list with 10 numbers and 5 letters. Ramdomly selects 4 numbers or letter and 
#print a message that any ticket matching these numbers or letters wins a lottery

from random import choice

ticket_label = [1, 5, 7, 9, 10, 15, 20, 32, 0, 78, 'a', 'e', 'i', 'o', 'u']
win_case = choice(ticket_label)
win_case2 = choice(ticket_label)
win_case3 = choice(ticket_label)
win_case4 = choice(ticket_label)

print('\n-----Following are the winning labels-----')
print(f'{win_case}, {win_case2}, {win_case3}, {win_case4}')