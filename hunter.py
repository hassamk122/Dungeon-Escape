from character import Character

# On each of its moves it asks a path finder for the route to the player
# and takes one step along it.
class Hunter(Character):
    def __init__(self, position, path_finder):
        super().__init__("H", position)
        self.path_finder = path_finder
    
    def chase(self, target):
        path = self.path_finder.find_path(self.position, target)
        if path:
            self.face(path[0])
            self.position = path[0]