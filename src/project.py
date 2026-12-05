import os
import pygame


def main():
    pygame.init()
    pygame.display.set_caption("Crochet Pattern Maker")
    clock = pygame.time.Clock()
    dt = 0
    resolution = (1280, 800)
    page_size = (1240, 720)
    screen = pygame.display.set_mode(resolution, flags=pygame.FULLSCREEN)
    buttons = ButtonBar()
    page = Page(page_size)
    symbols = Symbols(page_size)
    symbol_highlight = SymbolHighlight(symbols.selected_symbols)
    edit_instructions = EditInstructions(symbols.selected_symbols)
    outofbounds_error = ErrorMessage(False, 
                                      "Can't move symbols off the page.")
    rotate_error = ErrorMessage(False, 
                                      "Can only rotate one symbol at a time.")
    export_error = ErrorMessage(False, 
                                      "Unselect symbols to export pattern.")
    filename_error = ErrorMessage(False, "Too many files to export pattern.")
    export_confirmation = ExportConfirmation(False, filename="Pattern")


    running = True
    cooldown = 250
    key_time = 0
    while running:
        for event in pygame.event.get():
            pygame.key.set_repeat(60)

            if event.type == pygame.QUIT:
                running = False
    
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                for symbol in symbols.selected_symbols:
                    if event.key == pygame.K_UP and ((
                        symbol_highlight.pos[1] - 5) >= 60):
                        symbols.move_symbol(symbol, "up")
                        symbol_highlight.update_least_greatest()
                    elif event.key == pygame.K_UP and ((
                        symbol_highlight.pos[1] - 5) < 60):
                        outofbounds_error = outofbounds_error = ErrorMessage(
                            True, "Can't move symbols off the page.")
                    elif event.key == pygame.K_DOWN and ((
                        symbol_highlight.pos[1] + symbol_highlight.height + 5)
                        <= 750):
                        symbols.move_symbol(symbol, "down")
                        symbol_highlight.update_least_greatest()
                    elif event.key == pygame.K_DOWN and ((
                        symbol_highlight.pos[1] + symbol_highlight.height + 5)
                        > 750):
                        outofbounds_error = outofbounds_error = ErrorMessage(
                            True, "Can't move symbols off the page.")
                    elif event.key == pygame.K_RIGHT and ((
                        symbol_highlight.pos[0] + symbol_highlight.width + 5)
                        <= 1260):
                        symbols.move_symbol(symbol, "right")
                        symbol_highlight.update_least_greatest()
                    elif event.key == pygame.K_RIGHT and ((
                        symbol_highlight.pos[0] + symbol_highlight.width + 5)
                        > 1260):
                        outofbounds_error = outofbounds_error = ErrorMessage(
                            True, "Can't move symbols off the page.")
                    elif event.key == pygame.K_LEFT and ((
                        symbol_highlight.pos[0] - 5) >= 20):
                        symbols.move_symbol(symbol, "left")
                        symbol_highlight.update_least_greatest()
                    elif event.key == pygame.K_LEFT and ((
                        symbol_highlight.pos[0] -5) < 20):
                        outofbounds_error = outofbounds_error = ErrorMessage(
                            True, "Can't move symbols off the page.")
                    elif event.key == pygame.K_COMMA:
                        time_now = pygame.time.get_ticks()
                        if (key_time + cooldown < time_now) and (len(
                            symbols.selected_symbols) > 1):
                            rotate_error = ErrorMessage(
                                True, "Can only rotate one symbol at a time.")
                        elif (key_time + cooldown < time_now) and (len(
                            symbols.selected_symbols) == 1):
                            symbols.rotate_symbol(symbol, "counter clockwise")
                            key_time = time_now
                    elif event.key == pygame.K_PERIOD:
                        time_now = pygame.time.get_ticks()
                        if (key_time + cooldown < time_now) and (len(
                            symbols.selected_symbols) > 1):
                            rotate_error = ErrorMessage(
                                True, "Can only rotate one symbol at a time.")
                        elif (key_time + cooldown < time_now) and (len(
                            symbols.selected_symbols) == 1):
                            symbols.rotate_symbol(symbol, "clockwise")
                            key_time = time_now
                    elif event.key == pygame.K_BACKSPACE:
                        time_now = pygame.time.get_ticks()
                        if (key_time + cooldown < time_now):
                            symbol.death = True
                            symbols.selected_symbols.remove(symbol)
                            symbols.symbols.remove(symbol)
                            key_time = time_now

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                x = mouse_pos[0]
                y = mouse_pos[1]
                if (x in range(10, 60)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Ch")
                elif (x in range(70, 120)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Sc")
                elif (x in range(130, 210)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Sc Inc")
                elif (x in range(220, 300)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Sc Dec")
                elif (x in range(310, 370)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Hdc")
                elif (x in range(380, 470)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Hdc Inc")
                elif (x in range(480, 570)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Hdc Dec")
                elif (x in range(580, 630)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Dc")
                elif (x in range(640, 720)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Dc Inc")
                elif (x in range(730, 810)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Dc Dec")
                elif (x in range(820, 870)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Tc")
                elif (x in range(880, 960)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Tc Inc")
                elif (x in range(970, 1050)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Tc Dec")
                elif (x in range(1060, 1120)) and (y in range(10, 50)):
                    symbols.birth_new_symbol("Sl St")
                elif (len(symbols.selected_symbols) > 0) and (
                    x in range(1140, 1270)) and (y in range(10, 50)):
                    export_error = ErrorMessage(True, 
                                      "Unselect symbols to export pattern.")
                elif (len(symbols.selected_symbols) == 0) and (
                    x in range(1140, 1270)) and (y in range(10, 50)):
                    filename = export_pattern(screen, page_size)
                    if filename == "too many files":
                        filename_error = ErrorMessage(
                            True, "Too many files to export pattern.")
                    else:
                        export_confirmation = ExportConfirmation(
                            True, filename)
                elif (export_confirmation.active == True) and (
                    x in range(432, 622)) and (y in range(450, 510)):
                    export_confirmation = ExportConfirmation(
                        False, filename="Pattern")
                elif (export_confirmation.active == True) and (
                    x in range(641, 849)) and (y in range(450, 510)):
                    running = False
                elif ((rotate_error.active == True) or (
                    export_error.active == True) or (
                        outofbounds_error.active == True) or (
                            filename_error.active == True)) and (
                                x in range(605, 675)) and (
                                    y in range(430, 480)):
                    rotate_error = ErrorMessage(
                        False, "Can only rotate one symbol at a time.")
                    export_error = ErrorMessage(
                        False, "Unselect symbols to export pattern.")
                    outofbounds_error = ErrorMessage(
                        False, "Can't move symbols off the page.")
                    filename_error = ErrorMessage(
                        False, "Too many files to export pattern.")
                for symbol in symbols.symbols:
                    if (x in range(symbol.pos[0], (symbol.pos[0])+60)
                        ) and (y in range(symbol.pos[1], (symbol.pos[1])+60)):
                        if symbol not in symbols.selected_symbols:
                            symbols.selected_symbols.append(symbol)
                            symbol_highlight.update_least_greatest()
                        else:
                            symbols.selected_symbols.remove(symbol)
                            symbol_highlight.update_least_greatest()
                    elif ((len(symbols.selected_symbols) > 0) and 
                          (x not in range(symbol.pos[0], (symbol.pos[0])+60)) 
                          and (y not in range(symbol.pos[1], 
                                              (symbol.pos[1])+60))):
                        if symbol in symbols.selected_symbols:
                            symbols.selected_symbols.remove(symbol)
                            symbol_highlight.update_least_greatest()


        bg_grey = pygame.Color((200, 200, 200))          
        screen.fill(bg_grey)
        buttons.draw(screen)
        page.draw(screen)
        symbols.draw(screen)
        symbol_highlight.draw(screen)
        edit_instructions.draw(screen)
        outofbounds_error.draw(screen)
        rotate_error.draw(screen)
        export_error.draw(screen)
        filename_error.draw(screen)
        export_confirmation.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)
    pygame.quit()


def export_pattern(surface, resolution):
    order = 1
    filename = f"pattern_{order:03}.png"
    path = os.path.join("pattern_exports", filename)
    while os.path.exists(path) == True:
        order += 1
        if order == 1000:
            return "too many files"
        else:
            filename = f"pattern_{order:03}.png"
            path = os.path.join("pattern_exports", filename)
    cropped_surf = pygame.Surface(resolution)
    cropped_surf.blit(surface, (0, 0), (23, 63, resolution[0]-3, 
                                        resolution[1]-3))
    pygame.image.save(cropped_surf, path)
    return filename


class ButtonBar():

    def __init__(self):
        self.pos = (10, 10)
        self.width = 1260
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.transparent_color = pygame.Color(255, 0, 0)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.stored_surface = pygame.Surface((self.width, self.height))
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.transparent_color)
        self._add_button(surf, "Ch", 50, 0)
        self._add_button(surf, "Sc", 50, 60)
        self._add_button(surf, "Sc Inc", 80, 120)
        self._add_button(surf, "Sc Dec", 80, 210)
        self._add_button(surf, "Hdc", 60, 300)
        self._add_button(surf, "Hdc Inc", 90, 370)
        self._add_button(surf, "Hdc Dec", 90, 470)
        self._add_button(surf, "Dc", 50, 570)
        self._add_button(surf, "Dc Inc", 80, 630)
        self._add_button(surf, "Dc Dec", 80, 720)
        self._add_button(surf, "Tc", 50, 810)
        self._add_button(surf, "Tc Inc", 80, 870)
        self._add_button(surf, "Tc Dec", 80, 960)
        self._add_button(surf, "Sl St", 70, 1050)
        self._add_button(surf, "Export Png", 130, 1130)
        surf.set_colorkey(self.transparent_color)
        return surf

    def _add_button(self, surf, action, width, pos):
        button = pygame.Surface((width, 40))
        button.fill(self.color)
        pygame.draw.rect(button, self.font_color, (0, 0, width, 40), 2)
        button_text = self.font.render(action, True, self.font_color)
        text_w, text_h = self.font.size(action)
        button.blit(button_text, (((width-text_w)//2), (40-text_h)//2))
        surf.blit(button, ((pos, 0)))
        self.stored_surface = surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class Page():

    def __init__(self, page_size):
        self.pos = (20, 60)
        self.width = page_size[0]
        self.height = page_size[1]
        self.color = pygame.Color(255, 255, 255)
        self.outline_color = pygame.Color(100, 100, 100)
        self.surface = self.update()

    def update(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        pygame.draw.rect(surf, self.outline_color, (0, 0, self.width, 
                                                    self.height), 2)
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class Symbol():

    def __init__(self, pos, stitch):
        self.size = 60
        self.stitch = stitch
        self.pos = pos
        self.death = False
        self.color = pygame.Color(0, 0, 0)
        self.stored_surface = pygame.Surface((self.size, self.size))
        self.angle = 0
        self.surface = self.update_surface(self.stitch, "none")

    def update_surface(self, stitch, direction):
        surf = pygame.Surface((self.size,self.size))
        w = surf.width
        h = surf.height
        center = ((w//2, h//2))
        surf.fill(pygame.Color(255, 255, 255))
        self._draw_symbol(surf, stitch, w, h)
        surf.set_colorkey((255, 255, 255))
        self.stored_surface = surf
        if direction != "none":
            self._rotate_symbol(self.stored_surface, direction, center)
        surf.set_colorkey((255, 255, 255))
        return surf

    def _draw_symbol(self, surf, stitch, w, h):
        if stitch == "Ch":
            self._draw_ch(surf, w, h)
        elif stitch == "Sc":
            self._draw_sc(surf, w, h)
        elif stitch == "Hdc":
            self._draw_hdc(surf, w, h)
        elif stitch == "Dc":
            self._draw_dc(surf, w, h)
        elif stitch == "Tc":
            self._draw_tc(surf, w, h)
        elif stitch == "Sc Inc":
            self._draw_scinc(surf, w, h)
        elif stitch == "Hdc Inc":
            self._draw_hdcinc(surf, w, h)
        elif stitch == "Dc Inc":
            self._draw_dcinc(surf, w, h)
        elif stitch == "Tc Inc":
            self._draw_tcinc(surf, w, h)
        elif stitch == "Sc Dec":
            self._draw_scdec(surf, w, h)
        elif stitch == "Hdc Dec":
            self._draw_hdcdec(surf, w, h)
        elif stitch == "Dc Dec":
            self._draw_dcdec(surf, w, h)
        elif stitch == "Tc Dec":
            self._draw_tcdec(surf, w, h)
        elif stitch == "Sl St":
            self._draw_slst(surf, w, h)
        return surf

    def _draw_ch(self, surf, w, h):
        pygame.draw.ellipse(surf, self.color, (w//3, h-(h//6), w//3, h//6), 3)
        return surf

    def _draw_sc(self, surf, w, h):
        pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h-(h//3)), 
                         ((w//2)-((w//w)//w), h), 3)
        pygame.draw.line(surf, self.color, (w//3, h-(h//6)-(h//h)), 
                         (w-(w//3), h-(h//6)-(h//h)), 3)
        return surf
    
    def _draw_hdc(self, surf, w, h):
        pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h//3), 
                         ((w//2)-((w//w)//w), h), 3)
        pygame.draw.line(surf, self.color, (w//3, h//3), 
                         (w-(w//3), h//3), 3)
        return surf
    
    def _draw_dc(self, surf, w, h):
        pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), h//3), 
                         ((w//2)-((w//w)//w), h), 3)
        pygame.draw.line(surf, self.color, (w//3, h//3), (w-(w//3), h//3), 3)
        pygame.draw.line(surf, self.color, ((w//3)+(w//9), (h-(h//3)-(h//9))), 
                         (w-(w//3)-(w//9), (h-(h//3))), 3)
        return surf
    
    def _draw_tc(self, surf, w, h):
        pygame.draw.line(surf, self.color, ((w//2)-((w//w)//w), (h//9)+(h//9)), 
                         ((w//2)-((w//w)//w), h), 3)
        pygame.draw.line(surf, self.color, (w//3, (h//9)+(h//9)), 
                         (w-(w//3), (h//9)+(h//9)), 3)
        pygame.draw.line(surf, self.color, 
                         ((w//3)+(w//9), (h-(h//3)-(h//9)-(h//9))), 
                         (w-(w//3)-(w//9), (h-(h//3)-(h/9))), 3)
        pygame.draw.line(surf, self.color, ((w//3)+(w//9), (h-(h//3)-(h//9))), 
                         (w-(w//3)-(w//9), (h-(h//3))), 3)
        return surf
    
    def _draw_scinc(self, surf, w, h):
        pygame.draw.line(surf, self.color, (w//3, h-(h//3)), (w//2, h), 3)
        pygame.draw.line(surf, self.color, (w-(w//3), h-(h//3)), (w//2, h), 3)
        return surf
    
    def _draw_hdcinc(self, surf, w, h):
        pygame.draw.line(surf, self.color, ((w//9)+(w//9), h//3), (w//2, h), 3)
        pygame.draw.line(surf, self.color, (w-(w//9)-(w//9), h//3), 
                         (w//2, h), 3)
        pygame.draw.line(surf, self.color, (w//18, h//3), 
                         ((w//3)+(w//18), h//3), 3)
        pygame.draw.line(surf, self.color, (w-(w//18), h//3), 
                         (w-(w//3)-(w//18), h//3), 3)
        return surf
    
    def _draw_dcinc(self, surf, w, h):
        pygame.draw.line(surf, self.color, ((w//9)+(w//9), h//3), (w//2, h), 3)
        pygame.draw.line(surf, self.color, (w-(w//9)-(w//9), h//3), 
                         (w//2, h), 3)
        pygame.draw.line(surf, self.color, (w//18, h//3), 
                         ((w//3)+(w//18), h//3), 3)
        pygame.draw.line(surf, self.color, (w-(w//18), h//3), 
                         (w-(w//3)-(w//18), h//3), 3)
        pygame.draw.line(surf, self.color, ((w//9)+(w//9), h-(h//3)-(h//9)), 
                         ((w//3)+(w//9), h-(h//3)), 3)
        pygame.draw.line(surf, self.color, (w-(w//3)-(w//9), h-(h//3)-(h//9)), 
                         (w-(w//9)-(w//9), h-(h//3)), 3)
        return surf
    
    def _draw_tcinc(self, surf, w, h):
        pygame.draw.line(surf, self.color, ((w//9)+(w//9), (h//9)+(h//9)), 
                         (w//2, h),3)
        pygame.draw.line(surf, self.color, (w-(w//9)-(w//9), (h//9)+(h//9)), 
                         (w//2, h),3)
        pygame.draw.line(surf, self.color, ((w//18), (h//9)+(h//9)), 
                         ((w//3)+(w//18), (h//9)+(h//9)), 3)
        pygame.draw.line(surf, self.color, (w-(w//3)-(w//18), (h//9)+(h//9)), 
                         (w-(w//18), (h//9)+(h//9)), 3)
        pygame.draw.line(surf, self.color, ((w//9)+(w//9), h-(h//3)-(h//9)), 
                         ((w//3)+(w//9), h-(h//3)), 3)
        pygame.draw.line(surf, self.color, (w-(w//3)-(w//9), h-(h//3)-(h//9)), 
                         (w-(w//9)-(w//9), h-(h//3)), 3)
        pygame.draw.line(surf, self.color, ((w//9)+(w//9), (h//3)+(h//9)), 
                         ((w//3)+(w//9), h-(h//3)-(h//9)), 3)
        pygame.draw.line(surf, self.color, (w-(w//3)-(w//9), (h//3)+(h//9)), 
                         (w-(w//9)-(w//9), h-(h//3)-(h//9)), 3)
        return surf
    
    def _draw_scdec(self, surf, w, h):
        pygame.draw.line(surf, self.color, (w//2, h-(h//3)), (w//3, h), 3)
        pygame.draw.line(surf, self.color, (w//2, h-(h//3)), (w-(w//3), h), 3)
        return surf
    
    def _draw_hdcdec(self, surf, w, h):
        pygame.draw.line(surf, self.color, (w//2, h//3), ((w//9)+(w//9), h), 3)
        pygame.draw.line(surf, self.color, (w//2, h//3), 
                         (w-(w//9)-(w//9), h), 3)
        pygame.draw.line(surf, self.color, (w//3, h//3), (w-(w//3), h//3), 3)
        return surf
    
    def _draw_dcdec(self, surf, w, h):
        pygame.draw.line(surf, self.color, (w//2, h//3), ((w//9)+(w//9), h), 3)
        pygame.draw.line(surf, self.color, (w//2, h//3), 
                         (w-(w//9)-(w//9), h), 3)
        pygame.draw.line(surf, self.color, (w//3, h//3), (w-(w//3), h//3), 3)
        pygame.draw.line(surf, self.color, ((w//9)+(w//9)+(w//18), 
                                            h-(h//3)-(h//9)), 
                                            ((w//3)+(w//9)+(w//18), 
                                             h-(h//3)), 3)
        pygame.draw.line(surf, self.color, ((w//3)+(w//9)+(w//18), 
                                            h-(h//3)-(h//9)), 
                                            (w-(w//9)-(w//9)-(w//18), 
                                             h-(h//3)), 3)
        return surf
    
    def _draw_tcdec(self, surf, w, h):
        pygame.draw.line(surf, self.color, (w//2, (h//9)+(h//9)), 
                         ((w//9)+(w//9), h), 3)
        pygame.draw.line(surf, self.color, (w//2, (h//9)+(h//9)), 
                         (w-(w//9)-(w//9), h), 3)
        pygame.draw.line(surf, self.color, (w//3, (h//9)+(h//9)), 
                         (w-(w//3), (h//9)+(h//9)), 3)
        pygame.draw.line(surf, self.color, ((w//3)-(w//18), h-(h//3)-(h//9)), 
                         (w//2, h-(h//3)), 3)
        pygame.draw.line(surf, self.color, ((w//3)-(w//18), (h//3)+(h//9)), 
                         (w-(w//3)+(w//18), h-(h//3)), 3)
        pygame.draw.line(surf, self.color, (w//2, (h//3)+(h//9)), 
                         (w-(w//3)+(w//18), h-(h//3)-(h//9)), 3)
        return surf

    def _draw_slst(self, surf, w, h):
        pygame.draw.circle(surf, self.color, (w//2, h-(h//12)), 5)
        return surf

    def _rotate_symbol(self, surf, direction, center):
        self.decide_angle(direction)
        new_surf = pygame.Surface((self.size, self.size))
        fill_color = pygame.Color(0, 0, 255)
        new_surf.fill(fill_color)
        rotated_symbol = pygame.transform.rotate(surf, self.angle)
        rotation_pos = rotated_symbol.get_rect(
            center = surf.get_rect(center = center).center)
        new_surf.blit(rotated_symbol, rotation_pos)
        new_surf.set_colorkey(fill_color)
        self.surface = new_surf

    def decide_angle(self, direction):
        angle = self.angle
        if direction == "clockwise":
            angle -= 22.5            
        elif direction == "counter clockwise":
            angle += 22.5
        self.angle = angle
    
    def draw(self, surface):
        if self.death == True:
            return
        else:
            surface.blit(self.surface, self.pos)


class Symbols():

    def __init__(self, page_res):
        self.page_res = page_res
        self.size = 60
        self.pos = ((40, 80))
        self.symbols = []
        self.selected_symbols = []

    def birth_new_symbol(self, stitch):
        symbol = Symbol(self.pos, stitch)
        self.symbols.insert(0, symbol)
        self._update_next_symbol_pos()

    def _update_next_symbol_pos(self):
        if (self._symbol_will_go_offpage_x() == True) and (
            self._symbol_will_go_offpage_y() == True):
            x = 40
            y = 80
            self.pos = ((x, y))
        elif self._symbol_will_go_offpage_x() == True:
            x = 40
            y = self.pos[1] + self.size
            self.pos = ((x, y))
        else:
            x = self.pos[0] + self.size
            y = self.pos[1]
            self.pos = ((x, y))

    def _symbol_will_go_offpage_y(self):
        if self.pos[1] + self.size > self.page_res[1]:
            return True
        else:
            return False

    def _symbol_will_go_offpage_x(self):
        if self.pos[0] + self.size + self.size > self.page_res[0]:
            return True
        else:
            return False

    def move_symbol(self, symbol, direction):
        x = symbol.pos[0]
        y = symbol.pos[1]
        if direction == "up":
            y -= 5
        elif direction == "down":
            y += 5
        elif direction == "right":
            x += 5
        elif direction == "left":
            x -= 5
        symbol.pos = (x, y)

    def rotate_symbol(self, symbol, direction):
        stitch = symbol.stitch
        Symbol.update_surface(symbol, stitch, direction)

    def draw(self, surface):
        for symbol in self.symbols:
            symbol.draw(surface)


class SymbolHighlight():

    def __init__(self, selected_symbols):
        self.selected_symbols = selected_symbols
        self.least_x = 0
        self.least_y = 0
        self.greatest_x = 0
        self.greatest_y = 0
        self.pos = (0, 0)
        self.width = 0
        self.height = 0
        self.color = pygame.Color(72, 168, 96)
        self.transparent_color = pygame.Color(0, 0, 0)
        self.surface = pygame.Surface((self.width, self.height))

    def update_least_greatest(self):
        x_values = []
        y_values = []
        for symbol in self.selected_symbols:
            x_values.append(symbol.pos[0])
            y_values.append(symbol.pos[1])
        x_values.sort()
        y_values.sort()
        if len(self.selected_symbols) > 0:
            self.least_x = x_values[0]
            self.greatest_x = x_values[-1]
            self.least_y = y_values[0]
            self.greatest_y = y_values[-1]
        else:
            self.least_x = 0
            self.greatest_x = 0
            self.least_y = 0
            self.greatest_y = 0
        self.update_pos()
        self.update_width()
        self.update_height()
        self.update_surface()

    def update_pos(self):
        x = self.least_x - 5
        y = self.least_y - 5
        pos = (x, y)
        self.pos = pos

    def update_width(self):
        width = ((self.greatest_x + 60) - self.least_x) + 10
        self.width = width
    
    def update_height(self):
        height = ((self.greatest_y + 60) - self.least_y) + 10
        self.height = height

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.transparent_color)
        pygame.draw.rect(surf, self.color, (0, 0, self.width, self.height), 3)
        surf.set_colorkey(self.transparent_color)
        self.surface = surf

    def draw(self, surface):
        if len(self.selected_symbols) > 0:
            surface.blit(self.surface, self.pos)
        else:
            pass


class EditInstructions():

    def __init__(self, selected_symbols):
        self.selected_symbols = selected_symbols
        self.pos = (20, 750)
        self.width = 1240
        self.height = 30
        self.fill_color = pygame.Color(172, 225, 175)
        self.color = pygame.Color(0, 0, 0)
        self.font = pygame.font.SysFont("Georgia", 15)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.fill_color)
        pygame.draw.rect(surf, self.color, (0, 0, self.width, self.height), 2)
        move = self.font.render(
            "- use arrow keys on keyboard to move symbol(s)", True, self.color)
        move_w, move_h = self.font.size(
            "- use arrow keys on keyboard to move symbol(s)")
        surf.blit(move, (20, (self.height-move_h)//2))
        rotate_clockwise = self.font.render(
            "- use period/greater than key to rotate symbol clockwise",
            True, self.color)
        rotate_clockwise_w, rotate_clockwise_h = self.font.size(
            " - use period/greater than key to rotate symbol clockwise")
        surf.blit(rotate_clockwise, (386, (self.height-rotate_clockwise_h)//2))
        rotate_counterclockwise = self.font.render(
            "- use comma/less than key to rotate symbol counter clockwise",
            True, self.color)
        rotate_counterclockwise_w, rotate_counterclockwise_h = self.font.size( 
            " - use comma/less than key to rotate symbol counter clockwise")
        surf.blit(rotate_counterclockwise,
                  (809, (self.height-rotate_counterclockwise_h)//2))
        return surf

    def draw(self, surface):
        if len(self.selected_symbols) == 0:
            pass
        elif len(self.selected_symbols) > 0:
            surface.blit(self.surface, self.pos)
        

class ErrorMessage():

    def __init__(self, is_active, error):
        self.active = is_active
        self.error = error
        self.clock = 0
        self.width = 360
        self.height = 130
        self.pos = ((460, 360))
        self.color = pygame.Color(0, 0, 0)
        self.fill_grey = pygame.Color((200, 200, 200))
        self.fill_green = pygame.Color(172, 255, 175)
        self.transparent_color = pygame.Color(255, 0, 0)
        self.confirm_font = pygame.font.SysFont("Georgia", 20)
        self.button_font = pygame.font.SysFont("Georgia", 20)
        self.surface = self.update()

    def update(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.transparent_color)
        confirm_surf = self.draw_error_text()
        surf.blit(confirm_surf, (0, 0))
        okay_surf = self.draw_okay_box()
        surf.blit(okay_surf, (145, 70))
        surf.set_colorkey(self.transparent_color)
        return surf

    def draw_error_text(self):
        confirm_surf = pygame.Surface((360, 50))
        pygame.draw.rect(confirm_surf, self.fill_grey, (0, 0, 360, 50))
        pygame.draw.rect(confirm_surf, self.color, (0, 0, 360, 50), 3)
        confirmation_text = self.confirm_font.render(
            self.error, True, self.color)
        text_w, text_h = self.confirm_font.size(
            self.error)
        confirm_surf.blit(confirmation_text, (((360-text_w)//2), 
                                              (50-text_h)//2))
        return confirm_surf

    def draw_okay_box(self):
        continue_surf = pygame.Surface((self.width, self.height))
        continue_surf.fill(self.transparent_color)
        pygame.draw.rect(continue_surf, self.fill_green, (0, 0, 70, 50), 0, 15)
        pygame.draw.rect(continue_surf, self.color, (0, 0, 70, 50), 3, 15)
        continue_text = self.button_font.render("Okay", True, self.color)
        text_w, text_h = self.button_font.size("Okay")
        continue_surf.blit(continue_text, (((70-text_w)//2), (50-text_h)//2))
        continue_surf.set_colorkey(self.transparent_color)
        return continue_surf

    def draw(self, surface):
        if self.active == True:
            surface.blit(self.surface, self.pos)
        else:
            pass


class ExportConfirmation():

    def __init__(self, is_active, filename):
        self.active = is_active
        self.clock = 0
        self.width = 430
        self.height = 180
        self.pos = ((425, 330))
        self.color = pygame.Color(0, 0, 0)
        self.fill_grey = pygame.Color((200, 200, 200))
        self.fill_green = pygame.Color(172, 255, 175)
        self.fill_red = pygame.Color(240, 128, 128)
        self.transparent_color = pygame.Color(255, 0, 0)
        self.confirm_font = pygame.font.SysFont("Georgia", 30)
        self.button_font = pygame.font.SysFont("Georgia", 40)
        self.filename = filename
        self.surface = self.update()

    def update(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.transparent_color)
        confirm_surf = self.draw_confirmation_text()
        surf.blit(confirm_surf, (0, 0))
        continue_surf = self.draw_continue_box()
        surf.blit(continue_surf, (6.5, 120))
        shutdown_surf = self.draw_shutdown_box()
        surf.blit(shutdown_surf, (216.5, 120))
        surf.set_colorkey(self.transparent_color)
        return surf

    def draw_confirmation_text(self):
        confirm_surf = pygame.Surface((430, 100))
        pygame.draw.rect(confirm_surf, self.fill_grey, (0, 0, 430, 100))
        pygame.draw.rect(confirm_surf, self.color, (0, 0, 430, 100), 4)
        confirmation_text = self.confirm_font.render(
            f"{self.filename} Exported", True, self.color)
        text_w, text_h = self.confirm_font.size(f"{self.filename} Exported")
        confirm_surf.blit(confirmation_text, (((430-text_w)//2), 
                                              (100-text_h)//2))
        return confirm_surf

    def draw_continue_box(self):
        continue_surf = pygame.Surface((self.width, self.height))
        continue_surf.fill(self.transparent_color)
        pygame.draw.rect(continue_surf, self.fill_green, 
                         (0, 0, 190, 60), 0, 15)
        pygame.draw.rect(continue_surf, self.color, (0, 0, 190, 60), 4, 15)
        continue_text = self.button_font.render("Continue", True, self.color)
        text_w, text_h = self.button_font.size("Continue")
        continue_surf.blit(continue_text, (((190-text_w)//2), (60-text_h)//2))
        continue_surf.set_colorkey(self.transparent_color)
        return continue_surf

    def draw_shutdown_box(self):
        shutdown_surf = pygame.Surface((self.width, self.height))
        shutdown_surf.fill(self.transparent_color)
        pygame.draw.rect(shutdown_surf, self.fill_red, (0, 0, 207, 60), 0, 15)
        pygame.draw.rect(shutdown_surf, self.color, (0, 0, 207, 60), 4, 15)
        shutdown_text = self.button_font.render("Shutdown", True, self.color)
        text_w, text_h = self.button_font.size("Shutdown")
        shutdown_surf.blit(shutdown_text, (((207-text_w)//2), (60-text_h)//2))
        shutdown_surf.set_colorkey(self.transparent_color)
        return shutdown_surf

    def draw(self, surface):
        if self.active == True:
            surface.blit(self.surface, self.pos)
        else:
            pass


if __name__ == "__main__":
    main()