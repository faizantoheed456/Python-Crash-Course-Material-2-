#Replace the word python with c in learning_python.py and print each line

file_name = 'learning_python.txt'

with open(file_name) as f:
    lines = f.readlines()

for line in lines:
    line = line.replace('Python', 'C')
    print(line.rstrip())