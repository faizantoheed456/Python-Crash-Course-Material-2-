#Store the three country names and the rivers that runs through these countries.
#Print an apropriate message with key value pair, print the names of country and 
#Print the names of rivers

rivers_info = {
    'nile' : 'egypt',
    'amazon' : 'brazil',
    'niger' : 'nigeria',
}

for river , country in rivers_info.items():
    print(f"The {river.title()} runs through {country.title()}.")

print('\n-----Following are the rivers names-----')
for river in rivers_info.keys():
    print(f'{river.title()}')

print('\n-----Following are the countries names-----')
for country in rivers_info.values():
    print(f'{country.title()}')

