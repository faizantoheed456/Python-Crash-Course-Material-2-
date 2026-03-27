#Write a code that add two numbers and use try except block to handle inncorrect inputs

num_1 = input("Enter a number: ")
num_2 = input("Enter another number: ")

try:
    num = int(num_1) + int(num_2)
except ValueError:
    print("You can't add strings.")
else:
    print('Sum : ',num)