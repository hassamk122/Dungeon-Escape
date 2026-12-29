class TicTacToe:
    LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),     # rows
             (0, 3, 6), (1, 4, 7), (2, 5, 8),     # columns
             (0, 4, 8), (2, 4, 6)]                # diagonals
    
    def __init__(self):
        self.cells = [" "] * 9
    
    def free_cells(self):
        return [i for i, mark in enumerate(self.cells) if mark == " "]
    
    def winner(self):
        for a,b,c in self.LINES:
             if self.cells[a] != " " and self.cells[a] == self.cells[b] == self.cells[c]:
                return self.cells[a]
        return None
    
    def is_over(self):
        return self.winner() is not None or not self.free_cells()
    