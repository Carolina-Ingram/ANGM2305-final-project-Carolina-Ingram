import pygame


# Plan for symbol drawing system:
# 1) Start with a keyboard drawing system
#       - Create a class for the symbol
#       - Use an update_surface function to draw different symbols onto the 
#         symbol surface when supplied with the associated symbol name
#       - Use event loop to detect keyboard input and supply the correct 
#         symbol name to update_surface
# 2) Expand drawing system to use UI if there's time


class Symbol():

    def __init__(self, stitch, is_dead):
        self.size = 30
        self.stitch = stitch
        self.pos = ((1280-self.size)//2, (800-self.size)//2)
        self.death = is_dead
        self.color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface(self.stitch)

    def update_surface(self, stitch):
        surf = pygame.Surface((self.size,self.size))
        surf.fill(pygame.Color(255, 255, 255))
        if stitch == "chain":
            pygame.draw.ellipse(surf, self.color, (0, self.size//4, 
                                                   self.size, self.size//2), 4)
        surf.set_colorkey((255, 255, 255), 0)
        return surf

    def draw(self, surface):
        if self.death == True:
            return
        else:
            surface.blit(self.surface, self.pos)


def main():
    pygame.init()
    pygame.display.set_caption("Crochet Pattern Maker")
    clock = pygame.time.Clock()
    resolution = (1280, 800)
    screen = pygame.display.set_mode(resolution, flags=pygame.FULLSCREEN)
    symbol = Symbol(stitch="chain",is_dead=False)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_BACKSPACE:
                    symbol = Symbol(is_dead=True)
        bg_grey = pygame.Color((200, 200, 200))          
        screen.fill(bg_grey)
        symbol.draw(screen)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()