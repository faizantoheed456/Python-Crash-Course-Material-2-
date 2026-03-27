#Make a list of pizza, copy that list, add a new item in original list, print each item from the original
#list , add a new item in the copied list and print each item from the copied list

my_fav_pizzas = ['fajita' , 'tikka' , 'pepperoni']
your_fav_pizzas = my_fav_pizzas[:]

my_fav_pizzas.append('crown crust')
print('My favourite pizza flavors: ')
for my_pizza in my_fav_pizzas:
    print(my_pizza.title())

your_fav_pizzas.append('malai boti')
print('\nYour favourite pizza flavors: ')
for your_pizza in your_fav_pizzas:
    print(your_pizza.title())
