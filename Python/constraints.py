from enum import IntEnum, Enum
import random

class Constraints(IntEnum):
    MIN_AGE = 18
    MAX_USERS = 100
    STARTING_POINTS = 0
    GOLD_CARD_BONUS = 200
    MAX_CARDS_PER_GAME = 6
    MAX_CARD_TIME = 360 # seconds - 6 minutes
    MAX_USERNAME_CHANGES = 3
    
    
class Occurrence(Enum):
    COMMON = 1
    UNCOMMON = 10
    RARE = 100
    LEGENDARY = 1000
    SHINY = 4096
    MYTHIC = 5000
    ULTRA = 65536

    def luck(self):
        return random.randint(1, self.value) == 1
    
if __name__ == "__main__":
    print(Occurrence.COMMON.luck())
    print(Occurrence.UNCOMMON.luck())
    print(Occurrence.RARE.luck())
    print(Occurrence.LEGENDARY.luck())
    print(Occurrence.SHINY.luck())
    print(Occurrence.MYTHIC.luck())
    print(Occurrence.ULTRA.luck())
