from collections import deque
from path_finder import PathFinder

# Explores the map level by level, so the first route it finds to the goal
# is a shortest one. The game uses it to give the player hints.
class BFSPathFinder(PathFinder):
    def find_path(self, start, goal, blocked=()):
        frontier = deque([start])
        came_from = {start:None}
        
        while frontier:
            current = frontier.popleft()
            if current == goal:
                return self._rebuild(came_from, goal)
            
            for nxt in self.dungeon.neighbours(current):
                if nxt not in came_from and nxt not in blocked:
                    came_from[nxt] = current
                    frontier.append(nxt)

        return []            