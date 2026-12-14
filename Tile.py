import enum



class TileType(enum.Enum):
    WALL = (0, "wall.png", None)
    FLOOR = (1, "floor.png", "texture.png")
    CHEST = (3, "chestC.png", "chestO.png")
    DOOR = (4, "doorC.png", "doorO.png")
    PLAYER = (5, ("playerU.png", "playerR.png", "playerD.png", "playerL.png"), None)
    ENEMY = (6, ("enemy1.png", "enemy2.png", "enemy3.png"), None)
    ROUTE = (7, "route.png", None)

    def __init__(self, value, icon, altIcon):
        self.value = value
        self.icon = icon
        self.altIcon = altIcon

class Tile():
    def __init__(self, type=TileType.FLOOR, walkable=True):
        self.type = type
        self.walkable = walkable
        