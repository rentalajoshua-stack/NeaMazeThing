import pygame as pg

pg.init()

screen = pg.display.set_mode((16*75,9*75), pg.RESIZABLE)
w, h = screen.get_size()

wallImg = pg.image.load("Graphics/altWall.png").convert_alpha()
wallImg = pg.transform.scale(wallImg, (w//32, h//18))
floorImg = pg.image.load("Graphics/floor.png").convert_alpha()
floorImg = pg.transform.scale(floorImg, (w//32, h//18))
doorImg = pg.image.load("Graphics/door.png").convert_alpha()
doorImg = pg.transform.scale(doorImg, (w//32, h//18))
playerImg = pg.image.load("Graphics/pLeft.png").convert_alpha()
playerImg = pg.transform.scale(playerImg, (w//32, h//18))
healthBarYImg = pg.image.load("Graphics/healthY.png").convert_alpha()
healthBarYImg = pg.transform.scale(healthBarYImg, (w//(37*4), h//(37)))
enemiesImg = pg.image.load("Graphics/enemy.png").convert_alpha()
enemiesImg = pg.transform.scale(enemiesImg, (w//(37), h//(25)))
routeImg = pg.image.load("Graphics/wall.png").convert_alpha()
routeImg = pg.transform.scale(routeImg, (w//(37), h//(25)))
openImg = pg.image.load("Graphics/chest.png").convert_alpha()
openImg = pg.transform.scale(openImg, (w//32, h//18))
closedImg = pg.image.load("Graphics/closedChest.png").convert_alpha()
closedImg = pg.transform.scale(closedImg, (w//32, h//18))
keyImg = pg.image.load("Graphics/key.png").convert_alpha()
keyImg = pg.transform.scale(keyImg, (w//32, h//18))
potionImg = pg.image.load("Graphics/potion.png").convert_alpha()
potionImg = pg.transform.scale(potionImg, (w//32, h//18))
sheildImg = pg.image.load("Graphics/sheild.png").convert_alpha()
sheildImg = pg.transform.scale(sheildImg, (w//32, h//18))
bubbleImg = pg.image.load("Graphics/bubble.png").convert_alpha()
bubbleImg = pg.transform.scale(bubbleImg, (w//32, h//18))

images = {
    "wall": wallImg,
    "floor": floorImg,
    "door": doorImg,
    "chestC": closedImg,
    "chestO": openImg,
    "player": playerImg,
    "enemy": enemiesImg,
    "route": routeImg,
    "key": keyImg,
    "potion": potionImg,
    "sheild": sheildImg,
    "bubble": bubbleImg
}


def render(screen, map, images):

    TESTED_VALUE = 100

    mx, my = map.width, map.height
    mapAspectRatio = my / mx

    sx, sy =  screen.get_size()[0], screen.get_size()[1]
    screenAspectRatio = sy / sx

    screenSizeFactorY = sy / my
    screenSizeFactorX = sx / mx

    for x in range(mx):
        for y in range(my):
            tile = map.getTile(x,y).type.icon
            tile = pg.transform.scale(tile, (screenSizeFactorX, screenSizeFactorY))
            screenPos = (x * screenSizeFactorX, y * screenSizeFactorY)
            screen.blit(tile, screenPos)
            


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

"""
def shadow(points):
    overlay = pg.Surface((w, h), pg.SRCALPHA)  # Create a transparent surface
    overlay.fill((0, 0, 0, 241))  # base darkness across the whole screen

    tileW, tileH = w // 37, h // 25

    layersUse = [
        (100, 210),
        (85, 180),
        (70, 160),
        (40, 60),
        (35, 0),
    ]

    rect = []
    for point in points:
        try:
            points[2]
        except IndexError:
            layers = layersUse
        else:
            layers = layersUse[:-2]

        layers = layersUse
        print(point)   # temporary, for checking

        centerX = point[0] * tileW + tileW // 2
        centerY = point[1] * tileH + tileH // 2

        for halfSize, alpha in layers:
            rect.append((
                pg.Rect(centerX - halfSize, centerY - halfSize,
                        halfSize * 2, halfSize * 2),
                alpha
            ))

    # draw darkest first, so brighter layers are never painted over
    rect.sort(key=lambda item: item[1], reverse=True)

    for rectangle, alpha in rect:
        pg.draw.rect(overlay, (0, 0, 0, alpha), rectangle)

    screen.blit(overlay, (0, 0))
"""
def shadow(points, mazeW, mazeH):
    screenW, screenH = screen.get_size()
    overlay = pg.Surface((screenW, screenH), pg.SRCALPHA)
    overlay.fill((0, 0, 0, 237))

    tileW = screenW / mazeW
    tileH = screenH / mazeH

    layers = [(100, 210), (85, 180), (70, 160), (60,130), (50, 100), (40,50), (35, 10)]

    # draw each layer for every point before moving to the next,
    # so overlapping lights merge cleanly
    for halfSize, alpha in layers:
        for x, y in points:
            centerX = int((x + 0.5) * tileW)
            centerY = int((y + 0.5) * tileH)
            pg.draw.rect(overlay, (0, 0, 0, alpha),
                         (centerX - halfSize, centerY - halfSize,
                          halfSize * 2, halfSize * 2))

    screen.blit(overlay, (0, 0))

"""
maze = Maze(9*3,16*3)
maze.generateTiles()
maze.generateMaze()

print(maze.grid)
maze.printGrid()


clock = pg.time.Clock()
print(screen.get_size())
print(screen)
running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screen.fill((0, 0, 0))
    render(map, images, screen.get_size())
    pg.display.flip()
    clock.tick(60)

pg.quit()
"""