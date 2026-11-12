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
        self.pos = (screen_width-self.size, screen_height-self.size)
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


def toggle_to_fullscreen(device_size, flag):
    pygame.display.set_mode(device_size, flag)
    pygame.display.toggle_fullscreen()


def minimize_window(window_resolution, flag):
    pygame.display.toggle_fullscreen()
    pygame.display.set_mode(window_resolution, flag)


def main():
    pygame.init()
    pygame.display.set_caption("Crochet Pattern Maker")
    clock = pygame.time.Clock()

    # referenced https://github.com/pygame-community/pygame-ce/issues/1221 to 
    # access, store, and use device screen dimensions
    get_device_size = pygame.display.Info()
    device_width = get_device_size.current_w
    device_height = get_device_size.current_h
    device_size = (device_width, device_height)
    window_resolution = (device_width//2, device_height//2)
    flag = pygame.SCALED
    screen = pygame.display.set_mode(window_resolution, flag)
    symbol = Symbol(screen_width=screen.width, screen_height=screen.height, 
                    is_dead=False)

    running = True
    f_count = 0
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                # referenced https://github.com/pygame-community/pygame-ce/issues/1221 
                # to fix windows resizing issue when toggling between the 
                # minimized window and fullscreen 
                elif event.key == pygame.K_f:
                    if f_count == 1:
                        minimize_window(window_resolution, flag)
                        f_count = 0
                    else:
                        toggle_to_fullscreen(device_size, flag)
                        f_count += 1  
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