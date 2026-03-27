import unittest
from employee import Employee

class TestEmployee(unittest.TestCase):
    """Test for 'employee.py'"""
    
    def setUp(self):
        """Create a employee and a variables"""
        
        self.employee = Employee('tariq', 'maqsood', 50000)
        
    def test_give_default_raise(self):
        """Giving the default value to amount"""
        
        self.employee.give_raise()
        self.assertEqual(self.employee.anual_salary, 55000)
        
    def test_give_custom_raise(self):
        """Giving the custom value to amount"""
        
        self.employee.give_raise(10000)
        self.assertEqual(self.employee.anual_salary, 60000)
        
        
if __name__ == '__main__':
    unittest.main()