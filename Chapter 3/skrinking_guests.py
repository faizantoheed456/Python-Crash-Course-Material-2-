#From program(more_guests.py), print a message to tell that the new dining table is not arriving at 
# time and only two members are allowed, use pop() to remove members and apologize them, print a message to remaining 
#members they are still invited, and then use del to remove them and show the list is empty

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

#Current List : [faisal , ali , usman , arslan , rohan , faizan]

print("\nThe dining table is not arriving at time. Only two members can make it to party.")

guest_1 = guests.pop()
print(f"\nI apologize, {guest_1.title()} is not invited anymore.")
guest_2 = guests.pop()
print(f"I apologize, {guest_2.title()} is not invited anymore.")
guest_3 = guests.pop()
print(f"I apologize, {guest_3.title()} is not invited anymore.")
guest_4 = guests.pop()
print(f"I apologize, {guest_4.title()} is not invited anymore.")

#List after popping = [faisal , ali]
print(f"\nHello {guests[0].title()}, I hope you are doing well. I would like to invite you to a party.")
print(f"Hello {guests[1].title()}, I hope you are doing well. I would like to invite you to a party.")

del guests[0]
del guests[0]


print(guests) #Empty list