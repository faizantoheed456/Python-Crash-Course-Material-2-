#Make a function with three parameters: first name , last name and aribitrary number of arguments
#that builds an dictionary, call the function with atleast 3 new key value pair and print the dictionary

def user_profile(first , last , **user_info):
    """Build an user profile as a dictionary"""
    user_info['first_name'] = first.title()
    user_info['last_name'] = last.title()
    return user_info

user = user_profile('faizan', 'toheed' , age=17, degree='Data science', city='Lahore')
print(user)