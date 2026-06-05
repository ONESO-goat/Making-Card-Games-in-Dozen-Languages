from constraints import Constraints
import time
from config import database
from uuid import UUID
 
from teams import Teams




class User:
    def __init__(self, 
                 Id:UUID|str,
                 username:str,
                 password,
                 email:str|None, 
                 age:int|None):
        
        self.username_changes:int = 0
        self.id = Id
        self.new:bool = True
        self.username = username
        self.hp = password
        self.email = email
        self.age = age
        self.packs = 0
        self.is_rewards_member = False
        self.gold_card_points = 0
        self.owned_cards = []
        self.teams = Teams(self)
        
        
    def display_info(self):

        print(self.email)
        print(self.age)
        print(self.is_rewards_member)
        print(self.gold_card_points)
        return self
    
    def change_username(self, new_username:str):
        if self.username_changes >= Constraints.MAX_USERNAME_CHANGES:
            return False
        self.username_changes += 1
        self.username = new_username
        return self
    
    
    def add_pokemon_card(self, card):
        self.owned_cards.append(card)
        return self
    
    def remove_pokemon_card(self, card):
        self.owned_cards.remove(card)
        return self
    
    def get_cards(self):
        return self.owned_cards
    
    def pick_free_cards(self):
        from game_logic import GameFlow
        if not self.new:
            return
        print("Welcome to Pokemon Python card game")
        time.sleep(1)
        print("As an new commer, we want our user's to have a grea experience")
        time.sleep(1)
        print("As a thank you gift, grab a free 6 cards, on us!\n")
        time.sleep(1)
            
             
        cards_selected = 0
        picked_cards = []
        while cards_selected < Constraints.MAX_CARDS_PER_GAME:
            
            choice = GameFlow().get_cards(starters_only=True)
            if choice == "quit":
                return False
            
            picked_cards.append(choice)
            cards_selected += 1
            if input("add another?: ") not in ["y", 'yes', "1"]:
                break  
            continue
    
    def __dict__(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "age": self.age,
            "password": self.hp,
            "packs": self.packs,
            "is_rewards_member": self.is_rewards_member,
            "gold_card_points": self.gold_card_points,
            "owned_cards": self.owned_cards,
            "team": self.teams.__dict__()
        }
    def add_to_team(self, team:int, pokemon:dict):
        return self.teams.add_pokemon_to_team(team, pokemon)
            
            
    