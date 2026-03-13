class Player:
    def __init__(self, name="Oyuncu", start_pos=(0, 0)):
        self.name = name
        self.position = list(start_pos) 
        self.score = 0
        self.moves = 0

    def move(self, direction, map_size):
        r, c = self.position
        
        if direction == "yukari" and r > 0:
            self.position[0] -= 1
        elif direction == "asagi" and r < map_size - 1:
            self.position[0] += 1
        elif direction == "sol" and c > 0:
            self.position[1] -= 1
        elif direction == "sag" and c < map_size - 1:
            self.position[1] += 1
        else:
            return False
            
        self.moves += 1
        return True

    def update_score(self, amount):
        self.score += amount

    def get_position(self):
        return tuple(self.position)