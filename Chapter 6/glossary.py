#Store 5 python words and their meaning in a dictionary, print them out

python_glossary = {
    'upper()' : 'This method capitalizes all the letters stored in a variable.',
    'strip()' : 'This method removes all the right and left whitespaces from strings.',
    'append()' : 'This method adds a value at the very end of the list.',
    'sort()' : 'This method sorts the list permanently.',
    'range()' : 'This method generates the series of numbers.'
}

for key , value in python_glossary.items():
    print(f"\n{key}:\n{value}")