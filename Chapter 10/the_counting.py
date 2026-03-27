#Write a program that reads a file and print out how much time the word 'the ' appears

file_name = 'json.txt'

with open(file_name) as f:
    contents = f.read()

the_count = contents.lower().count('the ')
print(f"The word 'the' appears {the_count} times in the '{file_name}'")
