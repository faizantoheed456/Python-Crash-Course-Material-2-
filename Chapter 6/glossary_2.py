#Store 10 python words and their meaning in a dictionary, print them out

python_glossary = {
    'upper()' : 'This method capitalizes all the letters stored in a variable.',
    'strip()' : 'This method removes all the right and left whitespaces from strings.',
    'append()' : 'This method adds a value at the very end of the list.',
    'sort()' : 'This method sorts the list permanently.',
    'range()' : 'This method generates the series of numbers.'
}

python_glossary['lower()'] = 'This method lowerize all the letters stored in a variable.'
python_glossary['pop()'] = 'This method returns the last item in the list.'
python_glossary['reverse()'] = 'This method reverse the list permanently.'
python_glossary['len()'] = 'This method returns the length/size of the list.'
python_glossary['del'] = 'This method deletes the item from the list permanently.'

for key , value in python_glossary.items():
    print(f"\n{key}:\n{value}")