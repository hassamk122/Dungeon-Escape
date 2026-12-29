from character import Character

class Player(Character):
    DIRECTIONS = {
        "w": (-1, 0),
        "s": (1, 0),
        "a": (0, -1),
        "d": (0, 1)
    }

    def __init__(self, position):
        super().__init__("@",position)
        self.has_key = False
        self.hints_left = 3
    
    def target_of(self, key):
        dr, dc = self.DIRECTIONS[key]
        return (self.position[0] + dr, self.position[1]+dc)
