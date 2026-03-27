#Make a class User which takes as many attributes as a profile required, and two method 
#one method should descirbes the user profile, and one method should greet user. Make some
#instances with different information and call the methods , add one more attribute login 
#atempts and set it to 0, then make a method increment_login_attempts and whenever user login
# increments by 1 and make a reset_login_attempts method too. call both methods 

class User:
    """A class which represents user profile"""
    
    def __init__(self, first_name, last_name, user_name, password, age):
        """Initializes the user profile attributes"""
        self.first_name = first_name
        self.last_name = last_name
        self.user_name = user_name
        self.password = password
        self.age = age
        self.login_attempts = 0
    
    def describes_user(self):
        """Describes the user profile"""
        print(f"Name: {self.first_name.title()} {self.last_name.title()}")
        print(f"Username: {self.user_name}")
        print(f"Password: {self.password}")
        print(f"Age: {self.age}")

    def increments_login_attempts(self):
        """Increment login attempt by 1"""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Reset login attempts to 0"""
        self.login_attempts = 0
    
    def greet_user(self):
        """Greet the user for signing in"""
        print(f"Thanks {self.user_name}, for signing in.\n")

user1 = User('faizan', 'toheed', 'faizan@273', 'F2024332', 17)
user1.describes_user()
user1.increments_login_attempts()
user1.increments_login_attempts()
user1.increments_login_attempts()
user1.increments_login_attempts()
user1.increments_login_attempts()
user1.greet_user()
print(f'User login history: {user1.login_attempts} times soo far')
user1.reset_login_attempts()
print(f'User login history: {user1.login_attempts} times soo far')
