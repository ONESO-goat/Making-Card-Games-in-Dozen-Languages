from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class Move:
    name: str
    damage: int
    move_type: str
    effect: str | None = None
    special: bool = False


@dataclass
class Pokemon:
    name: str
    types: tuple[str, ...]
    moves: list[Move]
    health: int = 150
    level: int = 50
    mode: str = "normal"
    rarity: str = "common" # common, uncommon, rare, legendary, mythic
    shiny:bool = False
    date_added: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    fanited: bool = False


charizard = Pokemon(
    name="charizard",
    types=("fire", "flying"),
    moves=[
        Move("flamethrower", 80, "fire", "burn"),
        Move("fire spin", 50, "fire", "burn", special=True),
        Move("fire blast", 120, "fire", "burn", special=True),
        Move("fire punch", 60, "fire", "burn"),
    ],
)

gengar = Pokemon(
    name="gengar",
    types=("poison", "ghost"),
    moves=[
        Move("shadow ball", 90, "ghost"),
        Move("poison sting", 40, "poison", "poison"),
        Move("sludge bomb", 90, "poison", "poison", special=True),
        Move("lick", 30, "ghost"),
    ],
)

blastoise = Pokemon(
    name="blastoise",
    types=("water",),
    moves=[
        Move("water gun", 40, "water"),
        Move("hydro pump", 120, "water", special=True),
        Move("surf", 90, "water"),
        Move("bite", 60, "dark"),
    ],

)

venusaur = Pokemon(
    name="venusaur",
    types=("grass", "poison"),
    moves=[
        Move("razor leaf", 55, "grass"),
        Move("solar beam", 120, "grass", special=True),
        Move("vine whip", 45, "grass"),
        Move("poison powder", 0, "poison", "poison", special=True),
    ],
    
)

pikachu = Pokemon(
    name="pikachu",
    types=("electric",),
    moves=[
        Move("thunder shock", 40, "electric"),
        Move("thunderbolt", 90, "electric", special=True),
        Move("quick attack", 40, "normal"),
        Move("thunder", 120, "electric", special=True),
    ],
    
)

alakazam = Pokemon(
    name="alakazam",
    types=("psychic",),
    moves=[
        Move("confusion", 50, "psychic"),
        Move("psychic", 100, "psychic", special=True),
        Move("psybeam", 65, "psychic"),
        Move("recover", 0, "psychic", "heal", special=True),
    ],
)

machamp = Pokemon(
    name="machamp",
    types=("fighting",),
    moves=[
        Move("karate chop", 50, "fighting"),
        Move("submission", 80, "fighting"),
        Move("dynamic punch", 100, "fighting", "confuse"),
        Move("strength", 80, "normal"),
    ],
    rarity="rare"
)

snorlax = Pokemon(
    name="snorlax",
    types=("normal",),
    moves=[
        Move("body slam", 85, "normal", "paralyze"),
        Move("hyper beam", 150, "normal", special=True),
        Move("rest", 0, "psychic", "heal"),
        Move("headbutt", 70, "normal"),
    ],
)

dragonite = Pokemon(
    name="dragonite",
    types=("dragon", "flying"),
    moves=[
        Move("dragon claw", 80, "dragon"),
        Move("wing attack", 60, "flying"),
        Move("hyper beam", 150, "normal", special=True),
        Move("thunder punch", 75, "electric"),
    ],
    rarity="legendary"
)

lapras = Pokemon(
    name="lapras",
    types=("water", "ice"),
    moves=[
        Move("ice beam", 90, "ice", "freeze", special=True),
        Move("surf", 90, "water"),
        Move("body slam", 85, "normal", "paralyze"),
        Move("hydro pump", 120, "water", special=True),
    ],
)


POKEDEX = {
    pokemon.name: pokemon
    for pokemon in [
        charizard,
        gengar,
        blastoise,
        venusaur,
        pikachu,
        alakazam,
        machamp,
        snorlax,
        dragonite,
        lapras,
    ]
}




class Pokedex:
    def __init__(self):
        self.starters = POKEDEX
        self.pokedex = POKEDEX
        
    def create_pokemon(self, name:str, type:tuple):
        pass
    
    def getS(self, name:str):
        return self.starters.get(name, None)
    
    def get(self, name:str, shiny:bool=False):

        if shiny:
            shines = self.shiny_grab(name)
            return shines

        return self.pokedex.get(name, None)
    
    def get_available_starters(self):
        
        return [pokemon for pokemon in self.starters]
    
    def get_available_pokemon(self, rarity:str="common", _all:bool=False):
        
             
        if _all:
            return [pokemon for pokemon in self.pokedex.keys()]
        
        return [pokemon for pokemon in self.pokedex.keys() if self.pokedex[pokemon].rarity == rarity]
    
    def shiny_grab(self, pokemon_of_choice:str|None=None):
        shiny_versions = []
        try:
                for pokemon in self.pokedex.values():
                    pokemon.shiny = True
                    shiny_versions.append(pokemon)
                    pokemon.shiny = False
                if pokemon_of_choice is not None and pokemon_of_choice in shiny_versions:
                    return shiny_versions.index(shiny_versions.index(pokemon_of_choice))
                return shiny_versions
        except:
                # avoid scummy loopholes
                for pokemon in shiny_versions:
                    pokemon.shiny = False
                return []
    
if __name__ == "__main__":
    print(Pokedex().get_available_starters())
    print(Pokedex().get_available_pokemon())
    print(Pokedex().get("charizard"))
