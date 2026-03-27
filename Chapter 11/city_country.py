#Write a function that takes two arguments city name and country name and format it 

def city_country(city, country):
    """Generates a formatted city country output"""
    city_country_name = f'{city.title()}, {country.title()}'
    return city_country_name