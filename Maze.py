from GraphicsHandler import images, screen

print(images.keys())

class Maze:
    global screen
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[0 for _ in range(width)] for _ in range(height)]

    def pad(self, screen):
        pass

    def blank(self, screen):
        pass


    def render(self, map, images, screenSize):

        mx, my = map.size()
        mapAspectRatio = my / mx

        sx, sy = screenSize
        screenAspectRatio = sy / sx

        screen = None
        
        self.pad(self.blank(screen))

        if abs(mapAspectRatio - screenAspectRatio) < TESTED_VALUE:

            screenSizeFactorY = my / sy
            screenSizeFactorX = mx / sx

            for x in range(mx):
                for y in range(my):
                    tile = map[x][y]
                    screenPos = (x * screenSizeFactorX, y * screenSizeFactorY)
                    screen.blit(images[tile], screenPos)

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