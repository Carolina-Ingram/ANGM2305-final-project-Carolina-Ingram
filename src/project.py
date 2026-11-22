import pygame
import sys


# Plan for symbol drawing system:
# 1) Start with a keyboard drawing system
#       - Create a class for the symbol
#       - Use an update_surface function to draw different symbols onto the 
#         symbol surface when supplied with the associated symbol name
#       - Use event loop to detect keyboard input and supply the correct 
#         symbol name to update_surface
# 2) Expand drawing system to use UI if there's time


class ChButton():

    def __init__(self):
        self.pos = (10, 10)
        self.width = 50
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Ch", True, self.font_color)
        text_w, text_h = self.font.size("Ch")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class ScButton():

    def __init__(self):
        self.pos = (70, 10)
        self.width = 50
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Sc", True, self.font_color)
        text_w, text_h = self.font.size("Sc")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class ScIncButton():

    def __init__(self):
        self.pos = (130, 10)
        self.width = 80
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Sc Inc", True, self.font_color)
        text_w, text_h = self.font.size("Sc Inc")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class ScDecButton():

    def __init__(self):
        self.pos = (220, 10)
        self.width = 80
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Sc Dec", True, self.font_color)
        text_w, text_h = self.font.size("Sc Dec")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class HdcButton():

    def __init__(self):
        self.pos = (310, 10)
        self.width = 60
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Hdc", True, self.font_color)
        text_w, text_h = self.font.size("Hdc")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class HdcIncButton():

    def __init__(self):
        self.pos = (380, 10)
        self.width = 90
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Hdc Inc", True, self.font_color)
        text_w, text_h = self.font.size("Hdc Inc")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class HdcDecButton():

    def __init__(self):
        self.pos = (480, 10)
        self.width = 90
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Hdc Dec", True, self.font_color)
        text_w, text_h = self.font.size("Hdc Dec")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class DcButton():

    def __init__(self):
        self.pos = (580, 10)
        self.width = 50
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Dc", True, self.font_color)
        text_w, text_h = self.font.size("Dc")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class DcIncButton():

    def __init__(self):
        self.pos = (640, 10)
        self.width = 80
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Dc Inc", True, self.font_color)
        text_w, text_h = self.font.size("Dc Inc")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class DcDecButton():

    def __init__(self):
        self.pos = (730, 10)
        self.width = 80
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Dc Dec", True, self.font_color)
        text_w, text_h = self.font.size("Dc Dec")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class TcButton():

    def __init__(self):
        self.pos = (820, 10)
        self.width = 50
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Tc", True, self.font_color)
        text_w, text_h = self.font.size("Tc")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class TcIncButton():

    def __init__(self):
        self.pos = (880, 10)
        self.width = 80
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Tc Inc", True, self.font_color)
        text_w, text_h = self.font.size("Tc Inc")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class TcDecButton():

    def __init__(self):
        self.pos = (970, 10)
        self.width = 80
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Tc Dec", True, self.font_color)
        text_w, text_h = self.font.size("Tc Dec")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class ExportButton():

    def __init__(self):
        self.pos = (1060, 10)
        self.width = 210
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.font_color, (0, 0, self.width, self.height), 2)
        button_text = self.font.render("Export Pattern as Png", True, self.font_color)
        text_w, text_h = self.font.size("Export Pattern as Png")
        surf.blit(button_text, ((self.width-text_w)//2, (self.height-text_h)//2))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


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
        if stitch == "Ch":
            pygame.draw.ellipse(surf, self.color, (w//3, h-(h//6), 
                                                   w//3, h//6), 3)
        elif stitch == "Sc":
            pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h-(h//3)), 
                             ((w//2)-((w//w)//w), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h-(h//6)-(h//h)), 
                             (w-(w//3), h-(h//6)-(h//h)), 3)
        elif stitch == "Hdc":
            pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h//3), 
                             ((w//2)-((w//w)//w), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h//3), 
                             (w-(w//3), h//3), 3)
        elif stitch == "Dc":
            pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h//3), 
                             ((w//2)-((w//w)//w), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h//3), 
                             (w-(w//3), h//3), 3)
            pygame.draw.line(surf, self.color, ((w//3)+(w//9), 
                                                (h-(h//3)-(h//9))), 
                             (w-(w//3)-(w//9), (h-(h//3))), 3)
        elif stitch == "Tc":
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
        elif stitch == "Sc Inc":
            pygame.draw.line(surf, self.color, (w//3, h-(h//3)), (w//2, h), 3)
            pygame.draw.line(surf, self.color, (w-(w//3), h-(h//3)), 
                             (w//2, h), 3)
        elif stitch == "Hdc Inc":
            pygame.draw.line(surf, self.color, ((w//9)+(w//9), h//3), 
                             (w//2, h), 3)
            pygame.draw.line(surf, self.color, (w-(w//9)-(w//9), h//3), 
                             (w//2, h), 3)
            pygame.draw.line(surf, self.color, (w//18, h//3), 
                             ((w//3)+(w//18), h//3), 3)
            pygame.draw.line(surf, self.color, (w-(w//18), h//3), 
                             (w-(w//3)-(w//18), h//3), 3)
        elif stitch == "Dc Inc":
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
        elif stitch == "Tc Inc":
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
        elif stitch == "Sc Dec":
            pygame.draw.line(surf, self.color, (w//2, h-(h//3)), (w//3, h), 3)
            pygame.draw.line(surf, self.color, (w//2, h-(h//3)), 
                             (w-(w//3), h), 3)
        elif stitch == "Hdc Dec":
            pygame.draw.line(surf, self.color, (w//2, h//3), 
                             ((w//9)+(w//9), h), 3)
            pygame.draw.line(surf, self.color, (w//2, h//3), 
                             (w-(w//9)-(w//9), h), 3)
            pygame.draw.line(surf, self.color, (w//3, h//3), 
                             (w-(w//3), h//3), 3)
        elif stitch == "Dc Dec":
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
        elif stitch == "Tc Dec":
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
    symbol = Symbol(stitch="Tc Dec",is_dead=False)
    chbutton = ChButton()
    scbutton = ScButton()
    scincbutton = ScIncButton()
    scdecbutton = ScDecButton()
    hdcbutton = HdcButton()
    hdcincbutton = HdcIncButton()
    hdcdecbutton = HdcDecButton()
    dcbutton = DcButton()
    dcincbutton = DcIncButton()
    dcdecbutton = DcDecButton()
    tcbutton = TcButton()
    tcincbutton = TcIncButton()
    tcdecbutton = TcDecButton()
    exportbutton = ExportButton()
    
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

            elif event.type == pygame.MOUSEBUTTONDOWN:
                x = event.pos[0]
                y = event.pos[1]
                if (x in range(10, 60)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Ch",is_dead=False)
                elif (x in range(70, 120)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Sc",is_dead=False)
                elif (x in range(130, 210)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Sc Inc",is_dead=False)
                elif (x in range(220, 300)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Sc Dec",is_dead=False)
                elif (x in range(310, 370)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Hdc",is_dead=False)
                elif (x in range(380, 470)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Hdc Inc",is_dead=False)
                elif (x in range(480, 570)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Hdc Dec",is_dead=False)
                elif (x in range(580, 630)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Dc",is_dead=False)
                elif (x in range(640, 720)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Dc Inc",is_dead=False)
                elif (x in range(730, 810)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Dc Dec",is_dead=False)
                elif (x in range(820, 870)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Tc",is_dead=False)
                elif (x in range(880, 960)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Tc Inc",is_dead=False)
                elif (x in range(970, 1050)) and (y in range(10, 50)):
                    symbol = Symbol(stitch="Tc Dec",is_dead=False)
                elif (x in range(1060, 1270)) and (y in range(10, 50)):
                    pass

        # buttons.update(dt)        
        bg_grey = pygame.Color((200, 200, 200))          
        screen.fill(bg_grey)
        symbol.draw(screen)
        chbutton.draw(screen)
        scbutton.draw(screen)
        scincbutton.draw(screen)
        scdecbutton.draw(screen)
        hdcbutton.draw(screen)
        hdcincbutton.draw(screen)
        hdcdecbutton.draw(screen)
        dcbutton.draw(screen)
        dcincbutton.draw(screen)
        dcdecbutton.draw(screen)
        tcbutton.draw(screen)
        tcincbutton.draw(screen)
        tcdecbutton.draw(screen)
        exportbutton.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()