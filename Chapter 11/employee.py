class Employee:
    """Information related to an employee"""
    
    def __init__(self, first_name, last_name, anual_salary):
        """Initialize all the variables related to an employee"""
        
        self.first_name = first_name
        self.last_name = last_name
        self.anual_salary = anual_salary
        
    def give_raise(self, amount=5000):
        """Add raise amount in employee anual salary"""
        
        self.anual_salary += amount