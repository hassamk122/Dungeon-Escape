from dungeon import Dungeon
from bfs_path_finder import BFSPathFinder
from astar_path_finder import AStarPathFinder
from player import Player
from hunter import Hunter


# Keeps the player, Hunter and key, and decides what each move leads to.
# It never draws anything, so the window classes can display it any way.
class Game:
    def __init__(self):
        self.dungeon = Dungeon()
        self.player = Player(self.dungeon.player_start)
        self.hunter = Hunter(self.dungeon.hunter_start,
                             AStarPathFinder(self.dungeon))
        self.guide = BFSPathFinder(self.dungeon)
        self.turns = 0
        self.hint = set()                
        self.over = False                 
        self.won = False                  
        self.message = "Find the Guardian and get the key."
    

    def move(self, key):
        if self.over:
            return None
        
        self.hint = set()
        target = self.player.target_of(key)
        self.player.face(target)

        if not self.dungeon.is_open(target):
            self.message = "You bump into wall."
            return None
        
        if target == self.dungeon.exit and not self.player.has_key:
            self.message = "The exit is locked. You need the key."
            return None

        self.player.position = target
        self.message = ""
        if self.player.has_key and target == self.dungeon.exit:
            self.over = True
            self.won = True
            self.message = f"YOU ESCAPED in {self.turns + 1} moves!"
        elif self._check_caught():
            pass                          
        elif target == self.dungeon.guardian and not self.player.has_key:
            return "duel"                 
        else:
            self._hunter_turn()
        return None
    
    def finish_duel(self, player_won):
        if player_won:
            self.player.has_key = True
            self.message = "You got the key! Now run to the Exit."
            self._hunter_turn()
        else:
            self.player.position = self.dungeon.player_start
            self.hunter.position = self.dungeon.hunter_start
            self.player.facing = self.hunter.facing = "down"
            self.message = "You lost the duel and woke up at the start."
    
    def show_hint(self):
        if self.over:
            return
        if self.player.hints_left == 0:
            self.message = "No hints left."
            return
        self.player.hints_left -= 1
        goal = self.dungeon.exit if self.player.has_key else self.dungeon.guardian
        path = self.guide.find_path(self.player.position, goal,
                                    blocked={self.hunter.position})
        if path:
            self.hint = set(path)
            self.message = f"Shortest route avoiding the Hunter: {len(path)} steps."
        else:
            self.message = "The Hunter is blocking the only way!"

    def _hunter_turn(self):
        """The Hunter moves on 2 of every 3 turns, so it can be outrun."""
        self.turns += 1
        if self.turns % 3 != 0:
            self.hunter.chase(self.player.position)
        self._check_caught()

    def _check_caught(self):
        if self.player.position == self.hunter.position:
            self.over = True
            self.message = "The Hunter caught you. GAME OVER."
        return self.over
