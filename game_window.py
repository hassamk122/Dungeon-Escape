import tkinter as tk

from game import Game
from sprite_loader import SpriteLoader
from duel_window import DuelWindow

class GameWindow:
    TILE = 48                             
    KEYS = {"w": "w", "a": "a", "s": "s", "d": "d",
            "up": "w", "left": "a", "down": "s", "right": "d"}

    def __init__(self, root):
        self.root = root
        root.title("Dungeon Escape")
        root.resizable(False, False)
        self.sprites = SpriteLoader()
        self.game = Game()
        self.in_duel = False

        rows = len(self.game.dungeon.grid)
        columns = len(self.game.dungeon.grid[0])
        self.canvas = tk.Canvas(root, width=columns * self.TILE,
                                height=rows * self.TILE, highlightthickness=0)
        self.canvas.pack()

        self.status = tk.Label(root, font=("Arial", 12, "bold"))
        self.status.pack(pady=4)

        bar = tk.Frame(root)
        bar.pack(pady=(0, 6))
        self.hint_button = tk.Button(bar, command=self._hint, takefocus=False)
        self.hint_button.pack(side="left", padx=5)
        tk.Button(bar, text="Restart (R)", command=self._restart,
                  takefocus=False).pack(side="left", padx=5)
        tk.Label(bar, text="Move: WASD or arrow keys").pack(side="left", padx=10)

        root.bind("<Key>", self._on_key)
        self.draw()
    
    def draw(self):
        self.canvas.delete("all")
        game, dungeon = self.game, self.game.dungeon

        for r, row in enumerate(dungeon.grid):
            for c, cell in enumerate(row):
                self._place("wall" if cell == "#" else "floor", (r, c))

        self._place("exit_open" if game.player.has_key else "exit_locked",
                    dungeon.exit)

        for pos in game.hint:
            self._place("hint", pos)

        if not game.player.has_key:
            self._place("guardian", dungeon.guardian)

        self._place("player_" + game.player.facing, game.player.position)
        self._place("hunter_" + game.hunter.facing, game.hunter.position)

        if game.won:
            self._show_banner("YOU WON!", "#f623ef")
        elif game.over:                   
            self._show_banner("GAME OVER", "#ff4d4d")

        key = "yes" if game.player.has_key else "no"
        self.status.config(text=f"Key: {key}    {game.message}")
        self.hint_button.config(text=f"Hint (H): {game.player.hints_left} left")


    def _show_banner(self, title, colour):
        x = int(self.canvas["width"]) // 2
        y = int(self.canvas["height"]) // 2
        self.canvas.create_rectangle(x - 220, y - 75, x + 220, y + 75,
                                     fill="#1e1e28", outline=colour, width=5)
        self.canvas.create_text(x, y - 20, text=title, fill=colour,
                                font=("Arial", 40, "bold"))
        self.canvas.create_text(x, y + 38, text="Press R to play again",
                                fill="white", font=("Arial", 14))
    
    def _place(self, name, position):
        r, c = position
        half = self.TILE // 2
        self.canvas.create_image(c * self.TILE + half, r * self.TILE + half,
                                 image=self.sprites.get(name))


    def _on_key(self, event):
        if self.in_duel:
            return
        name = event.keysym.lower()
        if name == "h":
            self._hint()
        elif name == "r":
            self._restart()
        elif name in self.KEYS:
            result = self.game.move(self.KEYS[name])
            self.draw()
            if result == "duel":
                self.in_duel = True
                DuelWindow(self.root, self.sprites, self._after_duel)
    

    def _after_duel(self, player_won):
        self.in_duel = False
        self.root.focus_set()             
        self.game.finish_duel(player_won)
        self.draw()
    
    def _hint(self):
        if not self.in_duel:
            self.game.show_hint()
            self.draw()
    
    def _restart(self):
        if not self.in_duel:
            self.game = Game()
            self.draw()