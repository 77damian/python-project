"""Options screen for rebinding game controls with collision detection."""

import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from settings import (
    ACTION_LABELS,
    DEFAULT_KEYBINDINGS,
    find_key_collision,
    format_key,
    load_dropdown_option,
    save_dropdown_option,
    save_keybindings,
)
from ui import Button, Dropdown, Frame, Label

LEFT_ACTIONS = ("build", "slot_1", "slot_2", "slot_3")
RIGHT_ACTIONS = ("move_up", "move_down", "move_left", "move_right", "grid", "pause")


class _OptionsFrame(Frame):
    """Root frame that intercepts key presses and renders open dropdowns on top."""

    def __init__(self, on_keydown, **kwargs):
        super().__init__(**kwargs)
        self._on_keydown = on_keydown
        self.dropdowns = []

    def handle_event(self, event):
        if self.visible:
            for dd in self.dropdowns:
                if dd.is_open and dd.handle_event(event):
                    return True
            if event.type == pygame.KEYDOWN and self._on_keydown(event.key):
                return True
        return super().handle_event(event)

    def draw(self, screen):
        super().draw(screen)
        if self.visible:
            for dd in self.dropdowns:
                dd.draw_list(screen)


def create_options(ui_manager, game_state):
    """Build the options screen and register it with *ui_manager*."""
    state = {
        "listening": None,
        "warning": "",
    }
    action_buttons = {}

    btn_bg = (50, 50, 80)
    btn_hover = (70, 70, 110)
    btn_press = (90, 90, 140)
    listen_bg = (110, 85, 35)
    listen_hover = (135, 105, 45)

    def _refresh_buttons():
        for action, btn in action_buttons.items():
            if state["listening"] == action:
                btn.bg_color = listen_bg
                btn.hover_color = listen_hover
            else:
                btn.bg_color = btn_bg
                btn.hover_color = btn_hover

    def _handle_keydown(keycode):
        action = state["listening"]
        if action is None:
            return False

        kb = game_state["keybindings"]
        conflict = find_key_collision(kb, action, keycode)
        if conflict is not None:
            state["warning"] = (
                f"Key [{format_key(keycode)}] is already used by {ACTION_LABELS[conflict]}!"
            )
            return True

        kb[action] = keycode
        save_keybindings(kb)
        state["listening"] = None
        state["warning"] = ""
        _refresh_buttons()
        return True

    root = _OptionsFrame(
        on_keydown=_handle_keydown,
        width=900,
        height=None,
        layout="vertical",
        padding=26,
        gap=16,
        bg_color=(18, 18, 30),
        border_color=(70, 70, 110),
        border_width=2,
        anchor="center",
    )
    root.set_anchor_target(SCREEN_WIDTH, SCREEN_HEIGHT)

    title = Label(
        text="OPTIONS - CONTROLS",
        font_size=40,
        color=(255, 215, 60),
    )
    root.add(title)

    columns = Frame(
        width=848,
        height=340,
        layout="horizontal",
        padding=0,
        gap=28,
        bg_color=None,
    )

    def _build_column(actions):
        col = Frame(
            width=410,
            height=340,
            layout="vertical",
            padding=0,
            gap=10,
            bg_color=None,
        )
        for action in actions:
            row = Frame(
                width=410,
                height=44,
                layout="free",
                padding=0,
                gap=0,
                bg_color=None,
            )
            lbl = Label(
                text=ACTION_LABELS[action],
                font_size=22,
                color=(230, 230, 240),
                align="left",
            )
            row.add(lbl, x=0, y=12)

            def _make_click(act=action):
                def _on_click():
                    if state["listening"] == act:
                        state["listening"] = None
                    else:
                        state["listening"] = act
                    state["warning"] = ""
                    _refresh_buttons()
                return _on_click

            def _make_text(act=action):
                def _get_text():
                    if state["listening"] == act:
                        return "[Press key]"
                    return f"[{format_key(game_state['keybindings'][act])}]"
                return _get_text

            key_btn = Button(
                text=_make_text(),
                width=140,
                height=42,
                on_click=_make_click(),
                bg_color=btn_bg,
                hover_color=btn_hover,
                press_color=btn_press,
                text_color=(255, 255, 255),
                font_size=20,
            )
            action_buttons[action] = key_btn
            row.add(key_btn, x=265, y=1)
            col.add(row)
        return col

    columns.add(_build_column(LEFT_ACTIONS))
    columns.add(_build_column(RIGHT_ACTIONS))
    root.add(columns)

    dropdown_row = Frame(
        width=420,
        height=44,
        layout="free",
        padding=0,
        gap=0,
        bg_color=None,
    )
    dropdown_lbl = Label(
        text="Select Option",
        font_size=22,
        color=(230, 230, 240),
        align="left",
    )
    dropdown_row.add(dropdown_lbl, x=0, y=12)

    def _on_dropdown_change(index, value):
        game_state["dropdown_option"] = index
        save_dropdown_option(index)

    dropdown_options = ["Option 1", "Option 2", "Option 3"]
    saved_idx = load_dropdown_option(0)
    if not (0 <= saved_idx < len(dropdown_options)):
        saved_idx = 0
    game_state["dropdown_option"] = saved_idx

    placeholder_dropdown = Dropdown(
        options=dropdown_options,
        selected_index=saved_idx,
        width=200,
        height=40,
        on_change=_on_dropdown_change,
    )
    dropdown_row.add(placeholder_dropdown, x=210, y=2)
    root.dropdowns.append(placeholder_dropdown)
    root.add(dropdown_row)

    warning_label = Label(
        text=lambda: state["warning"] or " ",
        font_size=22,
        color=(255, 95, 95),
    )
    root.add(warning_label)

    footer = Frame(
        width=460,
        height=50,
        layout="horizontal",
        padding=0,
        gap=20,
        bg_color=None,
    )

    def _reset_defaults():
        game_state["keybindings"].clear()
        game_state["keybindings"].update(DEFAULT_KEYBINDINGS)
        save_keybindings(game_state["keybindings"])
        placeholder_dropdown.selected_index = 0
        game_state["dropdown_option"] = 0
        save_dropdown_option(0)
        state["listening"] = None
        state["warning"] = ""
        placeholder_dropdown.close()
        _refresh_buttons()

    def _go_back():
        state["listening"] = None
        state["warning"] = ""
        placeholder_dropdown.close()
        _refresh_buttons()
        target = game_state.get("options_return_screen", "main_menu")
        ui_manager.set_screen(target)

    reset_btn = Button(
        text="Reset Defaults",
        width=220,
        height=46,
        on_click=_reset_defaults,
        bg_color=(85, 65, 45),
        hover_color=(115, 88, 60),
        press_color=(140, 110, 75),
        text_color=(255, 255, 255),
        font_size=22,
    )
    footer.add(reset_btn)

    back_btn = Button(
        text="Back",
        width=220,
        height=46,
        on_click=_go_back,
        bg_color=btn_bg,
        hover_color=btn_hover,
        press_color=btn_press,
        text_color=(255, 255, 255),
        font_size=22,
    )
    footer.add(back_btn)
    root.add(footer)

    ui_manager.add_screen("options", root)
