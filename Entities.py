class Entity: 
    def __init__(self, pos, icon, healthMax, health=None):
        self.pos = pos
        self.icon = icon
        self.healthMax = healthMax
        self.health = healthMax if health is None else health
