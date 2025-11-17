import pygame
from engine.ui import Button

class PauseScreen:
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts
        self._update_buttons()
    
    def _update_buttons(self):
        w, h = self.screen.get_size()
        btn_w = int(w * 0.18)
        btn_h = int(h * 0.070)
        btn_spacing = int(w * 0.05)
        total_width = (btn_w * 2) + btn_spacing
        start_x = w // 2 - total_width // 2
        
        self.resume_btn = Button((start_x, int(h * 0.55), btn_w, btn_h), 'CONTINUAR', self.fonts['s'])
        self.quit_btn = Button((start_x + btn_w + btn_spacing, int(h * 0.55), btn_w, btn_h), 'SAIR', self.fonts['s'])

    def draw(self):
        # Atualizar botões se o tamanho da tela mudou
        self._update_buttons()
        
        w, h = self.screen.get_size()
        
        overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        # Título
        txt = self.fonts['xl'].render('PAUSADO', True, (255, 200, 100))
        txt_x = w // 2 - txt.get_width() // 2
        txt_y = int(h * 0.25)
        
        # Background do título
        title_bg_rect = pygame.Rect(txt_x - 30, txt_y - 20, txt.get_width() + 60, txt.get_height() + 40)
        pygame.draw.rect(self.screen, (60, 40, 20), title_bg_rect, border_radius=15)
        pygame.draw.rect(self.screen, (255, 200, 100), title_bg_rect, 4, border_radius=15)
        
        self.screen.blit(txt, (txt_x, txt_y))
        
        # Botões
        self.resume_btn.draw(self.screen)
        self.quit_btn.draw(self.screen)
        
        # Instruções com background
        info = self.fonts['s'].render('Pressione C para continuar ou Q para sair', True, (255, 255, 255))
        info_x = w // 2 - info.get_width() // 2
        info_y = int(h * 0.75)
        
        info_bg = pygame.Rect(info_x - 15, info_y - 10, info.get_width() + 30, info.get_height() + 20)
        pygame.draw.rect(self.screen, (30, 30, 60), info_bg, border_radius=10)
        pygame.draw.rect(self.screen, (100, 200, 255), info_bg, 2, border_radius=10)
        self.screen.blit(info, (info_x, info_y))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos
            if self.resume_btn.is_hover(pos):
                return 'resume'
            if self.quit_btn.is_hover(pos):
                return 'quit'
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                return 'resume'
            if event.key == pygame.K_q:
                return 'quit'
        return None
