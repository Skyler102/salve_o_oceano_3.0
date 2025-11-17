import pygame

class Player:
    def __init__(self, image_surface, screen):
        self.original = image_surface.convert_alpha()
        self.image = self.original
        self.screen = screen
        sw, sh = screen.get_size()
        self.w = int(sw * 0.20)
        self.h = int(self.w * (self.original.get_height() / self.original.get_width()))
        self.scale(self.w, self.h)
        self.x = sw // 2 - self.image.get_width() // 2
        self.y = sh - self.image.get_height() - 20
        self.base_speed = max(8, sw // 150)
        self.speed = self.base_speed
        
        # Atributos do Dash
        self.dash_speed_multiplier = 3.0
        self.dash_duration = 0.15 # segundos
        self.dash_cooldown = 1.0 # segundos
        self.is_dashing = False
        self.dash_timer = 0
        self.dash_cooldown_timer = 0
        
    def scale(self, w, h):
        self.image = pygame.transform.smoothscale(self.original, (w, h))

    def resize(self):
        sw, sh = self.screen.get_size()
        # O tamanho será atualizado via apply_upgrades, mas recalculamos a base aqui
        self.w = int(sw * 0.20)
        self.h = int(self.w * (self.original.get_height() / self.original.get_width()))
        self.y = sh - self.image.get_height() - 20

    def draw(self):
        self.screen.blit(self.image, (self.x, self.y))

    def move(self, dx, dt):
        if self.is_dashing:
            self.dash_timer -= dt
            if self.dash_timer <= 0:
                self.is_dashing = False
        if self.dash_cooldown_timer > 0:
            self.dash_cooldown_timer -= dt

        move_speed = self.speed
        if self.is_dashing:
            move_speed *= self.dash_speed_multiplier

        self.x += dx * move_speed
        sw, sh = self.screen.get_size()
        max_x = sw - self.image.get_width()
        if self.x < 0:
            self.x = 0
        if self.x > max_x:
            self.x = max_x

    def dash(self):
        if self.dash_cooldown_timer <= 0:
            self.is_dashing = True
            self.dash_timer = self.dash_duration
            self.dash_cooldown_timer = self.dash_cooldown

    def apply_upgrades(self, upgrade_manager):
        """Aplica bônus de velocidade e tamanho dos upgrades."""
        # Velocidade
        self.speed = self.base_speed * (1 + upgrade_manager.player_speed_bonus)

        # Tamanho
        size_bonus = upgrade_manager.player_size_bonus
        sw, sh = self.screen.get_size()
        base_w = int(sw * 0.15) # Reduzido um pouco para o tamanho inicial
        
        new_w = int(base_w * (1 + size_bonus))
        new_h = int(new_w * (self.original.get_height() / self.original.get_width()))
        
        center_x = self.x + self.image.get_width() / 2
        self.scale(new_w, new_h)
        self.x = center_x - new_w / 2
        self.y = sh - self.image.get_height() - 20

    def reset_speed(self):
        """Reseta a velocidade para o valor base"""
        self.speed = self.base_speed
