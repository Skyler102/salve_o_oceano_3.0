import pygame

class CreditsScreen:
    def __init__(self, screen, assets, fonts):
        self.screen = screen
        self.assets = assets
        self.fonts = fonts
        self.scroll_offset = 0
        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                return 'back'
        return None
    
    def draw(self):
        # Background do oceano
        try:
            self.screen.blit(self.assets['PG'], (0, 0))
        except Exception:
            self.screen.fill((20, 100, 180))
        
        w, h = self.screen.get_size()
        
        # Criar uma superfície para o conteúdo de créditos com scroll
        content_height = int(h * 1.5)
        content_surf = pygame.Surface((w, content_height), pygame.SRCALPHA)
        content_surf.fill((0, 0, 0, 0))
        
        # Desenhar na superfície de conteúdo
        y_offset = 100 - self.scroll_offset
        
        # Título
        title_font = self.fonts['xl']
        title = title_font.render('CRÉDITOS', True, (255, 255, 255))
        title_x = w // 2 - title.get_width() // 2
        content_surf.blit(title, (title_x, y_offset))
        y_offset += 100
        
        # Logo/Empresa
        company_font = self.fonts['l']
        company = company_font.render('VeredaTech', True, (100, 220, 255))
        company_x = w // 2 - company.get_width() // 2
        content_surf.blit(company, (company_x, y_offset))
        y_offset += 80
        
        # Desenvolvimento
        dev_title = self.fonts['m'].render('DESENVOLVIMENTO', True, (200, 255, 200))
        dev_title_x = w // 2 - dev_title.get_width() // 2
        content_surf.blit(dev_title, (dev_title_x, y_offset))
        y_offset += 60
        
        # Desenvolvedores
        developers = [
            'Allefh Osório Carvalho',
            'Ana Clara Pereira Lima',
            'Gabriel Ribeiro Pereira',
            'Guilherme Pereira Lima'
        ]
        
        dev_font = self.fonts['m']
        for dev in developers:
            dev_text = dev_font.render(dev, True, (255, 255, 255))
            dev_x = w // 2 - dev_text.get_width() // 2
            content_surf.blit(dev_text, (dev_x, y_offset))
            y_offset += 50
        
        y_offset += 40
        
        # Orientador
        orientador_title = self.fonts['m'].render('ORIENTADOR', True, (200, 255, 200))
        orientador_title_x = w // 2 - orientador_title.get_width() // 2
        content_surf.blit(orientador_title, (orientador_title_x, y_offset))
        y_offset += 60
        
        orientador = self.fonts['m'].render('Professor Rangel', True, (255, 255, 255))
        orientador_x = w // 2 - orientador.get_width() // 2
        content_surf.blit(orientador, (orientador_x, y_offset))
        y_offset += 80
        
        # Mensagem especial
        msg_font = self.fonts['s']
        msg = msg_font.render('✨ Que nos amamos muito ✨', True, (255, 200, 100))
        msg_x = w // 2 - msg.get_width() // 2
        content_surf.blit(msg, (msg_x, y_offset))
        y_offset += 80
        
        # Tecnologias
        tech_title = self.fonts['m'].render('TECNOLOGIAS', True, (200, 255, 200))
        tech_title_x = w // 2 - tech_title.get_width() // 2
        content_surf.blit(tech_title, (tech_title_x, y_offset))
        y_offset += 60
        
        techs = ['Pygame', 'Python 3']
        for tech in techs:
            tech_text = self.fonts['s'].render(tech, True, (255, 255, 255))
            tech_x = w // 2 - tech_text.get_width() // 2
            content_surf.blit(tech_text, (tech_x, y_offset))
            y_offset += 40
        
        # Blit da superfície de conteúdo na tela
        self.screen.blit(content_surf, (0, 0))
        
        # Instruções
        instr = self.fonts['s'].render('Pressione ENTER ou ESC para voltar', True, (255, 255, 255))
        instr_x = w // 2 - instr.get_width() // 2
        self.screen.blit(instr, (instr_x, h - 50))
        
        # Auto-scroll (scroll lentamente)
        self.scroll_offset = (self.scroll_offset + 0.3) % content_height
