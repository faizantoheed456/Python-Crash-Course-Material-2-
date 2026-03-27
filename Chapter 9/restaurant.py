#Make a class Restaurant with two attribues: restaurant name and cuisine type, two methods: 
# one that describes restaurant and one that open restaurant. Make an instance of that 
#restaurant and pass the values and access the attributes from that instance and nethods too

class Restaurant:
    """A restaurant model which includes specific information about a restaurant"""
    def __init__(self, restaurant_name, cuisine_type):
        """Initializes the restaurant attributes"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def descibes_restuarant(self):
        """Describes the restaurant"""
        print(f'\nThe {self.restaurant_name.title()} is famous for its {self.cuisine_type.title()} cuisine.')

    def open_restuarant(self):
        """Status of restuarant"""
        print(f'The {self.restaurant_name.title()} is opened now.')


my_rest = Restaurant('monal', 'mughali')

print(f'Restaurant name : {my_rest.restaurant_name.title()}')
print(f'Famous cuisine : {my_rest.cuisine_type.title()}')

my_rest.descibes_restuarant()
my_rest.open_restuarant()