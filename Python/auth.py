from config import database
from user import User
import uuid
from argon2 import PasswordHasher


class Auth:
    def __init__(self):
        self.ph = PasswordHasher()
    
    def SignUp(self, username, password, email=None, age=None):
        print(f"\n\t\u2022Attempting to create account with username '{username}'...")
        kw = {
            "username": username,
            "email": email,
            "age": age
        }
        if not database.validate_auth_sequence(kw):
            print(f"\n\t\u2022Username '{username}' is already taken.")
            return False
        h = self.ph.hash(password)
        user = User(str(uuid.uuid4()), username, h, email, age)
        database.add_user(user)
        print(f"\n\t\u2022Account created successfully {username}, you can now login")
        return True
    
    def login(self, username, password):
        kw = {
            "username": username,
        }
        
        if database.confirm_users_existence(kw, "user"):
            return False
        user = database.pull_user(username=username)
        
        if not user:
            return False
        
        if not self.validate_password(password, user.get("password","")):
            return False
        return True
    
    def validate_password(self, password, hash):
        return self.ph.verify(hash, password)
    

        