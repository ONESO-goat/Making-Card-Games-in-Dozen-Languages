import json
import os
from uuid import UUID
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from user import User


class Database:
    def __init__(self):
        self.database = None
        """
        [
            {"users": [ list of users] },
            {"cards": [ list of cards] }
        ]
        
        
        """
        self.file_name = "python_database.json"
        
        
    def create(self):
        structure = {
            "users": [],
            "cards": [],
            "games": [],
            "teams":[]
        }
        
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                self.database = json.load(file)
        else:
            self.database = structure
            with open(self.file_name, "w") as file:
                json.dump(self.database, file, indent=4)
                
    def load(self):
        try:
            with open(self.file_name, 'r') as file:
                self.database = json.load(file,indent=4)  
            return self.database 
        except:
            self.create() 
            
    def commit(self):
        with open(self.file_name, "w") as file:
            json.dump(self.database, file, indent=4)
            
    def pull_user(self, username:str="", Id:str|UUID="")->"User|None":
            if not username and not Id:
                return None
            if self.database is None:
                self.create()
                self.load()
                
            for user in self.database["users"]:
                if Id:
                    if user["id"] == Id:
                        return user
                if username:
                    if user["username"] == username:
                        return user
            return None
        
        
        
    def id_in_database(self, user:"User")->bool:
        if not user:
            return False

        if user.id not in self.database["users"]:
            return False
        return True
    
    def username_in_database(self, username:str)->bool:
        if not username:
            return False
        print(f"Checking if username '{username}' is in database...")
        for user in self.database["users"]:
            if username in user["username"]:
                return True
        return False
    
    def email_in_database(self, email:str)->bool:
        if not email:
            return False

        for user in self.database["users"]:
            if user["email"] == email:
                return True
        return True
    
    def confirm_users_existence(self, info:str|dict, what_to_pull: str)->bool:
        
        if not info:
            return False
        grab = {
            "user":self.pull_user,
            "username": self.username_in_database,
            "email": self.email_in_database,
            "all": True
        }
        
        if what_to_pull not in grab.keys():
            print(f"'{what_to_pull}' is not a valid option")
            return False
        
        if what_to_pull == "all" and isinstance(info, dict):
            self.username_in_database(info.get("username", ""))
            
            if info.get("email", ""):
                self.email_in_database(info.get("email", ""))
            return True
        
        return grab[what_to_pull](info)
        
    def validate_auth_sequence(self,*args, **kwargs):

        test= set([
            self.username_in_database(kwargs.get("username", "")),
            self.email_in_database(kwargs.get("email", ""))
            ]) == set([False])
        print(f"\n\t\u2022 Validation result: {test}")
        return test
        
    
    def pull_card(self, card)->bool:
        if not card:
            return False

        if  card not in self.database["cards"]:
            return False
        return True
    
    def add_user(self, user:"User")->bool:
        if not user:
            return False
        
        if self.id_in_database(user):
            return False
        print(f"Adding user '{user.username}' to database...")
        self.database["users"].append(user.__dict__())
        self.commit()
        return True
    
    def __str__(self):
        return str(self.database)
    
    
database = Database()
database.load()
