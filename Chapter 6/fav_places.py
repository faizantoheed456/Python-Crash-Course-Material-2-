#Make a dictionary with three people names as keys and one to three their favourite places 
#Print out everything

fav_places = {
    'faizan' : ['sakardu', 'paris'],
    'ali' : ['islamabad', 'multan'],
    'usman': ['canada', 'russia', 'italy'],
}

for names , places in fav_places.items():
    print(f'{names.title()} would like to visit these places : ')
    for place in places:
        print(f'-{place.title()}')