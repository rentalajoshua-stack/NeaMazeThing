import pygame as pg
#from GraphicsHandler import images, screen
from Tile import TileType, Tile
import random

map = [["wall" for _ in range(16*3)] for _ in range(9*3)]
TESTED_VALUE = 10000000

test = Tile()
##print(test.type.icon)

WALL = 1
CORRIDOR = 3
PITCH = WALL + CORRIDOR

from collections import deque

DIRS = ((0, -1), (1, 0), (0, 1), (-1, 0))   # N, E, S, W



class Maze:
    global screen
    def __init__(self, width, height):
        self.width = width  - (width%3)
        self.height = height - (height%3 +1)
        self.grid = [[0 for _ in range(width)] for _ in range(height)]
        self.SIZE = (width, height)
        self.chests = []
        self.roomCentres = []

    def loadMaze(self):
        pass

    def getTile(self, x, y):
        return self.grid[x][y]

    def generateTiles(self):
        self.grid = [
            [Tile(TileType.WALL, walkable=False) for _ in range(self.height)]
            for _ in range(self.width)
        ]

    def fillRect(self, x, y, w, h, tile=Tile(TileType.FLOOR, walkable=True)):
        for i in range(x, x + w):
            for j in range(y, y + h):
                self.grid[i][j] = tile

    def generateDoors(self, xCorner, yCorner, width, height):

        candidates = []

        # North
        for x in range(xCorner + 1, xCorner + width - 5):
            if (self.grid[x][yCorner - 1].walkable and
                self.grid[x + 1][yCorner - 1].walkable):
                candidates.append((x, yCorner, "N"))

        # South
        for x in range(xCorner + 1, xCorner + width - 5):
            if (self.grid[x][yCorner + height].walkable and
                self.grid[x + 1][yCorner + height].walkable):
                candidates.append((x, yCorner + height - 1, "S"))

        # West
        for y in range(yCorner + 1, yCorner + height - 5):
            if (self.grid[xCorner - 1][y].walkable and
                self.grid[xCorner - 1][y + 1].walkable):
                candidates.append((xCorner, y, "W"))

        # East
        for y in range(yCorner + 1, yCorner + height - 5):
            if (self.grid[xCorner + width][y].walkable and
                self.grid[xCorner + width][y + 1].walkable):
                candidates.append((xCorner + width - 1, y, "E"))

        random.shuffle(candidates)

        # Generate up to two doors
        for x, y, direction in candidates[:3]:

            self.grid[x][y] = Tile(TileType.FLOOR, walkable=True)

            if direction in ("N", "S"):
                self.grid[x + 1][y] = Tile(TileType.FLOOR, walkable=True)
            else:
                self.grid[x][y + 1] = Tile(TileType.FLOOR, walkable=True)

    def generateRooms(self, number, sizeCap):
        rooms = 0
        setRooms = []
        while rooms < number:
            xCorner = random.randint(1, self.width - (sizeCap + 2))
            yCorner = random.randint(1, self.height - (sizeCap + 2))
            width = random.randint(20, sizeCap)
            height = random.randint(20, sizeCap)

            if any(xCorner <= x + w and x <= xCorner + width and
                    yCorner <= y + h and y <= yCorner + height
                    for x, y, w, h in setRooms):
                continue

            setRooms.append((xCorner, yCorner, width, height))
            rooms += 1

            #self.fillRect(xCorner, yCorner, width, height, Tile(TileType.WALL, False))
            self.fillRect(xCorner+1, yCorner+1, width-2, height-2)

            chestX = random.randint(xCorner, xCorner + width - 1)
            chestY = random.randint(yCorner, yCorner + height - 1)
            #print([chestX, chestY])
            self.chests.append((chestX, chestY))
            while self.grid[chestX][chestY].type == TileType.CHEST:
                chestX = random.randint(xCorner-1, xCorner + width - 2)
                chestY = random.randint(yCorner-1, yCorner + height - 2)
            self.grid[chestX][chestY] = Tile(TileType.CHEST, walkable=False)

            self.roomCentres.append((xCorner + width // 2, yCorner + height // 2))

            #self.generateDoors(xCorner, yCorner, width, height)

    

    def generateMaze(self):

        cells_x = (self.width - WALL) // PITCH
        cells_y = (self.height - WALL) // PITCH

        used_w = cells_x * PITCH + WALL
        used_h = cells_y * PITCH + WALL
        padX = (self.width - used_w) // 2
        padY = (self.height - used_h) // 2

        self.generateTiles()

        label = [[cy * cells_x + cx for cy in range(cells_y)] for cx in range(cells_x)]

        walls = []

        for cx in range(cells_x):
            for cy in range(cells_y):
                x0 = padX + WALL + cx * PITCH
                y0 = padY + WALL + cy * PITCH
                self.fillRect(x0, y0, CORRIDOR, CORRIDOR)
                if cx + 1 < cells_x:
                    walls.append((cx, cy, cx + 1, cy))
                if cy + 1 < cells_y:
                    walls.append((cx, cy, cx, cy + 1))

        self.generateRooms(4,30)
        
        random.shuffle(walls)

        
        for ax, ay, bx, by in walls:
            la, lb = label[ax][ay], label[bx][by]
            if la == lb:
                continue

            for cx in range(cells_x):
                for cy in range(cells_y):
                    if label[cx][cy] == lb:
                        label[cx][cy] = la

            x0 = padX + WALL + ax * PITCH
            y0 = padY + WALL + ay * PITCH

            if bx > ax:
                self.fillRect(x0 + CORRIDOR, y0, WALL, CORRIDOR)
            else:
                self.fillRect(x0, y0 + CORRIDOR, CORRIDOR, WALL)

        #self.generateRooms(4,20)


    def printGrid(self):
        presentableGrid = ""
        for i in range(self.height):
            dummyAxis = ""
            for j in range(self.width):
                if self.grid[j][i].type.value == 1:
                    dummyAxis += '\033[91m' + str(self.grid[j][i].type.value) + '\033[0m'
                    
                else:
                    dummyAxis += str(self.grid[j][i].type.value)
            presentableGrid += str(dummyAxis) + "\n"
        print(presentableGrid)



    def allChestsAccessible(self, start=None):
        if start is None:
            start = self.findFloor()

        if start is None or not self.grid[start[0]][start[1]].walkable:
            return False

        visited = {start}
        queue = deque([start])

        while queue:
            x, y = queue.popleft()
            for dx, dy in DIRS:
                nx, ny = x + dx, y + dy
                if (0 <= nx < self.width and 0 <= ny < self.height
                        and (nx, ny) not in visited
                        and self.grid[nx][ny].walkable):
                    visited.add((nx, ny))
                    queue.append((nx, ny))

        return all(
            any((x + dx, y + dy) in visited for dx, dy in DIRS)
            for x in range(self.width)
            for y in range(self.height)
            if self.grid[x][y].type == TileType.CHEST
        )



        

    def bfs(self, start, goal):
        queue = deque([start])
        cameFrom = {start: None}

        while queue:
            x, y = queue.popleft()
            if (x, y) == goal:
                break
            for dx, dy in DIRS:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < self.width and 0 <= ny < self.height):
                    continue
                if (nx, ny) in cameFrom:
                    continue
                if self.grid[nx][ny].walkable or (nx, ny) == goal:
                    cameFrom[(nx, ny)] = (x, y)
                    queue.append((nx, ny))

        if goal not in cameFrom:
            return None

        path = []
        cur = goal
        while cur is not None:
            path.append(cur)
            cur = cameFrom[cur]
        path.reverse()
        return path

    def markRoute(self, path, tile=Tile(TileType.ROUTE, walkable=True)):
        for x, y in path:
            self.grid[x][y] = tile

    def findFloor(self, reverse=False):
        xs = range(self.width - 1, -1, -1) if reverse else range(self.width)
        ys = range(self.height - 1, -1, -1) if reverse else range(self.height)
        for x in xs:
            for y in ys:
                if self.grid[x][y].walkable:
                    return (x, y)




















"""
    def render(self, map, images, screenSize):
        mx, my = self.width, self.height
        mapAspectRatio = my / mx

        #print(mx,my)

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
                ny = my"""

#print("map")
"""

maze = Maze(144,144)
maze.generateTiles()
maze.generateMaze()

##print(maze.grid)
maze.printGrid()


for i in range(15):
    maze = Maze(9*3,16*3)
    maze.generateTiles()
    maze.generateMaze()
    x = maze.allChestsAccessible()
    print(x)"""

"""
clock = pg.time.Clock()
#print(screen.get_size())
#print(screen)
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

"""