#Make a list of numbers from 1 to 10, if number is 6 to 10 add th else appropriate prefix and print each number

numbers = list(range(1,10))
for number in numbers:
    if number == 1:
        print(f'{number}st')
    elif number == 2:
        print(f'{number}nd')
    elif number == 3:
        print(f'{number}rd')
    else:
        print(f'{number}th')