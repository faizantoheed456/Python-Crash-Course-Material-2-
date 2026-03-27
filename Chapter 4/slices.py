#Make a list of 10 items, slice the first three items, slice the middle three items and slice the last three items

numbers = list(range(1,11))

print("First three items in the list are : ")
print(numbers[:3])

print("\nMiddle three items in the list are : ")
print(numbers[3:6])

print("\nLast three items in the list are : ")
print(numbers[-3:])