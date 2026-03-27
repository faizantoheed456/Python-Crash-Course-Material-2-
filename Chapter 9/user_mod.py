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


class Admin(User):
    """This class describes the control of user"""

    def __init__(self, first_name, last_name, user_name, password, age):
        super().__init__(first_name, last_name, user_name, password, age)
        self.privileges = ['can add post', 'can delete post', 'can ban user']

    def show_privileges(self):
        """Displaying the privileges of admin"""
        print('\n-----Following are the features admin can do-----')
        for privil in self.privileges:
            print(f'-{privil}')
