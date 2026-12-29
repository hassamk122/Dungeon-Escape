class PathFinder:
    def __init__(self, dungeon):
        self.dungeon = dungeon

    def find_path(self, start, goal, blocked=()):
        raise NotImplementedError

    @staticmethod
    def _rebuild(came_from, goal):
        """Follow the parent links backwards from the goal to the start."""
        path = []
        node = goal 
        while came_from[node] is not None:
            path.append(node)
            node = came_from[node]
        path.reverse()
        return path