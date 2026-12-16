import pygame as pg
import time

pg.init()

screen = pg.display.set_mode((640*1.5,640), pg.RESIZABLE)
w, h = screen.get_size()

wallImg = pg.image.load("Graphics/floor.png").convert_alpha()
wallImg = pg.transform.scale(wallImg, (w//37, h//25))
floorImg = pg.image.load("Graphics/altWall.png").convert_alpha()
floorImg = pg.transform.scale(floorImg, (w//37, h//25))
doorImg = pg.image.load("Graphics/door.png").convert_alpha()
doorImg = pg.transform.scale(doorImg, (w//37, h//25))
playerImg = pg.image.load("Graphics/pLeft.png").convert_alpha()
playerImg = pg.transform.scale(playerImg, (w//37, h//25))
healthBarYImg = pg.image.load("Graphics/healthY.png").convert_alpha()
healthBarYImg = pg.transform.scale(healthBarYImg, (w//(37*4), h//(37)))
enemiesImg = pg.image.load("Graphics/enemy.png").convert_alpha()
enemiesImg = pg.transform.scale(enemiesImg, (w//(37), h//(25)))
routeImg = pg.image.load("Graphics/wall.png").convert_alpha()
routeImg = pg.transform.scale(routeImg, (w//(37), h//(25)))
openImg = pg.image.load("Graphics/chest.png").convert_alpha()
openImg = pg.transform.scale(openImg, (w//37, h//25))
closedImg = pg.image.load("Graphics/closedChest.png").convert_alpha()
closedImg = pg.transform.scale(closedImg, (w//37, h//25))
keyImg = pg.image.load("Graphics/key.png").convert_alpha()
keyImg = pg.transform.scale(keyImg, (w//37, h//25))
potionImg = pg.image.load("Graphics/potion.png").convert_alpha()
potionImg = pg.transform.scale(potionImg, (w//37, h//25))
sheildImg = pg.image.load("Graphics/sheild.png").convert_alpha()
sheildImg = pg.transform.scale(sheildImg, (w//37, h//25))
bubbleImg = pg.image.load("Graphics/bubble.png").convert_alpha()
bubbleImg = pg.transform.scale(bubbleImg, (w//37, h//25))

images = {
    0: wallImg,
    1: floorImg,
    2: doorImg,
    3: closedImg,
    4: openImg,
    5: playerImg,
    6: enemiesImg,
    7: routeImg,
    8: keyImg,
    9: potionImg,
    10: sheildImg,
    11: bubbleImg
}

clock = pg.time.Clock()
running = True

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screen.fill((0, 0, 0))
    # draw your maze here
    pg.display.flip()
    clock.tick(60)
    
pg.quit()