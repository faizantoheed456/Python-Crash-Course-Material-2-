#Make a function that takes two argument and print the desired output

def make_tshit(shirt_size , shirt_msg):
    """Displaying information about a shirt"""
    print(f'The {shirt_size} size shirt has a message : {shirt_msg.title()}.')

make_tshit('medium' , 'my life my rules')
make_tshit('large' , shirt_msg='this is why we clash')