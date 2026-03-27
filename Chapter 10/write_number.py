#Ask the user about their favourite number and store it in a json file
import json

prompt = input('Enter your favourite number : ')
prompt = int(prompt)
file_name = 'fav_number.json'
with open(file_name, 'w') as f:
    json.dump(prompt, f)