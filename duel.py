from tic_tac_toe import TicTacToe
from minimax_ai import MinimaxAI

# The player is X and moves first; the Guardian is O. There is no loop here:
# the window calls one method each time somebody has to move.
class Duel:
    def __init__(self):
        self.board = TicTacToe()
        self.ai = MinimaxAI("0", "X")
    
    def player_move(self, cell):
        if self.is_over() or cell not in self.board.free_cells():
            return False
        self.board.cells[cell] = "X"
        return True
    
    def is_over(self):
        return self.board.is_over()

    def guardian_move(self):
        cell = self.ai.best_move(self.board)
        self.board.cells[cell] = "0"
        return cell
    
    def player_won(self):
        return self.board.winner != "0"