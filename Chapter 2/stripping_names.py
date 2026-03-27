#Storing a name in a variable, including some whitespace characters at the beginning and end of the name, print 
# the name so the whitespace displays, then printing the name with rstrip, lstrip and strip function.

my_name = "\t\n  Faizan Toheed \n\t"
print('------Printing name without striping functions------')
print(my_name)
print('\n')

print('------Printing name with striping functions------')

print('1.By using rstrip method : ')
print(my_name.rstrip())

print('\n2.By using lstrip method : ')
print(my_name.lstrip())

print('\n3.By using strip method : ')
print(my_name.strip())
