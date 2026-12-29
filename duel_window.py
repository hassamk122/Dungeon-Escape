import tkinter as tk

from duel import Duel

class DuelWindow:
    CELL = 96
    DELAY = 500

    def __init__(self, parent, sprites, on_finish):
        self.sprites = sprites
        self.on_finish = on_finish        
        self.duel = Duel()
        self.waiting = False             

        self.window = tk.Toplevel(parent)
        self.window.title("Duel with the Guardian")
        self.window.resizable(False, False)
        self.window.transient(parent)

        self.window.protocol("WM_DELETE_WINDOW", lambda: self._close(False))

        self.status = tk.Label(self.window, font=("Arial", 12, "bold"),
                               text="Win or draw to get the key. Your turn (X).")
        self.status.pack(padx=10, pady=8)

        size = self.CELL * 3
        self.canvas = tk.Canvas(self.window, width=size, height=size,
                                bg="#3a3a44", highlightthickness=0)
        

        self.canvas.pack(padx=10, pady=(0, 10))

        for i in (1, 2):                  # grid lines
            line = i * self.CELL
            self.canvas.create_line(line, 0, line, size, fill="#aaaaaa", width=4)
            self.canvas.create_line(0, line, size, line, fill="#aaaaaa", width=4)
        self.canvas.bind("<Button-1>", self._on_click)

        x = parent.winfo_rootx() + (parent.winfo_width() - size) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - size) // 2
        self.window.geometry(f"+{x}+{y}")
        self.window.wait_visibility()
        self.window.grab_set() # block the dungeon until we finish
    

    def _on_click(self, event):
        if self.waiting:
            return
        column = min(event.x // self.CELL, 2)
        row = min(event.y // self.CELL, 2)
        cell = row * 3 + column
        if not self.duel.player_move(cell):
            return
        self._draw_mark(cell, "x")
        self.waiting = True
        if self.duel.is_over():
            self._show_result()
        else:
            self.status.config(text="The Guardian is thinking...")
            self.window.after(self.DELAY, self._guardian_turn)
    

    def _guardian_turn(self):
        self._draw_mark(self.duel.guardian_move(), "o")
        if self.duel.is_over():
            self._show_result()
        else:
            self.status.config(text="Your turn (X).")
            self.waiting = False
    
    def _draw_mark(self, cell, name):
        row, column = divmod(cell, 3)
        half = self.CELL // 2
        self.canvas.create_image(column * self.CELL + half, row * self.CELL + half,
                                 image=self.sprites.get(name))
    
    def _show_result(self):
        won = self.duel.player_won()
        self.status.config(text="The key is yours!" if won else "The Guardian wins!")
        self.window.after(1500, lambda: self._close(won))
    
    def _close(self, won):
        if self.window is None:           
            return
        self.window.destroy()
        self.window = None
        self.on_finish(won)