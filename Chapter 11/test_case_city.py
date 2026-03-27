import unittest
from modify_city_country import city_country

class CityTestCase(unittest.TestCase):
    """Test for 'city_country.py"""

    def test_city_country_name(self):
        """Do names like 'lahore, pakistan"""
        formatted_name = city_country('lahore', 'pakistan')
        self.assertEqual(formatted_name, 'Lahore, Pakistan')
    
    def test_city_country_population_name(self):
        """Do names like 'lahore, pakistan - population 5000000"""
        formatted_name = city_country('lahore', 'pakistan', '5000000')
        self.assertEqual(formatted_name, 'Lahore, Pakistan - population 5000000')

if __name__ == '__main__':
    unittest.main()