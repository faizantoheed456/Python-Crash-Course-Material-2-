import json
def get_stored_favNum():
    filename = 'fav_number.json'
    try:
        with open(filename) as f:
            fav_num = json.load(f)
    except FileNotFoundError:
            return None
    else:
            return fav_num
        
def get_new_username():
    fav_num = input("Enter your favorite number : ")
    fav_num = int(fav_num)
    filename = 'fav_number.json'
    with open(filename , 'w') as f:
        json.dump(fav_num , f)
        return fav_num

def fav_num():
    fav_num = get_stored_favNum()
    if fav_num:
        print(f"I know your favourite number , It's {fav_num}.")
    else:
        fav_num = get_new_username()
        print("I will remember your favorite number.")
        
fav_num()