"""Dropdown selector UI element."""

import pygame

from .ui_element import UIElement


class Dropdown(UIElement):
    """Clickable dropdown box with selectable options."""

    def __init__(
        self,
        options,
        selected_index=0,
        width=200,
        height=40,
        on_change=None,
        bg_color=(50, 50, 80),
        hover_color=(70, 70, 110),
        option_bg=(34, 34, 56),
        option_hover=(65, 65, 105),
        selected_color=(55, 75, 120),
        border_color=(90, 90, 140),
        text_color=(255, 255, 255),
        font_size=20,
        border_width=2,
    ):
        super().__init__(width=width, height=height)
        self.options = list(options)
        self.selected_index = (
            max(0, min(selected_index, len(self.options) - 1)) if self.options else -1
        )
        self.on_change = on_change
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.option_bg = option_bg
        self.option_hover = option_hover
        self.selected_color = selected_color
        self.border_color = border_color
        self.text_color = text_color
        self.font_size = font_size
        self.border_width = border_width
        self.is_open = False
        self._hovered_main = False
        self._hovered_option = -1
        self._font = pygame.font.Font(None, font_size)

    @property
    def selected_value(self):
        """Return the currently selected option text, or empty string if none."""
        if 0 <= self.selected_index < len(self.options):
            return self.options[self.selected_index]
        return ""

    def close(self):
        """Close the dropdown list and reset option hover state."""
        self.is_open = False
        self._hovered_option = -1

    def handle_event(self, event):
        """Handle mouse hover, toggle, and option selection."""
        if not self.visible:
            return False

        rect = self.get_rect()
        if event.type == pygame.MOUSEMOTION:
            self._hovered_main = rect.collidepoint(event.pos)
            self._hovered_option = -1
            if self.is_open:
                for i in range(len(self.options)):
                    opt_rect = pygame.Rect(rect.x, rect.bottom + i * self.height, rect.width, self.height)
                    if opt_rect.collidepoint(event.pos):
                        self._hovered_option = i
                        break
            return False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if rect.collidepoint(event.pos):
                self.is_open = not self.is_open
                self._hovered_option = -1
                return True

            if self.is_open:
                for i, value in enumerate(self.options):
                    opt_rect = pygame.Rect(rect.x, rect.bottom + i * self.height, rect.width, self.height)
                    if opt_rect.collidepoint(event.pos):
                        self.selected_index = i
                        self.close()
                        if self.on_change:
                            self.on_change(i, value)
                        return True
                self.close()
                return True

        return False

    def draw(self, screen):
        """Draw the main dropdown box."""
        if not self.visible:
            return
        rect = self.get_rect()
        color = self.hover_color if (self._hovered_main or self.is_open) else self.bg_color
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, self.border_color, rect, self.border_width)

        label_surf = self._font.render(self.selected_value, True, self.text_color)
        label_rect = label_surf.get_rect(midleft=(rect.x + 12, rect.centery))
        screen.blit(label_surf, label_rect)

        # Draw arrow indicator on the right
        cx = rect.right - 18
        cy = rect.centery
        if self.is_open:
            points = [(cx - 5, cy + 3), (cx + 5, cy + 3), (cx, cy - 4)]
        else:
            points = [(cx - 5, cy - 3), (cx + 5, cy - 3), (cx, cy + 4)]
        pygame.draw.polygon(screen, self.text_color, points)

    def draw_list(self, screen):
        """Draw the expanded option list (call after sibling elements for top z-order)."""
        if not self.visible or not self.is_open:
            return
        rect = self.get_rect()
        for i, value in enumerate(self.options):
            opt_rect = pygame.Rect(rect.x, rect.bottom + i * self.height, rect.width, self.height)
            if i == self._hovered_option:
                bg = self.option_hover
            elif i == self.selected_index:
                bg = self.selected_color
            else:
                bg = self.option_bg
            pygame.draw.rect(screen, bg, opt_rect)
            pygame.draw.rect(screen, self.border_color, opt_rect, 1)

            opt_surf = self._font.render(value, True, self.text_color)
            opt_rect_text = opt_surf.get_rect(midleft=(opt_rect.x + 12, opt_rect.centery))
            screen.blit(opt_surf, opt_rect_text)
