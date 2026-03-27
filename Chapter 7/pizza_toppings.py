#Ask the user to enter the toppings they want to add on their pizza, use while loop to take 
#their response until the write 'quit'

print('Welcome to pizza station.')
print('Enter the toppings You would like to add on your Pizza.')
print('Enter Quit when you are done')

prompt = '' 
while prompt != 'quit':
    prompt = input('Enter topping : ')
    if prompt != 'quit':
        print(f'{prompt.title()} added on your pizza.')