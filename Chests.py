from Tile import Tile, TileType

class Chest(Tile):
    def __init__(self, type=TileType.CHEST, item=None, opened=False):
        super().__init__()
        self.item = item
        self.opened = opened