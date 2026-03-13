class GameLogic:
    def __init__(self, game_map, player):
        self.game_map = game_map
        self.player = player
        self.max_moves = 20
        self.total_treasures = self._count_treasures()
        self.found_treasures = 0

    def _count_treasures(self):
        count = 0
        for row in self.game_map:
            count += row.count("H")
        return count

    def check_square(self):
        r, c = self.player.get_position()
        content = self.game_map[r][c]
        message = ""

        if content == "H":
            self.player.update_score(10)
            self.found_treasures += 1
            self.game_map[r][c] = "B"
            message = "Bir hazine buldun! (+10 Puan)"
        
        elif content == "T":
            self.player.update_score(-5)
            message = "Tuzağa bastın! (-5 Puan)"
        
        elif content == "I":
            message = self._generate_hint(r, c)
        
        else:
            message = "Bu alan boş, ilerlemeye devam et."

        return message

    def _generate_hint(self, r, c):
        for i in range(len(self.game_map)):
            for j in range(len(self.game_map[0])):
                if self.game_map[i][j] == "H":
                    if i < r: return
                    if i > r: return
                    if j < c: return
                    if j > c: return
        return "İpucu: Görünürde bir şey yok..."

    def is_game_over(self):
        if self.found_treasures == self.total_treasures:
            return True, "Tebrikler! Tüm hazineleri topladın!"

        if self.player.moves >= self.max_moves:
            return True, "Hamle sayın doldu! Oyun bitti."
            
        return False, ""