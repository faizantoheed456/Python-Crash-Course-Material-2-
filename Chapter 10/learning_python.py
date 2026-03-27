#Write the file about what you have learned so far in python. By using with open the file and read the contents
#three times

file_name = 'Learning_Python.txt'

#Method 1: Read the entire file
with open(file_name) as f:
    contents = f.read()
    
print(contents.rstrip())
print("\n")

#Method 2: Loop through the file object
with open(file_name) as f:
    for cont in f:
        print(cont.rstrip())

#Method 3:By storing the content in list and print the msg
with open(file_name) as f:
    lines = f.readlines()

print('\n-----Here is the content of the file-----')
for line in lines:
    print(line.rstrip())