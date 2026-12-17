import enum
from GraphicsHandler import images


class TileType(enum.Enum):
    WALL = (0, images["wall"], None)
    FLOOR = (1, images["floor"], None)#images["texture"])
    CHEST = (3, images["chestC"], images["chestO"])
    DOOR = (4, images["door"], None)#images["doorO"])
    #PLAYER = (5, (images["playerU"], images["playerR"], images["playerD"], images["playerL"]), None)
    #ENEMY = (6, (images["enemy1"], images["enemy2"], images["enemy3"]), None)
    PLAYER = (5, images["player"], None)
    ENEMY = (6, images["enemy"], None)
    ROUTE = (7, images["route"], None)

    def __init__(self, value, icon, altIcon):
        self.value = value
        self.icon = icon
        self.altIcon = altIcon

class Tile():
    def __init__(self, type=TileType.FLOOR, walkable=True):
        self.type = type
        self.walkable = walkable
        