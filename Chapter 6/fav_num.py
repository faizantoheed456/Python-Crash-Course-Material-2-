#Storing 5 names with their favourite numbers in a dictionary. And print names with their fav
#numbers

fav_nums = {
    'Ali' : 32,
    'Usman' : 24,
    'Rohan' : 14,
    'Arslan' : 9,
    'Faizan' : 27,
}
print('\n-----Favourite numbers of Friends-----')
for key , value in fav_nums.items():
    print(f"{key.title()}: {value}")