from random import choice
def get_ticket(possibilities):
    ticket = []
    while len(ticket) < 4:
        pulled_item = choice(possibilities)
        if pulled_item not in ticket:
            ticket.append(pulled_item)
    return ticket
lottery_pool = [1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10 , 'A' , 'B' , 'C' , 'D' , 'E']
my_ticket = [1 , 'A' , 5 , 'D']
print(f"I bet on this ticket : {my_ticket}.")
print("Starting the drawing.......")
plays = 0
won = False
while not won:
    new_ticket = get_ticket(lottery_pool)
    plays += 1
    if( set(new_ticket) == set(my_ticket)):
        won = True
print("-----")
print("WE have a winner")
print("The winning ticket was {new_ticket}")
print(f"It took {plays} plays to win the lottery")