from Entities import Entity

class Player(Entity):
    def __init__(self, pos, icon, inventory, inventoryIndex=1, healthMax=10, health=None):
        super().__init__(pos, icon, health, healthMax) 
        self.inventory = inventory
        self.inventoryIndex = inventoryIndex
        
