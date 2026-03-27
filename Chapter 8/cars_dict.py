#Make a function with three parameters: manufacturer , modal name and aribitrary number of keyword arguments
#that builds an dictionary, call the function with atleast 2 new key value pair and print the dictionary

def build_car(manufacturer, modal_name, **car_info):
    """Store the car info as a dictionary"""
    car_info['manufacturer'] = manufacturer.title()
    car_info['modal_name'] = modal_name.title()
    return car_info

my_car = build_car('subaru', 'outback', color='blue', rental_status='Available')
print(my_car)