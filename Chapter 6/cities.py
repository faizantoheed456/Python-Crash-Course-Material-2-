#Make a dictionary cities : 3 city names as keys and their population,country and fact in spearate
# dictionary for all three city keys. loop through the dictionary and print all the informnation
# stored in that dictionary

cities = {
    'lahore': {
        'country': 'Pakistan',
        'population': 13_004_135,
        'fact': 'Heart of Pakistan',
    }
    ,
    'karachi': {
        'country': 'Pakistan',
        'population': 20_382_881,
        'fact': 'City of lights',
    }
    ,
    'Delhi': {
        'country': 'India',
        'population': 35_000_000,
        'fact': 'Most polluted city',
    },
} 

for name , info in cities.items():
    print(f'Information of {name.title()}: ')
    for key , value in info.items():
        print(f"{key.title()} : {value}")
    print("\n")