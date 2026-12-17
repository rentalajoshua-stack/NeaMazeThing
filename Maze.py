import pygame as pg
from GraphicsHandler import images, screen
from Tile import TileType, Tile
import random

map = [["wall" for _ in range(16*3)] for _ in range(9*3)]
TESTED_VALUE = 10000000

test = Tile()
print(test.type.icon)

class Maze:
    global screen
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[0 for _ in range(width)] for _ in range(height)]


    def generateTiles(self):
        self.grid = [[Tile() for _ in range(self.SIZE[1])] for _ in range(self.SIZE[0])]


    def render(self, map, images, screenSize):
        mx, my = self.width, self.height
        mapAspectRatio = my / mx

        print(mx,my)

        sx, sy = screenSize
        screenAspectRatio = sy / sx

        self.pad(self.blank(screen))

        screenSizeFactorY = sy / my
        screenSizeFactorX = sx / mx

        for x in range(mx):
            for y in range(my):
                tile = map[x][y]
                img = pg.transform.scale(images[tile], (screenSizeFactorX, screenSizeFactorY))
                screenPos = (x * screenSizeFactorX, y * screenSizeFactorY)
                screen.blit(tile.type.icon, screenPos)
                


        if abs(mapAspectRatio - screenAspectRatio) < TESTED_VALUE:

            

            return

        else:

            adjustedMap = []

            if sy > sx:
                screenSizeFactorY = sy / my

                nx = abs(sx / screenSizeFactorY)
                ny = my

            if sx > sy:
                screenSizeFactorX = mx / sx

                ny = abs(sx / screenSizeFactorX)
                ny = my

print("map")

maze = Maze(9*3,16*3)

clock = pg.time.Clock()
print(screen.get_size())
print(screen)
running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screen.fill((0, 0, 0))
    maze.render(map, images, screen.get_size())
    pg.display.flip()
    clock.tick(60)

pg.quit()

