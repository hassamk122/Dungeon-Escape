# Uses Minimax to look at every possible future of the board and choose the
# best move. Alpha-Beta pruning skips branches that cannot change the result.
# alpha = best score the AI can already guarantee
# beta  = best score the human can already guarantee
class MinimaxAI:
    def __init__(self, ai_mark, human_mark):
        self.ai_mark = ai_mark
        self.human_mark = human_mark

    
    def best_move(self, board):
        best_score, move = float("-inf"), None
        for cell in board.free_cells():
            board.cells[cell] = self.ai_mark          # try the move
            score = self._minimax(board, 0, False, best_score, float("inf"))
            board.cells[cell] = " "                   # undo it
            if score > best_score:
                best_score, move = score, cell
        return move
    
    def _minimax(self, board, depth, maximising, alpha, beta):
        winner = board.winner()
        
        if winner == self.ai_mark:
            return 10 - depth
        
        if winner == self.human_mark:
            return depth - 10
        
        if not board.free_cells():
            return 0

        mark = self.ai_mark if maximising else self.human_mark
        best = float("-inf") if maximising else float("inf")
        
        for cell in board.free_cells():
            board.cells[cell] = mark         
            score = self._minimax(board, depth + 1, not maximising, alpha, beta)
            board.cells[cell] = " "           
            if maximising:
                best = max(best, score)
                alpha = max(alpha, best)
            else:
                best = min(best, score)
                beta = min(beta, best)
            if alpha >= beta:
                break
        return best