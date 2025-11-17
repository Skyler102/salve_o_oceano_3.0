# Arquivo: engine/background.py

import pygame

class Background:
    def __init__(self, image_surface):
        # armazena a surface original
        self.original = image_surface.convert()
        self.resized = self.original
        # Cor de preenchimento para as bordas não cobertas
        self.fill_color = (20, 100, 180) 

    def resize(self, w, h, cover=True):
        """Redimensiona a imagem mantendo proporção e cobrindo toda a tela."""
        ow, oh = self.original.get_size()
        orig_ratio = ow / oh
        target_ratio = w / h

        # Sempre cobrir a tela inteira (sem bordas vazias)
        if target_ratio > orig_ratio:
            # Tela mais larga que a imagem
            new_w = w
            new_h = int(w / orig_ratio)
        else:
            # Tela mais alta que a imagem
            new_h = h
            new_w = int(h * orig_ratio)

        # Usar smoothscale para melhor qualidade
        self.resized = pygame.transform.smoothscale(self.original, (new_w, new_h))

    def draw(self, screen):
        # Preenche a tela inteira com a cor sólida primeiro
        screen.fill(self.fill_color) 

        # Desenha a imagem redimensionada e centralizada
        sw, sh = screen.get_size()
        rw, rh = self.resized.get_size()
        
        # centraliza a imagem
        x = (sw - rw) // 2
        y = (sh - rh) // 2
        screen.blit(self.resized, (x, y))