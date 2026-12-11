"""Manages the active level state, entities, and level reset."""

import pygame

from building.building import Crystal
from building.building_manager import BuildingManager
from constants import CRYSTAL_HEALTH, ENDLESS, LEVELS
from settings import load_keybindings
from wave_manager import WaveManager, endless_waves


class LevelManager:
    """Holds all runtime state for the current level and handles resetting it."""

    def __init__(self, screen, camera, map_manager):
        self.screen = screen
        self.camera = camera
        self.map_manager = map_manager

        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()

        self.build_manager = None
        self.crystal = None
        self.wave_manager = None

        self.game_state = {
            "wave": 1,
            "max_waves": 0,
            "gold": 0,
            "tower_hp": CRYSTAL_HEALTH,
            "tower_max_hp": CRYSTAL_HEALTH,
            "selected_building": None,
            "paused": False,
            "game_over": False,
            "level_won": False,
            "restart_requested": False,
            "selected_level": 1,
            "endless": False,
            "unlocked_level": 1,  # len(LEVELS) + 1 unlocks endless
            "keybindings": load_keybindings(),
            "options_return_screen": "main_menu",
        }

        self.reset()

    def complete_level(self):
        """Unlock whatever comes after the level that was just won."""
        unlocked = self.game_state["selected_level"] + 1
        self.game_state["unlocked_level"] = max(self.game_state["unlocked_level"], unlocked)

    def reset(self):
        """Reset all level entities and state to initial values."""
        self.enemies.empty()
        self.bullets.empty()
        if self.game_state["endless"]:
            level_num, gold = ENDLESS["level"], ENDLESS["gold"]
            waves, max_waves = endless_waves(), None
        else:
            level_num = self.game_state["selected_level"]
            level = LEVELS[level_num]
            gold = level["gold"]
            waves, max_waves = level["waves"].values(), len(level["waves"])
        self.map_manager.load_level(level_num)
        self.camera.load_map(self.map_manager.cols, self.map_manager.rows)
        self.wave_manager = WaveManager(self.game_state, self.camera.box, waves)
        self.build_manager = BuildingManager(self.screen, self.camera, self.map_manager)
        self.crystal = Crystal(self.map_manager.crystal_tile.x, self.map_manager.crystal_tile.y)
        self.build_manager.add_building(self.crystal)

        self.game_state["max_waves"] = max_waves
        self.game_state["gold"] = gold
        self.game_state["tower_hp"] = CRYSTAL_HEALTH
        self.game_state["tower_max_hp"] = CRYSTAL_HEALTH
        self.game_state["selected_building"] = None
        self.game_state["paused"] = False
        self.game_state["game_over"] = False
        self.game_state["level_won"] = False
        self.game_state["restart_requested"] = False
