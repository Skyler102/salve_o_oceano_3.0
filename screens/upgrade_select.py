import pygame

class UpgradeSelectScreen:
    """Tela para selecionar upgrades (estilo roguelike)"""
    def __init__(self, screen, assets, fonts):
        self.screen = screen
        self.assets = assets
        self.fonts = fonts
        self.upgrades = []

    def set_upgrades(self, upgrades):
        """Define os upgrades disponíveis para esta seleção"""
        self.upgrades = upgrades

    def handle_event(self, event):
        """Retorna o upgrade selecionado ou None"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1 and len(self.upgrades) > 0:
                return self.upgrades[0]
            elif event.key == pygame.K_2 and len(self.upgrades) > 1:
                return self.upgrades[1]
            elif event.key == pygame.K_3 and len(self.upgrades) > 2:
                return self.upgrades[2]
        
        # Lógica de clique do mouse (opcional, mas bom ter)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            w, h = self.screen.get_size()
            num_upgrades = len(self.upgrades)
            card_w = int(w * 0.25)
            card_h = int(h * 0.4)
            total_width = num_upgrades * card_w + (num_upgrades - 1) * 20
            start_x = (w - total_width) // 2
            y = (h - card_h) // 2

            for i, upgrade in enumerate(self.upgrades):
                card_x = start_x + i * (card_w + 20)
                rect = pygame.Rect(card_x, y, card_w, card_h)
                if rect.collidepoint(event.pos):
                    return self.upgrades[i]
        return None

    def draw(self):
        """Desenha a tela de seleção"""
        try:
            self.screen.blit(self.assets['PG'], (0, 0))
        except Exception:
            self.screen.fill((20, 100, 180))
        
        w, h = self.screen.get_size()
        
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (0, 0))
        
        title = self.fonts['xl'].render('ESCOLHA UM UPGRADE', True, (150, 255, 150))
        title_x = w // 2 - title.get_width() // 2
        self.screen.blit(title, (title_x, int(h * 0.1)))
        
        num_upgrades = len(self.upgrades)
        if num_upgrades == 0:
            return

        card_w = int(w * 0.25)
        card_h = int(h * 0.4)
        total_width = num_upgrades * card_w + (num_upgrades - 1) * 20
        start_x = (w - total_width) // 2
        y = (h - card_h) // 2

        for i, upgrade in enumerate(self.upgrades):
            card_x = start_x + i * (card_w + 20)
            rect = pygame.Rect(card_x, y, card_w, card_h)
            
            pygame.draw.rect(self.screen, (40, 80, 120), rect, border_radius=15)
            pygame.draw.rect(self.screen, (100, 180, 255), rect, 3, border_radius=15)
            
            # Número da seleção
            num_txt = self.fonts['l'].render(str(i + 1), True, (255, 255, 100))
            self.screen.blit(num_txt, (rect.centerx - num_txt.get_width() // 2, rect.y + 20))

            # Nome do upgrade
            name_txt = self.fonts['m'].render(upgrade.name, True, (255, 255, 255))
            name_x = rect.x + (rect.w - name_txt.get_width()) // 2
            self.screen.blit(name_txt, (name_x, rect.y + 80))
            
            # Descrição
            desc_txt = self.fonts['s'].render(upgrade.description, True, (200, 220, 255))
            desc_x = rect.x + (rect.w - desc_txt.get_width()) // 2
            self.screen.blit(desc_txt, (desc_x, rect.y + 130))

            # Nível atual (se houver)
            if upgrade.level > 0:
                level_txt = self.fonts['s'].render(f"Nível: {upgrade.level}", True, (100, 255, 100))
                level_x = rect.x + (rect.w - level_txt.get_width()) // 2
                self.screen.blit(level_txt, (level_x, rect.y + 180))

        instr = self.fonts['m'].render('Pressione 1, 2 ou 3 para selecionar', True, (255, 255, 255))
        instr_x = w // 2 - instr.get_width() // 2
        self.screen.blit(instr, (instr_x, int(h * 0.85)))
