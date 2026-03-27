#Make a function that takes arbitrary no of arguments. Assume these arguments as the list 
# of items a person wants to add on sandwich after adding the items person wants print the 
#message with each item in function and call ths function atleast three times with different 
#number of arguments

def make_sandwich(*items):
    """Describing the formation of a custom sandwich """
    for item in items:
        print(f'{item.title()} is added in your sandwich.')

    print("\n")

make_sandwich('mayo', 'cabbage', 'patty')
make_sandwich('fried egg', 'ketchup')
make_sandwich('grilled chicken', 'mayo', 'onion rings')