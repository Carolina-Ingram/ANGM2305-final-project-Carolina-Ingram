import os
import pygame


class ButtonBar():

    def __init__(self):
        self.pos = (10, 10)
        self.width = 1260
        self.height = 40
        self.color = pygame.Color(255, 255, 255)
        self.transparent_color = pygame.Color(255, 0, 0)
        self.font = pygame.font.SysFont("Georgia", 20)
        self.font_color = pygame.Color(0, 0, 0)
        self.surface = self.update_surface()

    def update_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.transparent_color)
        self._draw_ch_button(surf)
        self._draw_sc_button(surf)
        self._draw_scinc_button(surf)
        self._draw_scdec_button(surf)
        self._draw_hdc_button(surf)
        self._draw_hdcinc_button(surf)
        self._draw_hdcdec_button(surf)
        self._draw_dc_button(surf)
        self._draw_dcinc_button(surf)
        self._draw_dcdec_button(surf)
        self._draw_tc_button(surf)
        self._draw_tcinc_button(surf)
        self._draw_tcdec_button(surf)
        self._draw_export_button(surf)
        surf.set_colorkey(self.transparent_color)
        return surf

    def _draw_ch_button(self, surf):
        ch_button = pygame.Surface((50, 40))
        ch_button.fill(self.color)
        pygame.draw.rect(ch_button, self.font_color, (0, 0, 50, 40), 2)
        button_text = self.font.render("Ch", True, self.font_color)
        text_w, text_h = self.font.size("Ch")
        ch_button.blit(button_text, (((50-text_w)//2), (40-text_h)//2))
        surf.blit(ch_button, ((0, 0)))

    def _draw_sc_button(self, surf):
        sc_button = pygame.Surface((50, 40))
        sc_button.fill(self.color)
        pygame.draw.rect(sc_button, self.font_color, (0, 0, 50, 40), 2)
        button_text = self.font.render("Sc", True, self.font_color)
        text_w, text_h = self.font.size("Sc")
        sc_button.blit(button_text, (((50-text_w)//2), (40-text_h)//2))
        surf.blit(sc_button, ((60, 0)))

    def _draw_scinc_button(self, surf):
        scinc_button = pygame.Surface((80, 40))
        scinc_button.fill(self.color)
        pygame.draw.rect(scinc_button, self.font_color, (0, 0, 80, 40), 2)
        button_text = self.font.render("Sc Inc", True, self.font_color)
        text_w, text_h = self.font.size("Sc Inc")
        scinc_button.blit(button_text, (((80-text_w)//2), (40-text_h)//2))
        surf.blit(scinc_button, ((120, 0)))

    def _draw_scdec_button(self, surf):
        scdec_button = pygame.Surface((80, 40))
        scdec_button.fill(self.color)
        pygame.draw.rect(scdec_button, self.font_color, (0, 0, 80, 40), 2)
        button_text = self.font.render("Sc Dec", True, self.font_color)
        text_w, text_h = self.font.size("Sc Dec")
        scdec_button.blit(button_text, (((80-text_w)//2), (40-text_h)//2))
        surf.blit(scdec_button, ((210, 0)))

    def _draw_hdc_button(self, surf):
        hdc_button = pygame.Surface((60, 40))
        hdc_button.fill(self.color)
        pygame.draw.rect(hdc_button, self.font_color, (0, 0, 60, 40), 2)
        button_text = self.font.render("Hdc", True, self.font_color)
        text_w, text_h = self.font.size("Hdc")
        hdc_button.blit(button_text, (((60-text_w)//2), (40-text_h)//2))
        surf.blit(hdc_button, ((300, 0)))

    def _draw_hdcinc_button(self, surf):
        hdcinc_button = pygame.Surface((90, 40))
        hdcinc_button.fill(self.color)
        pygame.draw.rect(hdcinc_button, self.font_color, (0, 0, 90, 40), 2)
        button_text = self.font.render("Hdc Inc", True, self.font_color)
        text_w, text_h = self.font.size("Hdc Inc")
        hdcinc_button.blit(button_text, (((90-text_w)//2), (40-text_h)//2))
        surf.blit(hdcinc_button, ((370, 0)))

    def _draw_hdcdec_button(self, surf):
        hdcdec_button = pygame.Surface((90, 40))
        hdcdec_button.fill(self.color)
        pygame.draw.rect(hdcdec_button, self.font_color, (0, 0, 90, 40), 2)
        button_text = self.font.render("Hdc Dec", True, self.font_color)
        text_w, text_h = self.font.size("Hdc Dec")
        hdcdec_button.blit(button_text, (((90-text_w)//2), (40-text_h)//2))
        surf.blit(hdcdec_button, ((470, 0)))

    def _draw_dc_button(self, surf):
        dc_button = pygame.Surface((50, 40))
        dc_button.fill(self.color)
        pygame.draw.rect(dc_button, self.font_color, (0, 0, 50, 40), 2)
        button_text = self.font.render("Dc", True, self.font_color)
        text_w, text_h = self.font.size("Dc")
        dc_button.blit(button_text, (((50-text_w)//2), (40-text_h)//2))
        surf.blit(dc_button, ((570, 0)))

    def _draw_dcinc_button(self, surf):
        dcinc_button = pygame.Surface((80, 40))
        dcinc_button.fill(self.color)
        pygame.draw.rect(dcinc_button, self.font_color, (0, 0, 80, 40), 2)
        button_text = self.font.render("Dc Inc", True, self.font_color)
        text_w, text_h = self.font.size("Dc Inc")
        dcinc_button.blit(button_text, (((80-text_w)//2), (40-text_h)//2))
        surf.blit(dcinc_button, ((630, 0)))

    def _draw_dcdec_button(self, surf):
        dcdec_button = pygame.Surface((80, 40))
        dcdec_button.fill(self.color)
        pygame.draw.rect(dcdec_button, self.font_color, (0, 0, 80, 40), 2)
        button_text = self.font.render("Dc Dec", True, self.font_color)
        text_w, text_h = self.font.size("Dc dec")
        dcdec_button.blit(button_text, (((80-text_w)//2), (40-text_h)//2))
        surf.blit(dcdec_button, ((720, 0)))

    def _draw_tc_button(self, surf):
        tc_button = pygame.Surface((50, 40))
        tc_button.fill(self.color)
        pygame.draw.rect(tc_button, self.font_color, (0, 0, 50, 40), 2)
        button_text = self.font.render("Tc", True, self.font_color)
        text_w, text_h = self.font.size("Tc")
        tc_button.blit(button_text, (((50-text_w)//2), (40-text_h)//2))
        surf.blit(tc_button, ((810, 0)))

    def _draw_tcinc_button(self, surf):
        tcinc_button = pygame.Surface((80, 40))
        tcinc_button.fill(self.color)
        pygame.draw.rect(tcinc_button, self.font_color, (0, 0, 80, 40), 2)
        button_text = self.font.render("Tc Inc", True, self.font_color)
        text_w, text_h = self.font.size("Tc Inc")
        tcinc_button.blit(button_text, (((80-text_w)//2), (40-text_h)//2))
        surf.blit(tcinc_button, ((870, 0)))

    def _draw_tcdec_button(self, surf):
        tcdec_button = pygame.Surface((80, 40))
        tcdec_button.fill(self.color)
        pygame.draw.rect(tcdec_button, self.font_color, (0, 0, 80, 40), 2)
        button_text = self.font.render("Tc Dec", True, self.font_color)
        text_w, text_h = self.font.size("Tc Dec")
        tcdec_button.blit(button_text, (((80-text_w)//2), (40-text_h)//2))
        surf.blit(tcdec_button, ((960, 0)))

    def _draw_export_button(self, surf):
        export_button = pygame.Surface((210, 40))
        export_button.fill(self.color)
        pygame.draw.rect(export_button, self.font_color, (0, 0, 210, 40), 2)
        button_text = self.font.render("Export Pattern as Png", True, 
                                       self.font_color)
        text_w, text_h = self.font.size("Export Pattern as Png")
        export_button.blit(button_text, (((210-text_w)//2), (40-text_h)//2))
        surf.blit(export_button, ((1050, 0)))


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
        pygame.draw.rect(surf, self.outline_color, (0, 0, self.width, self.height), 2)
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.pos)


class ExportConfirmation():

    def __init__(self, is_active):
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
        self.confirm_font = pygame.font.SysFont("Georgia", 50)
        self.button_font = pygame.font.SysFont("Georgia", 40)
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
        confirmation_text = self.confirm_font.render("Pattern Exported", True, self.color)
        text_w, text_h = self.confirm_font.size("Pattern Exported")
        confirm_surf.blit(confirmation_text, (((430-text_w)//2), (100-text_h)//2))
        return confirm_surf

    def draw_continue_box(self):
        continue_surf = pygame.Surface((self.width, self.height))
        continue_surf.fill(self.transparent_color)
        pygame.draw.rect(continue_surf, self.fill_green, (0, 0, 190, 60), 0, 15)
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
        self.stored_surface = surf
        if direction != "none":
            self._rotate_symbol(self.stored_surface, direction, center)
        surf.set_colorkey((255, 255, 255), 0)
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

    def _rotate_symbol(self, surf, direction, center):
        self.decide_angle(direction)
        new_surf = pygame.Surface((self.size, self.size))
        fill_color = pygame.Color(0, 0, 255)
        new_surf.fill(fill_color)
        rotated_symbol = pygame.transform.rotate(surf, self.angle)
        rotation_pos = rotated_symbol.get_rect(center = surf.get_rect(center = center).center)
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
        self.pos = ((40, 90))
        self.symbols = []
        self.selected_symbols = []

    def birth_new_symbol(self, stitch):
        symbol = Symbol(self.pos, stitch)
        self.symbols.insert(0, symbol)
        self._update_next_symbol_pos()

    def _update_next_symbol_pos(self):
        if (self._symbol_will_go_offpage_x() == True) and (self._symbol_will_go_offpage_y() == True):
            x = 40
            y = 90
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
        self.color = pygame.Color(172, 255, 175)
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
        print(f"pos: {pos}")
        self.pos = pos

    def update_width(self):
        width = ((self.greatest_x + 60) - self.least_x) + 10
        print(f"width: {width}")
        self.width = width
    
    def update_height(self):
        height = ((self.greatest_y + 60) - self.least_y) + 10
        print(f"height: {height}")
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


def export_pattern(surface, resolution):
    order = 1
    filename = f"pattern.{order:03}.png"
    path = os.path.join("pattern_exports", filename)
    while os.path.exists(path) == True:
        order += 1
        filename = f"pattern.{order:03}.png"
        path = os.path.join("pattern_exports", filename)
    cropped_surf = pygame.Surface(resolution)
    cropped_surf.blit(surface, (0, 0), (23, 63, resolution[0]-3, resolution[1]-3))
    pygame.image.save(cropped_surf, path)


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
    export_confirmation = ExportConfirmation(False)
    
    running = True
    export_text = False
    cooldown = 250
    key_time = 0
    while running:
        for event in pygame.event.get():
            pygame.key.set_repeat(100)
            if event.type == pygame.QUIT:
                running = False
    
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                for symbol in symbols.selected_symbols:
                    if event.key == pygame.K_UP:
                        symbols.move_symbol(symbol, "up")
                        symbol_highlight.update_least_greatest()
                    elif event.key == pygame.K_DOWN:
                        symbols.move_symbol(symbol, "down")
                        symbol_highlight.update_least_greatest()
                    elif event.key == pygame.K_RIGHT:
                        symbols.move_symbol(symbol, "right")
                        symbol_highlight.update_least_greatest()
                    elif event.key == pygame.K_LEFT:
                        symbols.move_symbol(symbol, "left")
                        symbol_highlight.update_least_greatest()
                    elif event.key == pygame.K_COMMA:
                        time_now = pygame.time.get_ticks()
                        if (key_time + cooldown < time_now):
                            symbols.rotate_symbol(symbol, "counter clockwise")
                            key_time = time_now
                    elif event.key == pygame.K_PERIOD:
                        time_now = pygame.time.get_ticks()
                        if (key_time + cooldown < time_now):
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
                elif (x in range(1060, 1270)) and (y in range(10, 50)):
                    export_pattern(screen, page_size)
                    export_confirmation = ExportConfirmation(True)
                    export_text = True
                elif (export_text == True) and (x in range(432, 622)) and (y in range(450, 510)):
                    export_confirmation = ExportConfirmation(False)
                    export_text = False
                elif (export_text == True) and (x in range(641, 849)) and (y in range(450, 510)):
                    running = False
                for symbol in symbols.symbols:
                    if (x in range(symbol.pos[0], (symbol.pos[0])+60)
                        ) and (y in range(symbol.pos[1], (symbol.pos[1])+60)):
                        if symbol not in symbols.selected_symbols:
                            symbols.selected_symbols.append(symbol)
                            symbol_highlight.update_least_greatest()
                        else:
                            symbols.selected_symbols.remove(symbol)
                            symbol_highlight.update_least_greatest()
        bg_grey = pygame.Color((200, 200, 200))          
        screen.fill(bg_grey)
        buttons.draw(screen)
        page.draw(screen)
        symbols.draw(screen)
        symbol_highlight.draw(screen)
        export_confirmation.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()