from pokedex import Pokedex
from game_logic import GameFlow
from constraints import Occurrence, Constraints
import random


class Packs:
    
    def __init__(self) -> None:
        
        self.pokedex = Pokedex()
        
    def earn_pack(self, user):
        
        user.packs += 1
        
    def open_pack(self, user):
        if user.pack <= 0:
            return []
        pokes = []
        user.packs -= 1
        
        rarity, shiny = GameFlow().test_your_luck()
        for _ in range(5):
            pokes.append(self.random_pokemon(rarity=rarity, shiny=shiny))
        return pokes
    
    def random_pokemon(self, starter:bool=False, rarity:str|None=None, shiny:bool=False):
        if starter:
            return self.random_starter()
        return random.choice(self.pokedex.get_available_pokemon())
    
    def random_starter(self):
        return random.choice(self.pokedex.get_available_starters())
    
    
    