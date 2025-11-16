import re

def login(email, password):
    # Email validations
    if email is None:
        print("Email can't be null")
        return False
    
    if '@' not in email:
        print("Email must contain '@'")
        return False
    
    arr = email.split("@")

    username, domain = arr[0], arr[1]

    if len(username) < 5:
        print("Username must be at least 5 characters long")
        return False 

    if len(domain) == 0 or domain.isspace():
        print("Email must have a domain")
        return False 


    # Password validations
    if password is None:
        print("Password can't be null")
        return False
    
    if len(password) < 8:
        print("Password must be at least 8 characters long")
        return False
    
    # Upper and lower case
    if not re.match(r"^(?=.*[a-z])(?=.*[A-Z]).+$", password):
        print("Password must contain at least one uppercase and one lowercase letter")
        return False
    
    # Number
    if not re.match(r".*\d.*", password):
        print("Password must contain at least one digit")
        return False

    # Special character
    if not re.match(r"^(?=.*[^a-zA-Z0-9]).+$", password):
        print("Password must contain at least one special character")
        return False

    # Contains user
    if username.lower() in password.lower():
        print("Password cannot contain the username")
        return False
    

    print("Login successful")
    return True

