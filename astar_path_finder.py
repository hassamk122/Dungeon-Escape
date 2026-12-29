import heapq
from path_finder import PathFinder

# Always explores the cell with the lowest f = g + h, where g is the number
# of steps taken and h is the Manhattan distance left. The Hunter uses it.
class AStarPathFinder(PathFinder):
    
    @staticmethod
    def heuristic(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def find_path(self, start, goal, blocked=()):
        frontier = [(self.heuristic(start, goal), 0, start)]
        came_from = {start:None}
        cost = {start:0}

        while frontier:
            _,g, current = heapq.heappop(frontier)
            if current == goal:
                return self._rebuild(came_from, goal)
            
            if g > cost[current]: # if we found a better path to current skip it
                continue

            for nxt in self.dungeon.neighbours(current):
                new_g = g + 1
                if nxt not in blocked and new_g < cost.get(nxt, float('inf')):
                    cost[nxt] = new_g
                    came_from[nxt] = current
                    f = new_g + self.heuristic(nxt, goal)
                    heapq.heappush(frontier, (f, new_g, nxt))
                    
        return []