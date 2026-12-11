"""Persistent keybinding settings and build-limit helpers."""

import json
import os

import pygame

from constants import TOWERS_DATA, WALLS_DATA

SETTINGS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "settings.json")

ACTION_LABELS = {
    "build": "Toggle Build Menu",
    "slot_1": "Build Slot 1 (Left)",
    "slot_2": "Build Slot 2",
    "slot_3": "Build Slot 3",
    "move_up": "Move Camera Up",
    "move_down": "Move Camera Down",
    "move_left": "Move Camera Left",
    "move_right": "Move Camera Right",
    "grid": "Show Map Grid",
    "pause": "Pause / Game Menu",
}

DEFAULT_KEYBINDINGS = {
    "build": pygame.K_b,
    "slot_1": pygame.K_1,
    "slot_2": pygame.K_2,
    "slot_3": pygame.K_3,
    "move_up": pygame.K_w,
    "move_down": pygame.K_s,
    "move_left": pygame.K_a,
    "move_right": pygame.K_d,
    "grid": pygame.K_x,
    "pause": pygame.K_ESCAPE,
}


def format_key(keycode):
    """Return a short human-readable label for a pygame keycode."""
    name = pygame.key.name(keycode)
    return name.upper() if name else str(keycode)


def find_key_collision(keybindings, action, new_key):
    """Return the conflicting action key if *new_key* is already bound elsewhere."""
    for other_action, bound_key in keybindings.items():
        if other_action != action and bound_key == new_key:
            return other_action
    return None


def _load_settings_data():
    """Load raw settings dictionary from disk."""
    if not os.path.exists(SETTINGS_FILE):
        return {}
    try:
        with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def _save_settings_data(data):
    """Write raw settings dictionary to disk as JSON."""
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except OSError:
        pass


def load_keybindings():
    """Load keybindings from disk, falling back to defaults for missing/invalid entries."""
    bindings = DEFAULT_KEYBINDINGS.copy()
    saved = _load_settings_data().get("keybindings", {})
    if isinstance(saved, dict):
        for action, default_key in DEFAULT_KEYBINDINGS.items():
            val = saved.get(action, default_key)
            if isinstance(val, int):
                bindings[action] = val
    return bindings


def save_keybindings(keybindings):
    """Persist *keybindings* to disk while preserving other settings."""
    data = _load_settings_data()
    data["keybindings"] = keybindings
    _save_settings_data(data)


def load_dropdown_option(default=0):
    """Load saved dropdown option index from disk."""
    val = _load_settings_data().get("dropdown_option", default)
    return val if isinstance(val, int) else default


def save_dropdown_option(index):
    """Persist selected dropdown option index to disk."""
    data = _load_settings_data()
    data["dropdown_option"] = index
    _save_settings_data(data)


def get_build_limits(game_state):
    """Return ``(max_towers, max_walls)`` unlocked for the current level."""
    if not game_state:
        return len(TOWERS_DATA), len(WALLS_DATA)
    if game_state.get("endless") or game_state.get("selected_level", 1) >= 3:
        return len(TOWERS_DATA), len(WALLS_DATA)
    if game_state.get("selected_level", 1) == 2:
        return 2, 1
    return 1, 1
