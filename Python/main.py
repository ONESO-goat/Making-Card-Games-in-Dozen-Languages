from config import database
import traceback
import signal
from game_logic import GameFlow


def signal_handler(sig, frame):
    print("\nExiting gracefully...")
    database.commit()
    exit(0)

signal.signal(signal.SIGINT, signal_handler)



database.load()

def main():
    game_logic = GameFlow()
    game_logic.get_auth()
    game_logic.game_type_loop()
    game_logic.game_loop()
    
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("An error occurred:")
        traceback.print_exc()
   