class Dungeon:
    LAYOUT = [
        "#################",
        "#P....#.....#..G#",
        "#.###.#.###.#.#.#",
        "#.#.....#.....#.#",
        "#.#.###.#.###.#.#",
        "#.....#...#.....#",
        "#.###.#.#.#.###.#",
        "#...#...#...#H..#",
        "#.#...#...#...#E#",
        "#################",
    ]

    def __init__(self):
        self.grid = [list(row) for row in self.LAYOUT]
        self.player_start = self._take("P")
        self.hunter_start = self._take("H")
        self.guardian = self._take("G")
        self.exit = self._take("E")
    
    def _take(self, symbol):
        for r, row in enumerate(self.grid):
            if symbol in row:
                c = row.index(symbol)
                row[c] = "."
                return (r,c)
        raise ValueError(f"Map has no '{symbol}'")
    
    def is_open(self, pos):
        r, c = pos
        return self.grid[r][c] != "#"
    
    def neighbours(self, pos):
        r, c = pos
        for nxt in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if self.is_open(nxt):
                yield nxt