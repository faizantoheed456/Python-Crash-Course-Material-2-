#Modify the make_shirt function by adding a default parameter a message I love python.
#Call the function with large and medium shirt and call function again with different message
#of any size shirt

def make_tshit(shirt_size , shirt_msg='i love python'):
    """Displaying information about a shirt"""
    print(f'The {shirt_size} size shirt has a message : {shirt_msg.title()}.')

make_tshit('large')
make_tshit('medium')
make_tshit('large' , 'Pan Cakes')