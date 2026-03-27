#Make atleast 10 conditional test, 5 should evaluate to true and 5 evaluate to false

#Check equality and inequality between strings
name = 'faizan'
print("Is name = 'faizan'? I predict True.")
print(name == 'faizan')
print("Is name = 'ali'? I predict False.")
print(name == 'ali')
print("Is name != 'arslan'? I predict True.")
print(name != 'arslan')
print("Is name != 'faizan'? I predict False.")
print(name != 'faizan')

#Number comparison (checking equality , inequality , greater then, less than, greater then equal to , less than equal to)
age = 18
print('\nIs age = 18? I predict True')
print(age == 18)
print('Is age != 18? I predict False')
print(age != 18)

print('\nIs age > 15? I predict True')
print(age > 15)
print('Is age < 15? I predict False')
print(age < 18)

print('\nIs age >= 18? I predict True')
print(age >= 18)
print('Is age <= 10? I predict False')
print(age <= 10)

#Logical comparison
print('\nIs age >= 5 and age <= 21? I predict True')
print(age >= 5 and age <= 21)
print('Is age >= 5 and age <= 12? I predict False')
print(age >= 5 and age <= 12)

print('\nIs age >= 5 or age <= 12? I predict True')
print(age >= 5 or age <= 12)
print('Is age <= 5 or age <= 12? I predict False')
print(age <= 5 or age <= 12)

#Item is in list
names = ['faizan' , 'arslan' , 'ali']
print("\n'faizan' in names? I predict True")
print('faizan' in names)
print("'usman' in names? I predict False")
print('usman' in names)

#Item is not in list
places = ['lahore' , 'karachi' , 'peshawar']
print("\n'islamabad' not in places?I predict True.")
print('islamabad' not in places)
print("'karachi' not in places?I predict False.")
print('karachi' not in places)