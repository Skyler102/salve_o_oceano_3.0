import pygame
from db.ranking_db import obter_ranking

class RankingScreen:
    def __init__(self, screen, assets, fonts):
        self.screen = screen
        self.assets = assets
        self.fonts = fonts

    def draw(self):
        # Background do oceano
        try:
            self.screen.blit(self.assets['PG'], (0, 0))
        except Exception:
            self.screen.fill((20, 100, 180))
        
        w, h = self.screen.get_size()
        
        # Sobreposição escura para melhor legibilidade
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 70))
        self.screen.blit(overlay, (0, 0))
        
        # Título
        titulo = self.fonts['xl'].render('RANKING', True, (255, 215, 0))
        titulo_x = w // 2 - titulo.get_width() // 2
        
        # Background do título
        title_bg_rect = pygame.Rect(titulo_x - 30, 30 - 20, titulo.get_width() + 60, titulo.get_height() + 40)
        pygame.draw.rect(self.screen, (30, 30, 60), title_bg_rect, border_radius=15)
        pygame.draw.rect(self.screen, (255, 215, 0), title_bg_rect, 4, border_radius=15)
        
        self.screen.blit(titulo, (titulo_x, 30))
        
        # Obter ranking
        rows = obter_ranking(10)
        
        # Desenhar ranking
        y = int(h * 0.18)
        available_height = h - int(h * 0.30)
        item_height = int(available_height / max(10, len(rows)))
        
        for i, (nome, pts) in enumerate(rows, start=1):
            # Cor baseada na posição
            if i == 1:
                color = (255, 215, 0)  # Ouro
                bg_color = (60, 50, 20)
                medal = '1o'
            elif i == 2:
                color = (192, 192, 192)  # Prata
                bg_color = (50, 50, 60)
                medal = '2o'
            elif i == 3:
                color = (205, 127, 50)  # Bronze
                bg_color = (60, 40, 20)
                medal = '3o'
            else:
                color = (100, 200, 255)
                bg_color = (30, 50, 80)
                medal = f'#{i}'
            
            # Background da linha
            padding = int(w * 0.05)
            item_rect = pygame.Rect(padding, y, w - (padding * 2), item_height - 5)
            pygame.draw.rect(self.screen, bg_color, item_rect, border_radius=8)
            pygame.draw.rect(self.screen, color, item_rect, 3, border_radius=8)
            
            # Texto da linha
            text = self.fonts['m'].render(f'{medal}. {nome} - {pts} pts', True, color)
            self.screen.blit(text, (padding + 20, y + int(item_height * 0.2)))
            y += item_height
        
        # Instruções com background
        instr = self.fonts['s'].render('Pressione ENTER ou ESC para voltar', True, (255, 255, 255))
        instr_x = w // 2 - instr.get_width() // 2
        instr_y = h - 50
        
        instr_bg = pygame.Rect(instr_x - 15, instr_y - 10, instr.get_width() + 30, instr.get_height() + 20)
        pygame.draw.rect(self.screen, (30, 30, 60), instr_bg, border_radius=10)
        pygame.draw.rect(self.screen, (100, 200, 255), instr_bg, 2, border_radius=10)
        self.screen.blit(instr, (instr_x, instr_y))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
            return 'back'
        return None
