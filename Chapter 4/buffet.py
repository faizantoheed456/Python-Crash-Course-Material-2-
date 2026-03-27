#Make a tuple of 5 dishes a restaurant offers, print each item through a for loop, try to change a value in tuple
#replaces two item with different dishes and print all the menu again

dishes = ('biryani' , 'pulao' , 'karahi' , 'sandwich' , 'nihari')

print('----Restaurant menu----')
for dish in dishes:
    print(dish.title())

dishes = ('chane' , 'pulao' , 'qourma' , 'sandwich' , 'nihari')
print('\n----Restaurant menu----')
for dish in dishes:
    print(dish.title())
