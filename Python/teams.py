import uuid
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from user import User



class Teams:
    def __init__(self, user:"User") -> None:
        self.id = uuid.uuid4()
        self.user = user
        self.teams:dict[int, list[dict]] = {
            1: [],
            2: [],
            3: []
        }
        """
        [
            1: {}, # will be auto generated with starters
            2: {},
            3: {}
        ]
        """
    # def add_team(self, team:dict):
    #     self.teams.append(team)
        
    # def remove_team(self, team:dict):
    #     self.teams.remove(team)
        
    def add_pokemon_to_team(self, team:int, pokemon:dict):
        if len(self.teams[team]) >= 6:
            return False
        self.teams[team].append(pokemon)
        return True
    
    def remove_pokemon_from_team(self, team:int, pokemon:dict):
        if pokemon not in self.teams[team]:
            return False
        self.teams[team].remove(pokemon)
        return True
    
    def create_team(self, team:int, pokemon:dict):
        # only 6 teams for now
        if len(self.teams) >= 6:
            print("Max teams reached")
            return False
        self.teams[team] = [pokemon]
        return True

    def auto_generate_team(self, pokes:list):
        for pokemon in pokes:
            self.teams[1].append(pokemon)
        return self.teams[1]
    
    def __dict__(self):
        return self.teams
    
    def __str__(self) -> str:
        return str(self.teams)
