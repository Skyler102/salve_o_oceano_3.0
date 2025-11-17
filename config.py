import os
import pygame

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')
IMAGES_DIR = os.path.join(ASSETS_DIR, 'images')
SOUNDS_DIR = os.path.join(ASSETS_DIR, 'sounds')

# Window default
WIDTH, HEIGHT = 1000, 700
CAPTION = "Salve o Oceano"
ICON = os.path.join(IMAGES_DIR, 'icon.png')

# Game settings
NUM_TRASH = 10
PLAYER_BASE_SCALE = 0.12  # fraction of width
TRASH_BASE_SCALE = 0.06
PARTICLE_COUNT = 20

# Database
DB_PATH = os.path.join(BASE_DIR, 'db', 'ranking.db')

# Load original images
def safe_load_image(path, fallback_size=(100, 100)):
    """Safely load image from path with fallback"""
    try:
        return pygame.image.load(path)
    except Exception as e:
        print(f"Warning: couldn't load {path}: {e}")
        # Create placeholder surface
        surf = pygame.Surface(fallback_size, pygame.SRCALPHA)
        pygame.draw.circle(surf, (100, 200, 255), (fallback_size[0]//2, fallback_size[1]//2), fallback_size[0]//2)
        return surf

# Load player and trash images
PLAYER_ORIG = safe_load_image(os.path.join(IMAGES_DIR, 'trash_bag.png'), (100, 100))
TRASH_ORIG = safe_load_image(os.path.join(IMAGES_DIR, 'trash.png'), (80, 80))
