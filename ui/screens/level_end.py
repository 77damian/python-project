"""Level end screen (victory / game over) with Next, Restart and Main Menu buttons."""

from constants import SCREEN_WIDTH, SCREEN_HEIGHT, LEVELS
from ui import Frame, Button, Label


def create_level_end(ui_manager, game_state):
    """Build the level end screen and register it with *ui_manager*."""
    panel_w, panel_h = 340, 230
    root = Frame(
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

    panel = Frame(
        x=(SCREEN_WIDTH - panel_w) // 2,
        y=(SCREEN_HEIGHT - panel_h) // 2,
        width=panel_w,
        height=panel_h,
        layout="vertical",
        padding=24,
        gap=18,
        bg_color=(24, 24, 38),
        border_color=(90, 90, 140),
        border_width=2,
    )

    def title_text():
        if game_state.get("endless"):
            return f"SURVIVED {game_state['wave'] - 1} WAVES"
        return "LEVEL COMPLETE" if game_state.get("level_won") else "GAME OVER"

    title = Label(
        text=title_text,
        font_size=36,
        color=(255, 220, 100),
    )
    panel.add(title)

    def on_restart():
        game_state["restart_requested"] = True
        ui_manager.set_screen("game")

    def on_menu():
        game_state["restart_requested"] = True
        ui_manager.set_screen("main_menu")

    # after the last level the next thing is endless mode
    def on_next():
        if game_state["selected_level"] < len(LEVELS):
            game_state["selected_level"] += 1
        else:
            game_state["endless"] = True
        on_restart()

    next_btn = Button(
        text=lambda: "Next Level" if game_state["selected_level"] < len(LEVELS) else "Endless Mode",
        width=panel_w - 48,
        height=46,
        on_click=on_next,
        bg_color=(50, 50, 80),
        hover_color=(75, 75, 120),
        press_color=(100, 100, 155),
        text_color=(255, 255, 255),
        font_size=22,
    )
    panel.add(next_btn)

    restart_btn = Button(
        text="Restart Level",
        width=panel_w - 48,
        height=46,
        on_click=on_restart,
        bg_color=(50, 80, 55),
        hover_color=(70, 115, 78),
        press_color=(90, 145, 100),
        text_color=(255, 255, 255),
        font_size=22,
    )
    panel.add(restart_btn)

    menu_btn = Button(
        text="Main Menu",
        width=panel_w - 48,
        height=46,
        on_click=on_menu,
        bg_color=(60, 45, 75),
        hover_color=(90, 68, 115),
        press_color=(120, 90, 150),
        text_color=(255, 255, 255),
        font_size=22,
    )
    panel.add(menu_btn)

    root.add(panel, x=panel.x, y=panel.y)

    # the next button only appears after a win
    def refresh():
        next_btn.visible = game_state["level_won"]
        panel.height = panel_h + (next_btn.height + panel.gap if next_btn.visible else 0)
        panel.y = (SCREEN_HEIGHT - panel.height) // 2

    root.refresh = refresh
    ui_manager.add_screen("level_end", root)
