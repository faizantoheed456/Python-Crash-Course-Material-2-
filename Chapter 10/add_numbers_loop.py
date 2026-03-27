#Ask user to input two numbers in a while loop and use try, except block to handle error

print('Please enter q when you are done')

while True:

    num_1 = input('Enter a number : ')
    if num_1 == 'q':
        break

    num_2 = input('Enter another number : ')
    if num_2 == 'q':
        break
    try:
        num = int(num_1) + int(num_2)
    except ValueError:
        print('You cannot add strings')
    else:
        print("Sum: ",num)