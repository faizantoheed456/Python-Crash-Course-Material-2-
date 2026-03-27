#Make a class Restaurant which consits of two attributes and a default attributes(number_served)
#set the number_served to 0. Make 2 methods one method should describes restaurant and one
#should show the status that restaurant is opened.Make an instance restuarant and access the
#number_served with different value and show how many guests restaurant have served. then make a
#separate method that takes an attribute and call that method too. then make a method 
#increment_number_served that increments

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


my_rest = Restaurant('monal', 'mughali')

print(f'Restaurant name : {my_rest.restaurant_name.title()}')
print(f'Famous cuisine : {my_rest.cuisine_type.title()}')
my_rest.numbers_served = 23
print(f'Total no of customers that have been served: {my_rest.numbers_served}')
my_rest.descibes_restuarant()
my_rest.set_number_served(23)
my_rest.show_number_served()
my_rest.increment_number_served(23)
my_rest.show_number_served()
my_rest.open_restuarant()