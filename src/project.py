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

    def __init__(self, screen_width, screen_height, is_dead, size=50):
        self.size = size
        self.pos = ((screen_width-self.size)//2, (screen_height-self.size)//2)
        self.death = is_dead
        self.color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.size,self.size))
        surf.fill(self.color)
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

    # referenced https://github.com/pygame-community/pygame-ce/issues/1221 to 
    # access, store, and use device screen dimensions
    get_device_size = pygame.display.Info()
    resolution = (get_device_size.current_w, get_device_size.current_h)
    screen = pygame.display.set_mode(resolution, flags=pygame.FULLSCREEN)
    symbol = Symbol(screen_width=screen.width, screen_height=screen.height, 
                    is_dead=False)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_BACKSPACE:
                    symbol = Symbol(screen_width=screen.width, 
                                    screen_height=screen.height, is_dead=True)
        bg_grey = pygame.Color((200, 200, 200))          
        screen.fill(bg_grey)
        symbol.draw(screen)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()