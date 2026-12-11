import sys

import pygame

from constants import *
from camera import Camera
from map import Map
from level_manager import LevelManager
from ui.ui_manager import UIManager
from ui.screens.main_menu import create_main_menu
from ui.screens.level_select import create_level_select
from ui.screens.options import create_options
from ui.screens.hud import create_hud
from ui.screens.level_end import create_level_end

pygame.init()

clock = pygame.time.Clock()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tower Defense")

camera = Camera()

map_manager = Map(screen, camera)
ui_manager = UIManager(screen)
level = LevelManager(screen, camera, map_manager)
game_state = level.game_state

# Create all screens
create_main_menu(ui_manager, game_state)
create_level_select(ui_manager, game_state)
create_options(ui_manager, game_state)
create_hud(ui_manager, game_state)
create_level_end(ui_manager, game_state)

# Start on main menu
ui_manager.set_screen("main_menu")

mouse_1_held = False

def _is_mouse_over_hud(ui_mgr, pos):
    hud = ui_mgr.overlays.get("hud")
    if not hud or not hud.visible:
        return False
    for child in hud.children:
        if child.visible and child.get_rect().collidepoint(pos):
            return True
    return False


while True:
    dt = clock.tick(60) / 1000.0

    place_clicked = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            mouse_1_held = False

        over_hud = (
                ui_manager.get_active_screen_name() == "game"
                and hasattr(event, "pos")
                and _is_mouse_over_hud(ui_manager, event.pos)
        )

        if ui_manager.handle_event(event) and (
                ui_manager.get_active_screen_name() != "game" or over_hud
        ):
            continue

        # Game-specific events (only when in "game" screen)
        if ui_manager.get_active_screen_name() == "game":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_state.get("paused", False):
                place_clicked = True
                mouse_1_held = True
            elif event.type == pygame.MOUSEWHEEL and not game_state.get("paused", False):
                camera.zoom_by(event.y * ZOOM_SPEED)
            elif event.type == pygame.KEYDOWN:
                kb = game_state["keybindings"]
                hud_overlay = ui_manager.overlays.get("hud")
                if event.key == kb["build"] and not game_state.get("paused", False):
                    if hud_overlay and hasattr(hud_overlay, "toggle_build_panel"):
                        hud_overlay.toggle_build_panel()
                elif event.key == kb["pause"]:
                    if hud_overlay and hasattr(hud_overlay, "toggle_pause"):
                        hud_overlay.toggle_pause()
                elif not game_state.get("paused", False) and hud_overlay and hasattr(hud_overlay, "trigger_build_slot"):
                    for slot_idx, slot_key in enumerate(("slot_1", "slot_2", "slot_3"), start=1):
                        if event.key == kb[slot_key]:
                            hud_overlay.trigger_build_slot(slot_idx)
                            break

    current_screen = ui_manager.get_active_screen_name()

    if game_state.get("restart_requested"):
        level.reset()

    # --- GAME SCREEN LOGIC ---
    if current_screen == "game":
        # Show HUD overlay during gameplay
        ui_manager.show_overlay("hud")
        is_paused = game_state.get("paused", False)

        if not is_paused:
            # Check if building selected via UI
            if game_state.get("clear_building"):
                level.build_manager.clear_selection()
                game_state["clear_building"] = False

            if game_state.get("selected_building") is not None:
                level.build_manager.select_building(game_state["selected_building"])
                game_state["selected_building"] = None

            keys = pygame.key.get_pressed()
            kb = game_state["keybindings"]
            bound_keys = set(kb.values())
            camera_speed = CAMERA_SPEED * dt / camera.zoom

            if keys[kb["move_left"]] or (pygame.K_LEFT not in bound_keys and keys[pygame.K_LEFT]):
                camera.move(-camera_speed, 0)
            if keys[kb["move_right"]] or (pygame.K_RIGHT not in bound_keys and keys[pygame.K_RIGHT]):
                camera.move(camera_speed, 0)
            if keys[kb["move_up"]] or (pygame.K_UP not in bound_keys and keys[pygame.K_UP]):
                camera.move(0, -camera_speed)
            if keys[kb["move_down"]] or (pygame.K_DOWN not in bound_keys and keys[pygame.K_DOWN]):
                camera.move(0, camera_speed)

            level.build_manager.handle_keys(keys, place_clicked, game_state, mouse_1_held)

            level.wave_manager.update(dt, level.enemies, level.crystal)

            alive_before = list(level.enemies)
            map_manager.update(pygame.mouse.get_pos())
            level.enemies.update(dt, level.bullets, level.build_manager.buildings, level.crystal)
            level.bullets.update(dt)
            level.build_manager.update(dt, pygame.mouse.get_pos(), level.enemies, level.bullets)

            for enemy in alive_before:
                if not enemy.alive():
                    game_state["gold"] += getattr(enemy, "gold_reward", 10)
            game_state["tower_hp"] = max(0, level.crystal.health)
            lost = level.crystal.health <= 0
            if (lost or level.wave_manager.finished) and not game_state["game_over"]:
                game_state["game_over"] = True
                game_state["level_won"] = not lost
                if not lost:
                    level.complete_level()
                ui_manager.screens["level_end"].refresh()
                ui_manager.set_screen("level_end")
        else:
            mouse_1_held = False

        # --- Draw game world ---
        screen.fill("black")
        map_manager.draw()
        level.build_manager.draw()

        for enemy in level.enemies:
            enemy.draw(screen, camera)
        for bullet in level.bullets:
            bullet.draw(screen, camera)
        if not is_paused:
            keys = pygame.key.get_pressed()
            if keys[game_state["keybindings"]["grid"]]:
                map_manager.draw_grid()
        else:
            dim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            dim.fill((0, 0, 0, 140))
            screen.blit(dim, (0, 0))

    else:
        # Menu screens — dark background
        ui_manager.hide_overlay("hud")
        screen.fill((10, 10, 20))

    # --- Draw UI on top ---
    ui_manager.update(dt)
    ui_manager.draw()

    pygame.display.flip()
