import random

class Upgrade:
    """Classe base para melhorias/upgrades"""
    def __init__(self, name, description, effect_type, max_level=3):
        self.name = name
        self.description = description
        self.effect_type = effect_type
        self.level = 0
        self.max_level = max_level

    def upgrade(self):
        """Aumenta o nível do upgrade."""
        if self.level < self.max_level:
            self.level += 1
            return True
        return False

    def get_effect_value(self):
        """Retorna o valor do efeito baseado no nível."""
        if self.effect_type == 'player_size':
            return 0.15 * self.level  # +15% tamanho por nível
        if self.effect_type == 'player_speed':
            return 0.12 * self.level  # +12% velocidade por nível
        if self.effect_type == 'magnet':
            return 50 * self.level  # Raio do ímã em pixels
        if self.effect_type == 'score_multiplier':
            return 0.25 * self.level  # +25% pontos por nível
        if self.effect_type == 'extra_life':
            return 1 * self.level # +1 vida por nível (nível único)
        if self.effect_type == 'shield':
            return 5.0 * self.level # 5s de invencibilidade
        if self.effect_type == 'dash':
            return 1 # Apenas para indicar que o dash está ativo
        if self.effect_type == 'dash_speed':
            return 0.18 * self.level  # +18% velocidade do dash por nível
        return 0

class UpgradeShop:
    """Sistema de loja de upgrades"""
    def __init__(self):
        self.available_upgrades = []
        self._initialize_upgrades()
        self.selected_upgrades = []

    def _initialize_upgrades(self):
        """Inicializa todos os upgrades disponíveis no jogo."""
        self.available_upgrades = [
            Upgrade("Rede Maior", "+15% Tamanho", 'player_size'),
            Upgrade("Nadadeiras Rápidas", "+12% Velocidade", 'player_speed'),
            Upgrade("Impulso Aquático", "Habilita o Dash", 'dash', max_level=1),
            Upgrade("Ímã de Lixo", "Atrai lixo próximo", 'magnet'),
            Upgrade("Vida Extra", "Ganha uma vida", 'extra_life', max_level=1),
            Upgrade("Reciclagem Eficiente", "+25% Pontos", 'score_multiplier'),
            Upgrade("Escudo de Bolhas", "5s de invencibilidade", 'shield', max_level=1),
            Upgrade("Turbina Oceânica", "+18% Aceleração do Dash", 'dash_speed'),
        ]

    def get_random_offer(self, count=3):
        """Retorna uma oferta aleatória de upgrades não selecionados."""
        unselected_upgrades = [up for up in self.available_upgrades if up not in self.selected_upgrades]
        return random.sample(unselected_upgrades, min(count, len(unselected_upgrades)))

    def select_upgrade(self, upgrade):
        """Adiciona um upgrade à lista de upgrades ativos."""
        if upgrade not in self.selected_upgrades:
            self.selected_upgrades.append(upgrade)

    def get_active_upgrades(self):
        """Retorna os upgrades ativos."""
        return self.selected_upgrades

    def reset_run(self):
        """Reseta os upgrades para uma nova run."""
        self.selected_upgrades = []
        for upgrade in self.available_upgrades:
            upgrade.level = 0

class UpgradeManager:
    """Gerencia os efeitos dos upgrades durante o jogo."""
    def __init__(self):
        self.active_upgrades = []
        self.reset_bonuses()

    def apply_upgrades(self, upgrades):
        """Aplica os bônus de todos os upgrades ativos."""
        self.active_upgrades = upgrades
        self.reset_bonuses()
        
        for upgrade in upgrades:
            value = upgrade.get_effect_value()
            if upgrade.effect_type == 'player_size':
                self.player_size_bonus += value
            elif upgrade.effect_type == 'player_speed':
                self.player_speed_bonus += value
            elif upgrade.effect_type == 'magnet':
                self.magnet_radius = max(self.magnet_radius, value)
            elif upgrade.effect_type == 'score_multiplier':
                self.score_multiplier_bonus += value
            elif upgrade.effect_type == 'extra_life':
                self.extra_lives += int(value)
            elif upgrade.effect_type == 'shield':
                self.shield_duration = value
            elif upgrade.effect_type == 'dash':
                self.has_dash = True
            elif upgrade.effect_type == 'echolocation':
                self.has_echolocation = True
            elif upgrade.effect_type == 'dash_speed':
                self.dash_speed_bonus += value

    def has_upgrade(self, name):
        """Verifica se um upgrade com o nome especificado está ativo."""
        return any(up.name == name for up in self.active_upgrades)

    def reset_bonuses(self):
        """Reseta todos os bônus para o estado inicial."""
        self.player_size_bonus = 0
        self.player_speed_bonus = 0
        self.magnet_radius = 0
        self.score_multiplier_bonus = 0
        self.extra_lives = 0
        self.shield_duration = 0
        self.has_dash = False
        self.has_echolocation = False
        self.dash_speed_bonus = 0
