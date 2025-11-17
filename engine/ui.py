import pygame

class Button:
    def __init__(self, rect, text, font, fg=(255,255,255), bg=(6,57,112)):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = font
        self.fg = fg
        self.bg = bg
        self.hover = False

    def draw(self, screen):
        # Efeito hover
        color = (20, 100, 180) if self.hover else self.bg
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        
        # Borda do botão
        pygame.draw.rect(screen, (100, 200, 255), self.rect, 2, border_radius=8)
        
        txt = self.font.render(self.text, True, self.fg)
        tx = txt.get_width()
        ty = txt.get_height()
        screen.blit(txt, (self.rect.x + (self.rect.w - tx)//2, self.rect.y + (self.rect.h - ty)//2))

    def is_hover(self, pos):
        result = self.rect.collidepoint(pos)
        self.hover = result
        return result
