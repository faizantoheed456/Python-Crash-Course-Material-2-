#Store the 5 names and their favourite language in a dictionary, make a list of people some
#of names should be the same as in dictionary and some should not, loop through the list of 
#peoples who already took the pool, compare them with dictionary, if they take print an 
#appropriate message, else print an appropriate message

favorite_languages = {
 'jen': 'python',
 'sarah': 'c',
 'edward': 'ruby',
 'phil': 'python',
}
lang_peoples = []
for lang in favorite_languages.keys():
    lang_peoples.append(lang)

peoples = ['faizan', 'ali', 'sarah', 'edward']

for people in peoples:
    if people in lang_peoples:
        print(f'{people.title()}, Thanks for joining the pool.')
    else:
        print(f'{people.title()}, Please submit your response.')