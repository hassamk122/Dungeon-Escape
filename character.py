class Character:
    def __init__(self, symbol, position):
        self.symbol = symbol
        self.position = position
        self.facing = "down"
    
    def face(self, new_position):
        dr = new_position[0] - self.position[0]
        dc = new_position[1] - self.position[1]

        if dr:
            self.facing = "down" if dr > 0 else "up"
        elif dc:
            self.facing = "right" if dc > 0 else "left"
        