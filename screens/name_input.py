import pygame
from engine.ui import Button

class NameInputScreen:
    def __init__(self, screen, assets, fonts):
        self.screen = screen
        self.assets = assets
        self.fonts = fonts
        self.name = ''
        self.active = True
        self._update_button()
        
    def _update_button(self):
        w, h = self.screen.get_size()
        btn_w = int(w * 0.20)
        btn_h = int(h * 0.08)
        self.start_btn = Button((w // 2 - btn_w // 2, h - int(h * 0.15), btn_w, btn_h), 'COMEÇAR', self.fonts['m'])
        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and self.name.strip() != '':
                return 'play'
            elif event.key == pygame.K_BACKSPACE:
                self.name = self.name[:-1]
            else:
                if len(self.name) < 20 and event.unicode.isprintable():
                    self.name += event.unicode
        
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos
            if self.start_btn.is_hover(pos) and self.name.strip() != '':
                return 'play'
        
        return None
    
    def draw(self):
        # Atualizar botão se o tamanho da tela mudou
        self._update_button()
        
        # Background do oceano
        try:
            self.screen.blit(self.assets['PG'], (0, 0))
        except Exception:
            self.screen.fill((20, 100, 180))
        
        w, h = self.screen.get_size()
        
        # Título principal
        title_font = self.fonts['xl']
        title_txt = title_font.render('DIGITE SEU NOME', True, (255, 255, 255))
        title_x = w // 2 - title_txt.get_width() // 2
        title_y = int(h * 0.25)
        self.screen.blit(title_txt, (title_x, title_y))
        
        # Input box background
        input_box_w = int(w * 0.60)
        input_box_h = int(h * 0.12)
        input_box_x = w // 2 - input_box_w // 2
        input_box_y = int(h * 0.42)
        
        # Draw background box with rounded corners effect
        pygame.draw.rect(self.screen, (255, 255, 255), 
                        (input_box_x, input_box_y, input_box_w, input_box_h), 
                        border_radius=15)
        
        # Draw border (light blue)
        pygame.draw.rect(self.screen, (6, 180, 220), 
                        (input_box_x, input_box_y, input_box_w, input_box_h), 
                        5, border_radius=15)
        
        # Text input
        name_font = self.fonts['l']
        name_txt = name_font.render(self.name if self.name else '...', True, (6, 57, 112))
        name_x = input_box_x + (input_box_w - name_txt.get_width()) // 2
        name_y = input_box_y + (input_box_h - name_txt.get_height()) // 2
        self.screen.blit(name_txt, (name_x, name_y))
        
        # Instructions
        instr_font = self.fonts['s']
        instr_txt = instr_font.render('Pressione ENTER ou clique em COMEÇAR', True, (255, 255, 255))
        instr_x = w // 2 - instr_txt.get_width() // 2
        self.screen.blit(instr_txt, (instr_x, int(h * 0.60)))
        
        # Draw start button
        self.start_btn.draw(self.screen)
