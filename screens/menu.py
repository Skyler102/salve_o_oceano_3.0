import pygame
from engine.ui import Button

class MenuScreen:
    def __init__(self, screen, assets, fonts):
        self.screen = screen
        self.assets = assets
        self.fonts = fonts
        self._update_buttons()
    
    def _update_buttons(self):
        w, h = self.screen.get_size()
        btn_w = int(w * 0.22)
        btn_h = int(h * 0.075)
        cx = w // 2 - btn_w // 2
        # Começar mais abaixo para deixar espaço para o logo
        start_y = int(h * 0.40)
        spacing = int(h * 0.10)
        
        self.play_btn = Button((cx, start_y, btn_w, btn_h), 'Jogar', self.fonts['m'])
        self.ranking_btn = Button((cx, start_y + spacing, btn_w, btn_h), 'Ranking', self.fonts['m'])
        self.credits_btn = Button((cx, start_y + spacing * 2, btn_w, btn_h), 'Creditos', self.fonts['m'])
        self.quit_btn = Button((cx, start_y + spacing * 3, btn_w, btn_h), 'Sair', self.fonts['m'])

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos
            if self.play_btn.is_hover(pos):
                return 'play'
            if self.ranking_btn.is_hover(pos):
                return 'ranking'
            if self.credits_btn.is_hover(pos):
                return 'credits'
            if self.quit_btn.is_hover(pos):
                return 'quit'
        return None

    def draw(self):
        # Atualizar botões se o tamanho da tela mudou
        self._update_buttons()
        
        try:
            self.screen.blit(self.assets['IN'], (0, 0))
        except Exception:
            self.screen.fill((20, 100, 180))
        
        w, h = self.screen.get_size()
        
        # Sobreposição escura para melhor legibilidade
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 60))
        self.screen.blit(overlay, (0, 0))
        
        # Logo "SALVE O OCEANO" no topo
        logo = self.fonts['xl'].render('SALVE O OCEANO', True, (100, 255, 150))
        logo_x = w // 2 - logo.get_width() // 2
        logo_y = int(h * 0.10)
        
        # Background do logo
        logo_bg = pygame.Rect(logo_x - 25, logo_y - 15, logo.get_width() + 50, logo.get_height() + 30)
        pygame.draw.rect(self.screen, (20, 40, 60), logo_bg, border_radius=15)
        pygame.draw.rect(self.screen, (100, 255, 150), logo_bg, 4, border_radius=15)
        self.screen.blit(logo, (logo_x, logo_y))
        
        # Desenhar botões
        self.play_btn.draw(self.screen)
        self.ranking_btn.draw(self.screen)
        self.credits_btn.draw(self.screen)
        self.quit_btn.draw(self.screen)
