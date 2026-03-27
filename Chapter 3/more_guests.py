#Adding a print call at the end of the program(changing_guests.py) informing that i found a bigger dining table,
#Add new member at the begining of the list(insert), add new member at the middle of the list(insert),add new member at
#the end of the list(append) and print the new set of inviting messages

guests = ['ali', 'usman', 'rohan']

print(f"Hello {guests[0].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[1].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[2].title()}, I hope you are doing well. I would like to invite you to a party.")

guests[1] = 'arslan' #Changing the member no 2 with new member

print(f"\nHello {guests[0].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[1].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[2].title()}, I hope you are doing well. I would like to invite you to a party.")

print(f"\nI found a bigger dining table so i am inviting more people.")

guests.insert(0,'faisal') #List : [faisal , ali , arlsan , rohan]
guests.insert(2 ,'usman') #List : [faisal , ali , usman , arslan , rohan]
guests.append('faizan') #List : [faisal , ali , usman , arslan , rohan , faizan]

print(f"\nHello {guests[0].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[1].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[2].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[3].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[4].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[-1].title()}, I hope you are doing well. I would like to invite you to a party.")
