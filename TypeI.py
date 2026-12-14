from Enemy import Enemy

class TypeI(Enemy):
    def __init__(self, pos, icon, state, healthMax, health): 
        super().__init__(pos, icon, state, health, healthMax) 

