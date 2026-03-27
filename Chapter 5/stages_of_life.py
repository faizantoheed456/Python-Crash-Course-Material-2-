#Write an if-elif-else chain : set a value to a variable age
#less than 2 : person is baby
#atleast 2 years but less than 4: person is a toddler
#atleast 4 years but less than 13: person is a kid
#atleast 13 years but less than 20: person is a teenager
#atleast 20 years but less than 65: person is an adult
#atleast 65 years: person is elder

age = 5

if age > 1 and age < 2:
    print('Person is a baby.')
elif age >= 2 and age < 4:
    print('Person is a toddler.')
elif age >= 4 and age < 13:
    print('Person is a kid.')
elif age >= 13 and age < 20:
    print('Person is a teenager.')
elif age >= 20 and age < 65:
    print('Person is an adult.')
elif age >= 65:
    print('Person is elder.')
else:
    print('Wrong input.')