#Make two text files including the names of cats and dogs, print the content of these files 
#and locate one file to another folder and handle the error

file_names = ['cats.txt', 'dogs.txt']

for file_name in file_names:
    try:
        with open(file_name) as f:
            content = f.read()
    except FileNotFoundError:
        pass
    else:
        print(content.rstrip())