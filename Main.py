import pygame as pg

from Maze import Maze
from GraphicsHandler import screen, render, images, shadow
from Tile import *
"""

maze = Maze(16*9,16*9)

maze.generateTiles()
maze.generateMaze()

#print(maze.grid)
#maze.printGrid()

start = maze.findFloor()
goal = maze.findFloor(reverse=True)
path = maze.bfs(start, goal)
if path:
    maze.markRoute(path)

for chest in maze.chests:
    start = maze.findFloor()
    goal = chest
    path = maze.bfs(start, goal)
    if path:
        maze.markRoute(path)
"""
maze = Maze(16*9,16*9)
while True:
    print("incident")
    maze.generateMaze()   # this already calls generateTiles()

    start = maze.findFloor()
    goal = maze.findFloor(reverse=True)
    
    

    for chest in maze.chests:
        path = maze.bfs(start, chest)
        if path:
            maze.markRoute(path[:-1])   # stop before the chest

    path = maze.bfs(start, goal)

    if path:
        maze.markRoute(path,tile=Tile(TileType.DOOR))

    if maze.allChestsAccessible():
        break

clock = pg.time.Clock()
#print(screen.get_size())
#print(screen)
print()
print(maze.allChestsAccessible())
print(maze.chests)
running = True
i = 0
while running:
    i+=1
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screen.fill((0, 0, 0))
    render(screen, maze, images)
    points = maze.roomCentres
    """points.append([0,i])
    points.append([i,0])
    points.append([i,i])"""
    shadow(maze.roomCentres, maze.width, maze.height)
    pg.display.flip()
    clock.tick(60)

pg.quit()
