#Make 10 conditional test, 5 should evaluate to true and 5 evaluate to false

age = 18
print('Is age = 18? I predict True')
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

print('\nIs age >= 5 and age <= 21? I predict True')
print(age >= 5 and age <= 21)
print('Is age >= 5 and age <= 12? I predict False')
print(age >= 5 and age <= 12)

print('\nIs age >= 5 or age <= 12? I predict True')
print(age >= 5 or age <= 12)
print('Is age <= 5 or age <= 12? I predict False')
print(age <= 5 and age <= 12)