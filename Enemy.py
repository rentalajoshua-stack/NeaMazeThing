from Entities import Entity

class Enemy(Entity): 
    def __init__(self, pos, icon, state="chase", healthMax=1, health=None): 
        super().__init__(pos, icon, health, healthMax) 
        self.state = state
