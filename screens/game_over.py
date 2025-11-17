import pygame

class GameOverScreen:
    def __init__(self, screen, assets, fonts):
        self.screen = screen
        self.assets = assets
        self.fonts = fonts
        self.score = 0

    def draw(self, win=False, score=0):
        self.score = score
        
        try:
            bg = self.assets['GM']
            bg_resized = pygame.transform.scale(bg, self.screen.get_size())
            self.screen.blit(bg_resized, (0, 0))
        except Exception:
            self.screen.fill((20, 40, 80))  # Fallback
        
        w, h = self.screen.get_size()
        
        # Sobreposição escura para legibilidade
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        # Função auxiliar para desenhar texto com background
        def draw_text_with_bg(text_surface, x, y, bg_color=(20, 30, 50), border_color=(100, 200, 255), padding=15):
            bg_rect = pygame.Rect(x - padding, y - padding, text_surface.get_width() + padding * 2, text_surface.get_height() + padding)
            pygame.draw.rect(self.screen, bg_color, bg_rect, border_radius=12)
            pygame.draw.rect(self.screen, border_color, bg_rect, 3, border_radius=12)
            self.screen.blit(text_surface, (x, y))
        
        # Pontuação
        score_text = self.fonts['xl'].render(f'Pontuacao: {self.score}', True, (255, 255, 100))
        score_x = w // 2 - score_text.get_width() // 2
        score_y = int(h * 0.28)
        draw_text_with_bg(score_text, score_x, score_y, (40, 40, 20), (255, 200, 100), 15)
        
        # Mensagem de vitória/derrota
        if win:
            msg = self.fonts['l'].render('Parabens! Voce salvou o oceano!', True, (100, 255, 150))
            msg_color = (20, 50, 30)
            border_col = (100, 255, 150)
        else:
            msg = self.fonts['l'].render('O oceano precisa de voce novamente!', True, (255, 200, 100))
            msg_color = (50, 40, 20)
            border_col = (255, 200, 100)
        msg_x = w // 2 - msg.get_width() // 2
        msg_y = int(h * 0.45)
        draw_text_with_bg(msg, msg_x, msg_y, msg_color, border_col, 12)
        
        # Instruções de controle - centralizadas
        y_offset = int(h * 0.62)
        spacing = int(h * 0.075)
        
        # Botão 1
        btn1_txt = self.fonts['m'].render('1 - Tentar Novamente', True, (100, 200, 255))
        btn1_x = w // 2 - btn1_txt.get_width() // 2
        draw_text_with_bg(btn1_txt, btn1_x, y_offset, (20, 40, 60), (100, 200, 255), 12)
        
        # Botão 2
        btn2_txt = self.fonts['m'].render('2 - Voltar ao Menu', True, (100, 200, 255))
        btn2_x = w // 2 - btn2_txt.get_width() // 2
        draw_text_with_bg(btn2_txt, btn2_x, y_offset + spacing, (20, 40, 60), (100, 200, 255), 12)
        
        # Botão 3
        btn3_txt = self.fonts['m'].render('3 - Sair do Jogo', True, (100, 200, 255))
        btn3_x = w // 2 - btn3_txt.get_width() // 2
        draw_text_with_bg(btn3_txt, btn3_x, y_offset + spacing * 2, (20, 40, 60), (100, 200, 255), 12)
        self.screen.blit(btn3_txt, (btn3_x, y_offset + spacing * 2))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                return 'retry'
            elif event.key == pygame.K_2:
                return 'menu'
            elif event.key == pygame.K_3:
                return 'quit'
        return None
