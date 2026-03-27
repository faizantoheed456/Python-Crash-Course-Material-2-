#Storing three person info(first name , last name , age and city) in the dictionaries, make 
#a list of people storing these three dictionaries in a list, loop through the list and
#Print out every information
person = {
    'first_name' : 'Faizan',
    'last_name' : 'Toheed',
    'age' : 17,
    'city' : 'Lahore',
}
person_2 = {
    'first_name' : 'Arslan',
    'last_name' : 'Nazir',
    'age' : 19,
    'city' : 'Bure-Wala',
}
person_3 = {
    'first_name' : 'Ali',
    'last_name' : 'Rana',
    'age' : 21,
    'city' : 'Multan',
}

peoples = [person, person_2, person_3]

for people in peoples:
    for key , value in people.items():
        print(f'{key}: {value}')
    print("\n")