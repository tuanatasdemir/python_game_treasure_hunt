import random

class MapGenerator:
    def __init__(self, size=5):
        self.size = size
        self.elements = {
            "H": "Hazine",
            "T": "Tuzak",
            "I": "İpucu",
            "B": "Boş"
        }

    def generate_random_map(self):
        grid = [["B" for _ in range(self.size)] for _ in range(self.size)]

        placements = [
            ("H", 3),
            ("T", 4),
            ("I", 3)
        ]

        for item, count in placements:
            placed = 0
            while placed < count:
                r = random.randint(0, self.size - 1)
                c = random.randint(0, self.size - 1)

                if grid[r][c] == "B" and (r, c) != (0, 0):
                    grid[r][c] = item
                    placed += 1
        
        return grid

if __name__ == "__main__":
    mg = MapGenerator(5)
    sample_map = mg.generate_random_map()
    for row in sample_map:
        print(row)