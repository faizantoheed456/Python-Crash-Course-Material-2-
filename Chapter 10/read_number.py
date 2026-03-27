#The file number has a user favourite number in a file load the number and print an 
#appropriate message

import json
file_name = 'fav_number.json'
with open(file_name) as f:
    fav_num = json.load(f)
print(f'Your favourite number is {fav_num}')