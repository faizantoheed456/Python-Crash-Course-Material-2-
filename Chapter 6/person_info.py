#Storing a person info(first name , last name , age and city) in a dictionary and print
#each key value pair

person = {
    'first_name' : 'Faizan',
    'last_name' : 'Toheed',
    'age' : 17,
    'city' : 'Lahore',
}

print('\n-----Person information-----\n')
for key , value in person.items():
    print(f"{key}: {value}")