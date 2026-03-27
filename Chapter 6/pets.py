#Make 4 dictionaries representing animals store their kind and owner names , store these
#4 dictionaries in a list, and print out everything

cats = {
    'kind' : 'persian cat',
    'owner' : 'rohan',
}

dogs = {
    'kind' : 'pitbull',
    'owner' : 'usman',
}

parrots = {
    'kind' : 'australian parrot',
    'owner' : 'ali',
}

cows = {
    'kind' : 'german cow',
    'owner' : 'faisal',
}

pets = [cats, dogs, parrots, cows]

for pet in pets:
    for key , value in pet.items():
        print(f'{key.title()} : {value.title()}')
    print("\n")