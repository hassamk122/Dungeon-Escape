import os
import tkinter as tk


class SpriteLoader:
    NAMES = ("floor", "wall", "guardian",
             "exit_locked", "exit_open", "hint", "x", "o")

    ENTITIES = ("player", "hunter")

    DIRECTIONS = ("up", "down", "left", "right")

    def __init__(self):
        folder = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "sprites"
        )

        self.images = {
            name: tk.PhotoImage(file=os.path.join(folder, f"{name}.png"))
            for name in self.NAMES
        }

        for entity in self.ENTITIES:
            entity_folder = os.path.join(folder, entity)

            self.images[entity] = tk.PhotoImage(
                file=os.path.join(entity_folder, f"{entity}.png")
            )

            for direction in self.DIRECTIONS:
                name = f"{entity}_{direction}"
                self.images[name] = tk.PhotoImage(
                    file=os.path.join(entity_folder, f"{name}.png")
                )

    def get(self, name):
        return self.images[name]
