import uuid
import time
from config import database
from auth import Auth
from constraints import Occurrence
import random
from pokedex import Pokedex

class GameFlow:
    def __init__(self):
        self.auth = Auth()
        self.id = uuid.uuid4()
        self.battle_type = None
        self.pokemon_levels = None
        self.pokemon_amount_per_team = None
        self.pokemon_used_in_battle:list[str] = []
        self.game_started:bool = False
        self.game_ended = False
        self.user1 = None
        self.user2 = None
        self.winner = None
        self.game_ended_early = False
        self.timer = 0
    
    def game(self):
        self.get_auth()
        self.game_type_loop()
        self.game_loop()
        
    def close_game(self):
        print("Game now closing, data saved")
    
    def test_your_luck(self):
        shiny = Occurrence.SHINY.luck()
        if Occurrence.UNCOMMON.luck():
            return "uncommon", shiny
        elif Occurrence.RARE.luck():
            return "rare",shiny
        elif Occurrence.LEGENDARY.luck():
            return "legendary",shiny
        elif Occurrence.MYTHIC.luck():
            return "mythic",shiny
        elif Occurrence.ULTRA.luck():
            return "ultra",shiny
        else:
            return "common",shiny
        
    def get_cards(self,starters_only:bool):
        """get pokemon cards"""
        poke = Pokedex().get_available_starters() if starters_only else Pokedex().get_available_pokemon()
        
        while True:
            print(f"\navailable Pokemon (q to quit): {poke}\n")
            choice = input("pick: ")
            choice = choice.lower().strip()
            
            if choice in ["q", "quit", "exit", "0", "no", "stop"]:
                return "quit"
            
            if choice in poke:
                return Pokedex().getS(choice) if starters_only else Pokedex().get(choice)
            
            print("Invalid choice, try again\n")
            continue
        
             
    def get_user_loop(self, user_number:int):
        username = input(f"Player {user_number} username: ")
        if username in ['signup', 'register', 'create account']:
                    print("Redirecting to sign up...")
                    time.sleep(1)
                    username = self.make_account_loop()
                    if not username:
                        return None
                    
                    time.sleep(2)
        if not database.username_in_database(username):
            print("Invalid username, type 'signup' to create an account")
            return None
                    
                
        while True:
            password = input(f"Player {user_number} password: ")
            if not self.auth.login(username, password):
                print("Invalid email")
                return None
                        
            return database.pull_user(username=username)
        
    def make_account_loop(self):
        print("Let's create your account (q to quit)")
        while True:
            username = input("Username: ")
            if username.lower() in ['q', 'quit']:
                return
            if database.username_in_database(username):
                print("Username already exists, try again")
                continue
            
            password = input("Password: ")
            email = input("Email (optional): ")
            age = input("Age (optional): ")
            
            try:
                self.auth.SignUp(username, password, email, age)
                print(f"Account created successfully {username}, you can now login")
                return username
            except Exception as ex:
                print(f"Error creating account:\n\t\u2022 {ex}")
                continue                
    def get_auth(self):
        while not self.game_started:
            
                user1 = self.get_user_loop(1)
                
                    
                if user1 is None:
                    continue
                
                user2 = self.get_user_loop(2)
                
                
                if user2 is None:
                    continue
                
                self.user1 = user1
                self.user2 = user2
                self.game_started = True
                
    def game_type_loop(self):
        if not self.user1 or not self.user2:
            return
        whos_picking = random.choice([self.user1["username"], self.user2["username"]])
        
        MAX_SWITCHES = 3
        switch_count = 0
        
        MAX_BATTLE_TYPE_PICKING = 3
        battle_type_switch_count = 0
        
        while True:
            while True:
                if self.choices(f"'{whos_picking}' will be picking the rules, switch?"):
                    switch_count += 1
                    if switch_count >= MAX_SWITCHES:
                        print(f"'{random.choice([self.user1.username, self.user2.username])}' will be picking the rules")
                        break
                    whos_picking = self.user1.username if whos_picking == self.user2.username else self.user2.username
                    break
                break
            
            while True:  
                if battle_type_switch_count >= MAX_BATTLE_TYPE_PICKING:
                        self.battle_type = "single"
                        print("Battle will be single")
                        break
                    
                picking = input("single battle (0) or double battle (1)?")
                if picking in ['1', 'double', '2']:
                    battle_type_switch_count+=1
                    self.battle_type = "double"
                        
                elif picking in ['0', 'single', '1']:
                    battle_type_switch_count+=1
                    self.battle_type = "single"
                else:
                    battle_type_switch_count += 1
                    
                    print("Invalid choice, try again")
                    
                if self.choices("Switch battle type?"):
                    continue
                break
            # game now starts
            break
            
            
                    
    def game_loop(self):
        if not self.user1 or not self.user2:
            return
        info = self.users_picking_pokemon()
        if not info:
            return
        user1_pokemon = info[self.user1["username"]]
        user2_pokemon = info[self.user2["username"]]
        self.pokemon_used_in_battle.extend([user1_pokemon["name"], user2_pokemon["name"]])
        if not user1_pokemon or not user2_pokemon:
            return
        # battle loop
        while not self.game_ended:
            
            move = self.battle_loop(self.user1["username"], user1_pokemon)
            if not move:
                self.handle_leaver(self.user1["username"])
                return
            damage = move["damage"]
            user2_pokemon["hp"] -= damage
            if user2_pokemon["hp"] <= 0:
                self.user2["teams"].remove(user2_pokemon)
                print(f"{user2_pokemon['name']} fainted!")
                new_pokemon = self.pick_battler(self.user2)
                if not new_pokemon:
                    self.handle_leaver(self.user2["username"])
                    return
                user2_pokemon = new_pokemon
                print(f"{self.user2['username']} sent out {user2_pokemon['name']}!")
                self.pokemon_used_in_battle.append(user2_pokemon["name"])
                time.sleep(1)
                
            move = self.battle_loop(self.user2["username"], user2_pokemon)
            if not move:
                self.handle_leaver(self.user2["username"])
                return
            if not move:
                self.handle_leaver(self.user1["username"])
                return
            damage = move["damage"]
            user2_pokemon["hp"] -= damage
            if user2_pokemon["hp"] <= 0:
                self.user2["teams"].remove(user2_pokemon)
                print(f"{user2_pokemon['name']} fainted!")
                new_pokemon = self.pick_battler(self.user2)
                if not new_pokemon:
                    self.handle_leaver(self.user2["username"])
                    return
                user2_pokemon = new_pokemon
                print(f"{self.user2['username']} sent out {user2_pokemon['name']}!")
                self.pokemon_used_in_battle.append(user2_pokemon["name"])
                time.sleep(1)
                
              # for testing purposes, we'll just end the game after one round of battles
            if self.user1["teams"] == []:
                print(f"{self.user1['username']} has no more Pokemon, {self.user2['username']} wins!")
                self.winner = self.user2["username"]
                self.game_ended = True
            elif self.user2["teams"] == []:
                print(f"{self.user2['username']} has no more Pokemon, {self.user1['username']} wins!")
                self.winner = self.user1["username"]
                self.game_ended = True
            continue

              
        
    def users_picking_pokemon(self):
        if not self.user1 or not self.user2:
            return
 
        while not self.game_ended:
            print("[game loop]")
            # users have to pick their cards beforehand
            user1_first_choice = self.pick_battler(self.user1)
            if not user1_first_choice:
                self.handle_leaver(self.user1["username"])
                return
            user2_first_choice = self.pick_battler(self.user2)
            if not user2_first_choice:
                self.handle_leaver(self.user2["username"])
                return
            return {
                self.user1["username"]: user1_first_choice,
                self.user2["username"]: user2_first_choice
                }
            
    def pokemon_display(self, pokemon:dict):
        moves = {}
        amount = 1
        
        for move in pokemon["moves"]:
            moves[amount] = {
                "name": move["name"],
                "power": move["damage"]
            }

            amount+=1
        n =  f"""
rarity:{pokemon['rarity']}   
name: {pokemon['name']}       
HP: {pokemon['hp']}
=========================
MOVES:

{''.join([f"{moves[move]['name']} (power: {moves[move]['power']})\n" for move in moves])}
        """
        return n, moves
    
    def battle_loop(self,username, pokemon:dict):
        print(f"{username}: {pokemon['name']} is battling!")
        template, moves = self.pokemon_display(pokemon)

        
        while True:
            print(template)
            choice =  input("pick a move: ") 
            if choice not in [str(move) for move in moves.keys()]:
                print("Invalid move, try again")
                continue
            return moves[choice]
            
        
    def pick_battler(self, user:dict):
        amount = 1
        
        while not self.game_ended:
            print("[game loop]")
            pokes = {}
            # users have to pick their cards beforehand
            user1_teams = user["teams"]

            print(f"{user['username']}")
            for mon in user1_teams:
                pokes[amount] = mon
                print(f"\n\t\u2022 {amount}: {mon['name']} (lvl {mon['level']})")
                amount+=1
                
            choice = int(input("\nwhich pokemon will be going? "))
            if choice not in pokes.keys():
                print("Invalid choice, try again")
                continue
            return pokes[choice]
    
    def handle_leaver(self, leaver_username:str):
        if self.game_ended:
            return
        if leaver_username == self.user1["username"]:
            print(f"{self.user1['username']} has left the game, {self.user2['username']} wins by default")
            self.winner = self.user2["username"]
        else:
            print(f"{self.user2['username']} has left the game, {self.user1['username']} wins by default")
            self.winner = self.user1["username"]
        self.game_ended_early = True
        self.game_ended = True
        
    def choices(self, prompt):
    
        return input(prompt) in ["y", 'yes', "1"]
            