class Restaurant:
    """A restaurant model which includes specific information about a restaurant"""
    
    def __init__(self, restaurant_name, cuisine_type):
        """Initializes the restaurant attributes"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.numbers_served = 0

    def descibes_restuarant(self):
        """Describes the restaurant"""
        print(f'\nThe {self.restaurant_name.title()} is famous for its {self.cuisine_type.title()} cuisine.')

    def set_number_served(self, num_ser):
        """Setting the total no of customers that have been served"""
        self.numbers_served = num_ser
    
    def increment_number_served(self, num_ser):
        """Increments the number of customers that have been served"""
        self.numbers_served += num_ser

    def show_number_served(self):
        """Display the message that how many number of customers have been served"""
        print(f"Total no of customers that have been served: {self.numbers_served}.")

    def open_restuarant(self):
        """Status of restuarant"""
        print(f'The {self.restaurant_name.title()} is opened now.')


class IceCreamStand(Restaurant):
    """A class that shows the details of icecream stand"""

    def __init__(self, restaurant_name, cuisine_type):
        """Initialize the icecream details"""
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ['strawberry', 'chocolate', 'vanilla']

    def show_flavors(self):
        """Displaying the icecream flavors"""
        print('\n-----Following are the flavors of ice cream that are available-----')
        for flavor in self.flavors:
            print(f'-{flavor.title()}')