

import time
import uuid
from datetime import datetime, timezone


class Cards:
    """Pokemon cards"""
    
    def __init__(self, user):
        self.cards:list[dict] = []
       
        """
            example:

                {
                    "name": charzard,
                    "health": 150,
                    "type": fire,
                    "level": 50, 
                    "mode": normal or mega or gigamax
                    "moves": [list of moves],
                    "date added": date added
                }
        
        """
        
        self.id = uuid.uuid4()   
        self.user = user
        self.date_added = datetime.now(timezone.utc)
        
    def add_card(self, card:dict):
        self.cards.append(card)
        
    def remove_card(self, card:dict):
        self.cards.remove(card)
    
    
    
    def __str__(self):
        return str(self.cards)