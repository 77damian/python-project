"""HUD overlay builder for the tower defense game.

Displays live game information (HP, wave, gold) and provides a toggleable build panel
with a secondary tower selection window (5 buttons).
"""

from typing import Dict, Any

import pygame
from building.building import Wall
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, TOWERS_DATA, TOWER_BASE_IMAGES, WALLS_DATA
from settings import get_build_limits
from ui import Frame, Button, Label, Bar


def create_hud(ui_manager, game_state: Dict[str, Any]) -> Dict[str, Any]:
    """Build the HUD overlay and register it with *ui_manager*.

    Args:
        ui_manager: The active UIManager instance.
        game_state: Mutable dict holding live game data.

    Returns:
        The game_state dict.
    """

    # Root HUD frame spanning the full screen (free layout)
    hud_root = Frame(
        x=0,
        y=0,
        width=SCREEN_WIDTH,
        height=SCREEN_HEIGHT,
        layout="free",
        padding=0,
        gap=0,
        bg_color=None,
        border_color=None,
    )

    # =========================================================================
    # Top bar — spanning full width, free layout for precise section alignment
    # =========================================================================
    bar_height = 45
    top_bar = Frame(
        x=0,
        y=0,
        width=SCREEN_WIDTH,
        height=bar_height,
        layout="free",
        padding=0,
        gap=0,
        bg_color=(20, 20, 32),
        border_color=(45, 45, 70),
        border_width=1,
    )

    # 1. Left: HP indicator
    hp_bar = Bar(
        value=lambda: game_state["tower_hp"],
        max_value=lambda: game_state["tower_max_hp"],
        width=180,
        height=20,
        fill_color=(220, 60, 60),
        bg_color=(45, 25, 30),
        border_color=(90, 90, 120),
        border_width=2,
    )
    top_bar.add(hp_bar, x=30, y=12)

    # 2. Center: Wave indicator
    wave_frame = Frame(
        layout="horizontal",
        padding=0,
        gap=0,
    )

    def wave_text():
        if game_state["endless"]:
            return f"WAVE {game_state['wave']}"
        return f"WAVE {game_state['wave']}/{game_state['max_waves']}"

    wave_label = Label(
        text=wave_text,
        font_size=28,
        color=(255, 230, 100),
    )
    wave_frame.add(wave_label)
    top_bar.add(wave_frame, x=(SCREEN_WIDTH // 2) - 75, y=10)

    # 3. Right: Gold indicator
    gold_label = Label(
        text=lambda: f"GOLD: {game_state['gold']}",
        font_size=26,
        color=(255, 215, 0),
    )
    top_bar.add(gold_label, x=SCREEN_WIDTH - 270, y=12)

    # 4. Far Right: Pause/Menu toggle button
    def toggle_pause():
        game_state["paused"] = not game_state.get("paused", False)
        if game_state["paused"]:
            pause_menu.show()
        else:
            pause_menu.hide()

    menu_btn = Button(
        text="Menu",
        width=110,
        height=32,
        on_click=toggle_pause,
        bg_color=(45, 45, 75),
        hover_color=(70, 70, 115),
        press_color=(95, 95, 145),
        text_color=(255, 255, 255),
        font_size=16,
    )
    top_bar.add(menu_btn, x=SCREEN_WIDTH - 125, y=7)

    hud_root.add(top_bar, x=0, y=0)

    # =========================================================================
    # Pause menu popup — centered modal frame
    # =========================================================================
    pause_menu = Frame(
        width=340,
        height=None,
        layout="vertical",
        padding=28,
        gap=18,
        bg_color=(18, 18, 30),
        border_color=(80, 80, 130),
        border_width=2,
        anchor="center",
    )
    pause_menu.set_anchor_target(SCREEN_WIDTH, SCREEN_HEIGHT)

    pause_title = Label(
        text="GAME PAUSED",
        font_size=36,
        color=(255, 215, 60),
    )
    pause_menu.add(pause_title)

    def resume_game():
        game_state["paused"] = False
        pause_menu.hide()

    def go_to_main_menu():
        game_state["paused"] = False
        game_state["restart_requested"] = True
        game_state["selected_building"] = None
        game_state["clear_building"] = True
        pause_menu.hide()
        build_panel.hide()
        tower_panel.hide()
        wall_panel.hide()
        ui_manager.set_screen("main_menu")

    resume_btn = Button(
        text="Resume",
        width=230,
        height=48,
        on_click=resume_game,
        bg_color=(50, 50, 80),
        hover_color=(75, 75, 120),
        press_color=(100, 100, 155),
        text_color=(255, 255, 255),
        font_size=22,
    )
    pause_menu.add(resume_btn)

    def open_options():
        game_state["options_return_screen"] = "game"
        ui_manager.set_screen("options")

    options_btn = Button(
        text="Options",
        width=230,
        height=48,
        on_click=open_options,
        bg_color=(50, 50, 80),
        hover_color=(75, 75, 120),
        press_color=(100, 100, 155),
        text_color=(255, 255, 255),
        font_size=22,
    )
    pause_menu.add(options_btn)

    exit_to_menu_btn = Button(
        text="Main Menu",
        width=230,
        height=48,
        on_click=go_to_main_menu,
        bg_color=(110, 45, 45),
        hover_color=(145, 60, 60),
        press_color=(180, 80, 80),
        text_color=(255, 255, 255),
        font_size=22,
    )
    pause_menu.add(exit_to_menu_btn)

    pause_menu.hide()
    hud_root.add(pause_menu)
    hud_root.toggle_pause = toggle_pause

    # =========================================================================
    # Build panel — bottom center bar with "Wall" and "Tower" buttons
    # =========================================================================
    btn_w, btn_h = 95, 55
    padding = 12
    gap = 14
    panel_w = padding * 2 + 2 * btn_w + gap
    panel_h = btn_h + padding * 2

    build_panel = Frame(
        x=(SCREEN_WIDTH - panel_w) // 2,
        y=SCREEN_HEIGHT - panel_h - 20,
        width=panel_w,
        height=panel_h,
        layout="horizontal",
        padding=padding,
        gap=gap,
        bg_color=(22, 22, 36),
        border_color=(70, 70, 110),
        border_width=2,
    )

    btn_bg = (45, 45, 75)
    btn_hover = (70, 70, 115)
    btn_press = (95, 95, 145)
    locked_bg = (28, 28, 42)
    locked_text_color = (120, 120, 140)

    def _dim_icon(icon):
        dimmed = icon.copy()
        dimmed.fill((90, 90, 90), special_flags=pygame.BLEND_RGB_MULT)
        return dimmed

    def _refresh_build_buttons(entries, max_unlocked):
        for entry in entries:
            btn = entry["button"]
            if entry["order"] <= max_unlocked:
                btn.bg_color = btn_bg
                btn.hover_color = btn_hover
                btn.press_color = btn_press
                btn.text_color = (255, 255, 255)
                btn.text = entry["unlocked_text"]
                btn.icon = entry["icon"]
            else:
                btn.bg_color = locked_bg
                btn.hover_color = locked_bg
                btn.press_color = locked_bg
                btn.text_color = locked_text_color
                btn.text = entry["locked_text"]
                btn.icon = entry["locked_icon"]

    # Wall button (toggles the wall selection panel)
    def toggle_wall_panel():
        wall_panel.toggle()
        if wall_panel.visible:
            tower_panel.hide()
            _, max_walls = get_build_limits(game_state)
            _refresh_build_buttons(wall_buttons, max_walls)

    wall_btn = Button(
        text="Wall",
        width=btn_w,
        height=btn_h,
        on_click=toggle_wall_panel,
        bg_color=btn_bg,
        hover_color=btn_hover,
        press_color=btn_press,
        text_color=(255, 255, 255),
        font_size=18,
    )
    build_panel.add(wall_btn)

    # Tower button (toggles the tower selection panel)
    def toggle_tower_panel():
        tower_panel.toggle()
        if tower_panel.visible:
            wall_panel.hide()
            max_towers, _ = get_build_limits(game_state)
            _refresh_build_buttons(tower_buttons, max_towers)

    tower_btn = Button(
        text="Tower",
        width=btn_w,
        height=btn_h,
        on_click=toggle_tower_panel,
        bg_color=(55, 45, 80),
        hover_color=(80, 65, 115),
        press_color=(105, 85, 145),
        text_color=(255, 255, 255),
        font_size=18,
    )
    build_panel.add(tower_btn)

    build_panel.hide()
    hud_root.add(build_panel, x=build_panel.x, y=build_panel.y)

    # =========================================================================
    # Tower Selection Window — square buttons with tower icon and caption
    # =========================================================================
    t_btn_w, t_btn_h = 90, 90
    t_padding = 12
    t_gap = 10
    num_towers = 3
    t_panel_w = t_padding * 2 + num_towers * t_btn_w + (num_towers - 1) * t_gap
    t_panel_h = t_btn_h + t_padding * 2

    tower_panel = Frame(
        x=(SCREEN_WIDTH - t_panel_w) // 2,
        y=build_panel.y - t_panel_h - 10,
        width=t_panel_w,
        height=t_panel_h,
        layout="horizontal",
        padding=t_padding,
        gap=t_gap,
        bg_color=(22, 22, 36),
        border_color=(80, 80, 130),
        border_width=2,
    )

    base_icon = pygame.image.load(TOWER_BASE_IMAGES[1]).convert_alpha()
    tower_buttons = []

    for i in range(1, num_towers + 1):
        tower_idx = i
        tower_data = TOWERS_DATA[tower_idx]
        head_icon = pygame.image.load(tower_data["head_img"]).convert_alpha()

        # Composite base + head into a single preview surface
        icon_w = max(base_icon.get_width(), head_icon.get_width())
        icon_h = max(base_icon.get_height(), head_icon.get_height())
        tower_icon = pygame.Surface((icon_w, icon_h), pygame.SRCALPHA)
        tower_icon.blit(base_icon, base_icon.get_rect(center=(icon_w // 2, icon_h // 2)))
        tower_icon.blit(head_icon, head_icon.get_rect(center=(icon_w // 2, icon_h // 2)))
        locked_tower_icon = _dim_icon(tower_icon)

        def _make_tower_click(idx=tower_idx, order=i):
            def handler():
                max_towers, _ = get_build_limits(game_state)
                if order > max_towers:
                    return
                game_state["selected_building"] = idx
                tower_panel.hide()
            return handler

        unlocked_text = f"{tower_data['name']}\n{tower_data['cost']}"
        t_button = Button(
            text=unlocked_text,
            width=t_btn_w,
            height=t_btn_h,
            on_click=_make_tower_click(),
            bg_color=btn_bg,
            hover_color=btn_hover,
            press_color=btn_press,
            text_color=(255, 255, 255),
            font_size=15,
            icon=tower_icon,
        )
        tower_panel.add(t_button)
        tower_buttons.append({
            "order": i,
            "button": t_button,
            "unlocked_text": unlocked_text,
            "locked_text": f"{tower_data['name']}\nLocked",
            "icon": tower_icon,
            "locked_icon": locked_tower_icon,
        })

    tower_panel.hide()
    hud_root.add(tower_panel, x=tower_panel.x, y=tower_panel.y)

    # =========================================================================
    # Wall Selection Window — 2 buttons
    # =========================================================================
    num_walls = 2
    w_panel_w = t_padding * 2 + num_walls * t_btn_w + (num_walls - 1) * t_gap
    w_panel_h = t_btn_h + t_padding * 2

    wall_panel = Frame(
        x=(SCREEN_WIDTH - w_panel_w) // 2,
        y=build_panel.y - w_panel_h - 10,
        width=w_panel_w,
        height=w_panel_h,
        layout="horizontal",
        padding=t_padding,
        gap=t_gap,
        bg_color=(22, 22, 36),
        border_color=(80, 80, 130),
        border_width=2,
    )

    wall_buttons = []
    for order, (wall_id, wall_data) in enumerate(WALLS_DATA.items(), start=1):
        wall_icon = Wall.load_icon(wall_data["img"], wall_id)
        locked_wall_icon = _dim_icon(wall_icon)

        def _make_wall_click(idx=wall_id, wall_order=order):
            def handler():
                _, max_walls = get_build_limits(game_state)
                if wall_order > max_walls:
                    return
                game_state["selected_building"] = idx
                wall_panel.hide()

            return handler

        unlocked_text = f"{wall_data['name']}\n{wall_data['cost']}"
        w_button = Button(
            text=unlocked_text,
            width=t_btn_w,
            height=t_btn_h,
            on_click=_make_wall_click(),
            bg_color=btn_bg,
            hover_color=btn_hover,
            press_color=btn_press,
            text_color=(255, 255, 255),
            font_size=14,
            icon=wall_icon,
        )
        wall_panel.add(w_button)
        wall_buttons.append({
            "order": order,
            "button": w_button,
            "unlocked_text": unlocked_text,
            "locked_text": f"{wall_data['name']}\nLocked",
            "icon": wall_icon,
            "locked_icon": locked_wall_icon,
        })

    wall_panel.hide()
    hud_root.add(wall_panel, x=wall_panel.x, y=wall_panel.y)

    # =========================================================================
    # Toggle button — bottom right
    # =========================================================================
    def toggle_build():
        build_panel.toggle()
        if not build_panel.visible:
            tower_panel.hide()
            wall_panel.hide()
            game_state["selected_building"] = None
            game_state["clear_building"] = True

    toggle_btn = Button(
        text="Build",
        width=110,
        height=45,
        on_click=toggle_build,
        bg_color=(50, 45, 75),
        hover_color=(80, 70, 115),
        press_color=(110, 95, 145),
        text_color=(255, 255, 255),
        font_size=18,
    )
    hud_root.add(toggle_btn, x=SCREEN_WIDTH - 130, y=SCREEN_HEIGHT - 65)

    hud_root.toggle_build_panel = toggle_build

    def trigger_build_slot(slot_idx):
        if tower_panel.visible:
            if 1 <= slot_idx <= len(tower_buttons):
                tower_buttons[slot_idx - 1]["button"].on_click()
        elif wall_panel.visible:
            if 1 <= slot_idx <= len(wall_buttons):
                wall_buttons[slot_idx - 1]["button"].on_click()
        elif build_panel.visible:
            if slot_idx == 1:
                toggle_wall_panel()
            elif slot_idx == 2:
                toggle_tower_panel()

    hud_root.trigger_build_slot = trigger_build_slot

    # Register overlay
    ui_manager.add_overlay("hud", hud_root)

    return game_state
