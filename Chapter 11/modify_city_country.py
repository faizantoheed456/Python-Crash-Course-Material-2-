#Write a function that takes two arguments city name and country name and format it 

def city_country(city, country, population=''):
    """Generates a formatted city country output"""
    if population:
        city_country_name = f'{city.title()}, {country.title()} - population {population}'
        return city_country_name
    else:
        city_country_name = f'{city.title()}, {country.title()}'
        return city_country_name