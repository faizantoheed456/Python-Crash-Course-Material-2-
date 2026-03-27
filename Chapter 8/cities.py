#Make a function that takes two parameters: city and a default value country , and display the
#message that 'this city is in this country' , call that function 3 times with different argument
#atleast one of it should not be in default value

def city_info(city , country='pakistan'):
    """Describing a city with its country name"""
    print(f"{city.title()} is in {country.title()}.")

city_info('lahore')
city_info('karachi')
city_info('moscow' , country='russia')