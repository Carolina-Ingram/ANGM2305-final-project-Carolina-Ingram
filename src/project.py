import pygame


# Plan for symbol drawing system:
# 1) Start with a keyboard drawing system
#       - Create a class for the symbol
#       - Use an update_surface function to draw different symbols onto the 
#         symbol surface when supplied with the associated symbol name
#       - Use event loop to detect keyboard input and supply the correct 
#         symbol name to update_surface
# 2) Expand drawing system to use UI if there's time
    

class Button():

    def __init__(self, pos=(10, 10), width=80, height=40, text="Ch"):
        self.pos = pos
        self.width = width
        self.height = height
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.text = text
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render(self.text, True, self.font_color)
        text_w, text_h = self.font.size(self.text)
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class ButtonBar():

    def __init__(self):
        self.pos = (10, 10)
        self.width = 80
        self.height = 40
        self.text = "Ch"
        self.buttons = []

    def update(self, dt):
        button = Button(self.pos, self.width, self.height, self.text)
        for count in range(13):
            self.buttons.insert(0, button)
            self._update_pos()
            self._update_text(count)

    def _update_pos(self):
        x, y = self.pos
        x += (self.width + 10)
        self.pos = (x, y)

    def _update_text(self, count):
        if count == 1:
            self.text = "Sc"
        elif count == 2:
            self.text = "Sc inc"
        elif count == 3:
            self.text = "Sc dec"
        elif count == 4:
            self.text = "Hdc"
        elif count == 5:
            self.text = "Hdc inc"
        elif count == 6:
            self.text = "Hdc dec"
        elif count == 7:
            self.text = "Dc"
        elif count == 8:
            self.text = "Dc inc"
        elif count == 9:
            self.text = "Dc dec"
        elif count == 10:
            self.text = "Tc"
        elif count == 11:
            self.text = "Tc inc"
        elif count == 12:
            self.text = "Tc dec"

    def draw(self, surface):
        for button in self.buttons:
            button.draw(surface)


class Symbol():

    def __init__(self, stitch, is_dead):
        self.size = 60
        self.stitch = stitch
        self.pos = ((1280-self.size)//2, (800-self.size)//2)
        self.death = is_dead
        self.color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface(self.stitch)

    def update_surface(self, stitch):
        surf = pygame.Surface((self.size,self.size))
        w = surf.width
        h = surf.height
        surf.fill(pygame.Color(255, 255, 255))
        if stitch == "chain":
            pygame.draw.ellipse(surf, self.color, (w//3, h-(h//6), 
                                                   w//3, h//6), 3)
        elif stitch == "single crochet":
            pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h-(h//3)), 
                             ((w//2)-((w//w)//w), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h-(h//6)-(h//h)), 
                             (w-(w//3), h-(h//6)-(h//h)), 3)
        elif stitch == "half double crochet":
            pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h//3), 
                             ((w//2)-((w//w)//w), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h//3), 
                             (w-(w//3), h//3), 3)
        elif stitch == "double crochet":
            pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h//3), 
                             ((w//2)-((w//w)//w), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h//3), 
                             (w-(w//3), h//3), 3)
            pygame.draw.line(surf, self.color, ((w//3)+(w//9), 
                                                (h-(h//3)-(h//9))), 
                             (w-(w//3)-(w//9), (h-(h//3))), 3)
        elif stitch == "treble crochet":
            pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), 
                                                (h//9)+(h//9)), 
                             ((w//2)-((w//w)//w), h), 3)
            pygame.draw.line(surf, self.color, (w//3, (h//9)+(h//9)), 
                             (w-(w//3), (h//9)+(h//9)), 3)
            pygame.draw.line(surf, self.color, ((w//3)+(w//9), 
                                                (h-(h//3)-(h//9)-(h//9))), 
                             (w-(w//3)-(w//9), (h-(h//3)-(h/9))), 3)
            pygame.draw.line(surf, self.color, ((w//3)+(w//9), 
                                                (h-(h//3)-(h//9))), 
                             (w-(w//3)-(w//9), (h-(h//3))), 3)
        elif stitch == "single crochet increase":
            pygame.draw.line(surf, self.color, (w//3, h-(h//3)), (w//2, h), 3)
            pygame.draw.line(surf, self.color, (w-(w//3), h-(h//3)), 
                             (w//2, h), 3)
        elif stitch == "half double crochet increase":
            pygame.draw.line(surf, self.color, ((w//9)+(w//9), h//3), 
                             (w//2, h), 3)
            pygame.draw.line(surf, self.color, (w-(w//9)-(w//9), h//3), 
                             (w//2, h), 3)
            pygame.draw.line(surf, self.color, (w//18, h//3), 
                             ((w//3)+(w//18), h//3), 3)
            pygame.draw.line(surf, self.color, (w-(w//18), h//3), 
                             (w-(w//3)-(w//18), h//3), 3)
        elif stitch == "double crochet increase":
            pygame.draw.line(surf, self.color, ((w//9)+(w//9), h//3), 
                             (w//2, h), 3)
            pygame.draw.line(surf, self.color, (w-(w//9)-(w//9), h//3), 
                             (w//2, h), 3)
            pygame.draw.line(surf, self.color, (w//18, h//3), 
                             ((w//3)+(w//18), h//3), 3)
            pygame.draw.line(surf, self.color, (w-(w//18), h//3), 
                             (w-(w//3)-(w//18), h//3), 3)
            pygame.draw.line(surf, self.color, ((w//9)+(w//9), 
                                                h-(h//3)-(h//9)), 
                                                ((w//3)+(w//9), h-(h//3)), 3)
            pygame.draw.line(surf, self.color, (w-(w//3)-(w//9), 
                                                h-(h//3)-(h//9)), 
                                                (w-(w//9)-(w//9), h-(h//3)), 3)
        elif stitch == "treble crochet increase":
            pygame.draw.line(surf, self.color, ((w//9)+(w//9), (h//9)+(h//9)), 
                             (w//2, h),3)
            pygame.draw.line(surf, self.color, (w-(w//9)-(w//9), 
                                                (h//9)+(h//9)), (w//2, h),3)
            pygame.draw.line(surf, self.color, ((w//18), (h//9)+(h//9)), 
                             ((w//3)+(w//18), (h//9)+(h//9)), 3)
            pygame.draw.line(surf, self.color, (w-(w//3)-(w//18), 
                                                (h//9)+(h//9)), 
                                                (w-(w//18), (h//9)+(h//9)), 3)
            pygame.draw.line(surf, self.color, ((w//9)+(w//9), 
                                                h-(h//3)-(h//9)), 
                                                ((w//3)+(w//9), h-(h//3)), 3)
            pygame.draw.line(surf, self.color, (w-(w//3)-(w//9), 
                                                h-(h//3)-(h//9)), 
                                                (w-(w//9)-(w//9), h-(h//3)), 3)
            pygame.draw.line(surf, self.color, ((w//9)+(w//9), (h//3)+(h//9)), 
                             ((w//3)+(w//9), h-(h//3)-(h//9)), 3)
            pygame.draw.line(surf, self.color, (w-(w//3)-(w//9), (h//3)+(h//9))
                             , (w-(w//9)-(w//9), h-(h//3)-(h//9)), 3)
        elif stitch == "single crochet decrease":
            pygame.draw.line(surf, self.color, (w//2, h-(h//3)), (w//3, h), 3)
            pygame.draw.line(surf, self.color, (w//2, h-(h//3)), 
                             (w-(w//3), h), 3)
        elif stitch == "half double crochet decrease":
            pygame.draw.line(surf, self.color, (w//2, h//3), 
                             ((w//9)+(w//9), h), 3)
            pygame.draw.line(surf, self.color, (w//2, h//3), 
                             (w-(w//9)-(w//9), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h//3), 
                             (w-(w//3), h//3), 3)
        elif stitch == "double crochet decrease":
            pygame.draw.line(surf, self.color, (w//2, h//3), 
                             ((w//9)+(w//9), h), 3)
            pygame.draw.line(surf, self.color, (w//2, h//3), 
                             (w-(w//9)-(w//9), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h//3), 
                             (w-(w//3), h//3), 3)
            pygame.draw.line(surf, self.color, ((w//9)+(w//9)+(w//18), 
                                                h-(h//3)-(h//9)), 
                                                ((w//3)+(w//9)+(w//18), 
                                                 h-(h//3)), 3)
            pygame.draw.line(surf, self.color, ((w//3)+(w//9)+(w//18), 
                                                h-(h//3)-(h//9)), 
                                                (w-(w//9)-(w//9)-(w//18), 
                                                 h-(h//3)), 3)
        elif stitch == "treble crochet decrease":
            pygame.draw.line(surf, self.color, (w//2, (h//9)+(h//9)), 
                             ((w//9)+(w//9), h), 3)
            pygame.draw.line(surf, self.color, (w//2, (h//9)+(h//9)), 
                             (w-(w//9)-(w//9), h), 3)
            pygame.draw.line(surf, self.color, (w//3, (h//9)+(h//9)), 
                             (w-(w//3), (h//9)+(h//9)), 3)
            pygame.draw.line(surf, self.color, ((w//3)-(w//18), 
                                                h-(h//3)-(h//9)), 
                                                (w//2, h-(h//3)), 3)
            pygame.draw.line(surf, self.color, ((w//3)-(w//18), 
                                                (h//3)+(h//9)), 
                                                (w-(w//3)+(w//18), 
                                                 h-(h//3)), 3)
            pygame.draw.line(surf, self.color, (w//2, (h//3)+(h//9)), 
                             (w-(w//3)+(w//18), h-(h//3)-(h//9)), 3)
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
    dt = 0
    resolution = (1280, 800)
    screen = pygame.display.set_mode(resolution, flags=pygame.FULLSCREEN)
    symbol = Symbol(stitch="treble crochet decrease",is_dead=False)
    buttons = ButtonBar()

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

        buttons.update(dt)        
        bg_grey = pygame.Color((200, 200, 200))          
        screen.fill(bg_grey)
        symbol.draw(screen)
        buttons.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()