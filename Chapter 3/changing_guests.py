#Adding a print call at the end of the program(invited_people.py) about the member who can't come to party, 
# change that member with someone else and print updated series of message to invite people

guests = ['ali', 'usman', 'rohan']

print(f"Hello {guests[0].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[1].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[2].title()}, I hope you are doing well. I would like to invite you to a party.")

guests[1] = 'arslan' #Changing the member no 2 with new member

print(f"\nHello {guests[0].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[1].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[2].title()}, I hope you are doing well. I would like to invite you to a party.")
