import tkinter as tk
from gui import GameGUI
from map_generator import MapGenerator
from player import Player
from game import GameLogic

def main():
    map_size = 5
    generator = MapGenerator(size=map_size)
    game_map = generator.generate_random_map()

    player = Player(name="Gezgin", start_pos=(0, 0))

    logic = GameLogic(game_map, player)

    root = tk.Tk()
    root.title("Akıllı Hazine Avı")
    
    app = GameGUI(root, logic)

    root.mainloop()

if __name__ == "__main__":
    main()