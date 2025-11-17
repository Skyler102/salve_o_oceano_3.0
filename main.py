import pygame
import sys
import os
import random
import time
import math

from config import WIDTH, HEIGHT, CAPTION, ICON, IMAGES_DIR, SOUNDS_DIR, NUM_TRASH, PLAYER_ORIG, TRASH_ORIG
from engine.background import Background
from engine.player import Player
from engine.trash import Trash
from engine.particles import ParticleSystem
from engine.audio import AudioManager
from engine.upgrades import UpgradeShop, UpgradeManager
from screens.menu import MenuScreen
from screens.ranking import RankingScreen
from screens.game_over import GameOverScreen
from screens.pause import PauseScreen
from screens.name_input import NameInputScreen
from screens.credits import CreditsScreen
from screens.upgrade_select import UpgradeSelectScreen
from db.ranking_db import criar_banco, registrar_jogador, atualizar_pontuacao

pygame.init()
criar_banco()

# window
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption(CAPTION)
try:
    icon = pygame.image.load(ICON)
    pygame.display.set_icon(icon)
except Exception:
    pass

clock = pygame.time.Clock()

# fonts
fonts = {
    'xl': pygame.font.Font(None, 64),
    'l': pygame.font.Font(None, 48),
    'm': pygame.font.Font(None, 36),
    's': pygame.font.Font(None, 24),
}

# load original images safely
def safe_load(path, fallback_color=(0, 0, 0)):
    try:
        return pygame.image.load(path)
    except Exception as e:
        print("Warning: couldn't load", path, ":", e)
        # create placeholder surface
        surf = pygame.Surface((800, 600))
        surf.fill(fallback_color)
        return surf

BG = safe_load(os.path.join(IMAGES_DIR, 'background.png'), (20,100,180))
IN_BG = safe_load(os.path.join(IMAGES_DIR, 'bemVindo.jpg'), (70,160,220))
PG_BG = safe_load(os.path.join(IMAGES_DIR, 'pregame_screen.png'), (50,130,200))
PLAYER_ORIG = safe_load(os.path.join(IMAGES_DIR, 'trash_bag.png'), (255,255,255))
TRASH_ORIG = safe_load(os.path.join(IMAGES_DIR, 'trash.png'), (255,255,255))
GM_BG = safe_load(os.path.join(IMAGES_DIR, 'gameover.jpeg'), (200,50,50))

# create managers
background = Background(BG)
IN_background = Background(IN_BG)
PG_background = Background(PG_BG)

background.resize(WIDTH, HEIGHT)
IN_background.resize(WIDTH, HEIGHT)
PG_background.resize(WIDTH, HEIGHT)

player = Player(PLAYER_ORIG, screen)
trash_list = [Trash(TRASH_ORIG, screen, i) for i in range(NUM_TRASH)]
particles = ParticleSystem(screen)
audio = AudioManager(SOUNDS_DIR)
try:
    audio.load_music('beach.wav')
    audio.play_music()
except Exception:
    pass

# screens
assets = {'IN': IN_background.resized, 'PG': PG_background.resized, 'GM': GM_BG}
menu = MenuScreen(screen, assets, fonts)
name_input_screen = NameInputScreen(screen, assets, fonts)
ranking_screen = RankingScreen(screen, assets, fonts)
game_over_screen = GameOverScreen(screen, assets, fonts)
pause_screen = PauseScreen(screen, fonts)
credits_screen = CreditsScreen(screen, assets, fonts)
upgrade_select_screen = UpgradeSelectScreen(screen, assets, fonts)

# game variables
score = 0
lost_trash = 0
max_lost_trash = 20
game_time = 0
running = True
state = 'name_input'
player_name = None

# Roguelike system
upgrade_shop = UpgradeShop()
upgrade_manager = UpgradeManager()
next_upgrade_threshold = 1000
pending_upgrades = []

# Shield variables
is_shield_active = False
shield_timer = 0

# helper to resize game objects
def resize_all(w, h):
    background.resize(w, h)
    IN_background.resize(w, h)
    PG_background.resize(w, h)
    player.resize()
    for t in trash_list:
        t.resize()

def reset_game():

    """Resets all game variables for a new match"""

    global score, lost_trash, game_time, next_upgrade_threshold, is_shield_active, shield_timer

    global last_press_time, left_taps, right_taps



    score = 0

    lost_trash = 0

    game_time = 0

    next_upgrade_threshold = 1000

    is_shield_active = False

    shield_timer = 0

    last_press_time = {'left': 0, 'right': 0}

    

    upgrade_shop.reset_run()

    upgrade_manager.reset_bonuses()

    player.reset_speed()

    for t in trash_list:

        t.reset(screen.get_width())

    

    player.apply_upgrades(upgrade_manager)

    max_lost_trash = 20 + upgrade_manager.extra_lives

    audio.play_music()



# Dash control variables

DOUBLE_TAP_TIME = 0.25  # Time in seconds to detect a double tap

last_press_time = {'left': 0, 'right': 0}



# main loop

while running:

    dt = clock.tick(60) / 1000.0

    current_time = time.time()



    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.VIDEORESIZE:

            screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)

            resize_all(event.w, event.h)

        

        if state == 'name_input':

            res = name_input_screen.handle_event(event)

            if res == 'play':

                player_name = name_input_screen.name

                registrar_jogador(player_name)

                state = 'menu'

        elif state == 'menu':

            res = menu.handle_event(event)

            if res == 'play':

                reset_game()

                state = 'play'

            elif res == 'ranking': state = 'ranking'

            elif res == 'credits': state = 'credits'

            elif res == 'quit': running = False

        elif state == 'ranking':

            if ranking_screen.handle_event(event) == 'back': state = 'menu'

        elif state == 'credits':

            if credits_screen.handle_event(event) == 'back': state = 'menu'

        elif state == 'play':

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_p: state = 'pause'

                

                if upgrade_manager.has_dash:

                    if event.key == pygame.K_LEFT:

                        if current_time - last_press_time['left'] < DOUBLE_TAP_TIME:

                            player.dash()

                        last_press_time['left'] = current_time

                    elif event.key == pygame.K_RIGHT:

                        if current_time - last_press_time['right'] < DOUBLE_TAP_TIME:

                            player.dash()

                        last_press_time['right'] = current_time



        elif state == 'pause':

            res = pause_screen.handle_event(event)

            if res == 'resume': state = 'play'

            elif res == 'quit': running = False

        elif state == 'upgrade_select':

            upgrade = upgrade_select_screen.handle_event(event)

            if upgrade:

                upgrade.upgrade()

                upgrade_shop.select_upgrade(upgrade)

                upgrade_manager.apply_upgrades(upgrade_shop.get_active_upgrades())

                player.apply_upgrades(upgrade_manager)

                

                if upgrade.effect_type == 'shield':

                    is_shield_active = True

                    shield_timer = upgrade_manager.shield_duration

                

                max_lost_trash = 20 + upgrade_manager.extra_lives

                state = 'play'

        elif state == 'gameover':

            res = game_over_screen.handle_event(event)

            if res == 'retry':

                reset_game()

                state = 'play'

            elif res == 'menu':

                audio.play_music()

                state = 'menu'

            elif res == 'quit': running = False



    # -- GAME STATE UPDATES --

    if state == 'play':

        game_time += dt

        background.draw(screen)

        

        difficulty_level = score // 1000

        speed_multiplier = 1.0 + (difficulty_level * 0.08)



        keys = pygame.key.get_pressed()

        dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT])

        player.move(dx, dt)



        if is_shield_active:

            shield_timer -= dt

            if shield_timer <= 0:

                is_shield_active = False



        player_rect = player.image.get_rect(topleft=(player.x, player.y))



        for t in trash_list:

            t.update_speed(speed_multiplier)

            t.update(dt)



            # Magnet effect

            if upgrade_manager.magnet_radius > 0:

                dist_x = (player_rect.centerx - t.x)

                dist_y = (player_rect.centery - t.y)

                distance = math.hypot(dist_x, dist_y)

                if distance > 1 and distance < upgrade_manager.magnet_radius:

                    t.x += (dist_x / distance) * 4.5 # Increased attraction force

                    t.y += (dist_y / distance) * 4.5



            if t.off_screen():

                if not is_shield_active:

                    lost_trash += 1

                t.reset(screen.get_width())

            

            if t.collide_with(player):

                points_gained = int(50 * (1 + upgrade_manager.score_multiplier_bonus))

                score += points_gained

                particles.emit(player_rect.center, count=15)

                snd = audio.load_sound('trash.wav')

                if snd: snd.play()

                t.reset(screen.get_width())

                

                if score >= next_upgrade_threshold:

                    pending_upgrades = upgrade_shop.get_random_offer(3)

                    if pending_upgrades:

                        upgrade_select_screen.set_upgrades(pending_upgrades)

                        state = 'upgrade_select'

                        next_upgrade_threshold += 1000



        particles.update()



        # HUD

        score_txt = fonts['m'].render(f'Pontos: {score}', True, (255, 255, 100))

        screen.blit(score_txt, (20,20))

        lost_txt = fonts['s'].render(f'Lixo perdido: {lost_trash}/{max_lost_trash}', True, (255, 100, 100))

        screen.blit(lost_txt, (20,60))

        time_txt = fonts['s'].render(f'Tempo: {int(game_time)}s', True, (255, 150, 0))

        screen.blit(time_txt, (20, 90))



        active_upgrades = upgrade_shop.get_active_upgrades()

        for i, upgrade in enumerate(active_upgrades):

            upgrade_txt = fonts['s'].render(f"{upgrade.name} (Nv.{upgrade.level})", True, (150, 220, 255))

            screen.blit(upgrade_txt, (20, 120 + i * 25))



        for t in trash_list: t.draw()

        player.draw()

        particles.draw()



        if lost_trash >= max_lost_trash:

            audio.stop_music()

            snd = audio.load_sound('losing.wav')

            if snd: snd.play()

            atualizar_pontuacao(player_name, score)

            state = 'gameover'



    elif state == 'name_input': name_input_screen.draw()

    elif state == 'menu': background.draw(screen); menu.draw()

    elif state == 'ranking': ranking_screen.draw()

    elif state == 'credits': credits_screen.draw()

    elif state == 'upgrade_select': background.draw(screen); upgrade_select_screen.draw()

    elif state == 'pause': background.draw(screen); pause_screen.draw()

    elif state == 'gameover': game_over_screen.draw(score=score)



    pygame.display.update()



pygame.quit()

sys.exit()
