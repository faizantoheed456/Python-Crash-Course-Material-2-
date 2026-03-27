#Make a list of ordered sandwiches , make an empty list of finished sandwiches, move the 
#ordered sandwiches to finshed sandwiches as each sandwich is made at the end display the list\
# of sandwiches that have been made

ordered_sandwiches = ['tuna' , 'grilled cheese' , 'pastrami' , 'club' , 'roast beef']
finished_sandwiches = []

while ordered_sandwiches:
    sandwiches = ordered_sandwiches.pop()
    print(f'I made your {sandwiches.title()} sandwich')
    finished_sandwiches.append(sandwiches)

print('\n-----Finished orders-----')
for sandwich in finished_sandwiches:
    print(f"-{sandwich} sandwich")