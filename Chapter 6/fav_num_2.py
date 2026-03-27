#Make a dictionary containing 5 peoples names as key and their favourite number in list as values
# loop thorugh the dictionary and then print out everything

fav_nums = {
    'Ali' : [32,43,7,1,65],
    'Usman' : [24,36,78,0],
    'Rohan' : [14,11],
    'Arslan' : [9,67,10],
    'Faizan' : [27,30,33],
}

for names , numbers in fav_nums.items():
    print(f'Favourite numbers of {names.title()} are: ')
    for number in numbers:
        print(f'-{number}')