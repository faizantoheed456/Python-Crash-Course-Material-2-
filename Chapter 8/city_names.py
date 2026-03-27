#Make a function that takes two parameters: one for city and one for country and format these
#both parameters. call these atleast 3 times

def city_country(city , country):
    """Formatting the city and country name"""
    city_info = f"{city.title()}, {country.title()}"
    return city_info

city_1 = city_country('lahore' , 'pakistan')
print(city_1)
city_2 = city_country('beijing' , 'china')
print(city_2)
city_3 = city_country('delhi' , 'india')
print(city_3)