import random

class Game:
    def __init__(self, size=10):
        self.size = size
        self.map = [[self.random_tile() for _ in range(size)] for _ in range(size)]
        self.players = {}

    def random_tile(self):
        choice = random.random()
        if choice < 0.6:
            return "water"
        elif choice < 0.8:
            return "land-sand"
        elif choice < 0.9:
            return "land-grass"
        else:
            return "land-wooded"

    def add_player(self, player_id):
        while True:
            x, y = random.randrange(self.size), random.randrange(self.size)
            if "water" in self.map[x][y]:
                self.players[player_id] = {"x": x, "y": y}
                self.map[x][y] = "ship"
                break
