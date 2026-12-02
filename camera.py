import pygame

from constants import *

class Camera:
    def __init__(self):
        self.screen_width, self.screen_height = SCREEN_WIDTH, SCREEN_HEIGHT
        self.min_zoom, self.max_zoom = 0.75, 2.0
        self.load_map(0, 0)  # real size is set on level load

    # box covers the whole map, camera starts in its center
    def load_map(self, cols, rows):
        self.box = pygame.Rect(0, 0, cols * TILE_SIZE, rows * TILE_SIZE)
        self.zoom = 1.0
        self.x, self.y = self.box.center

    def clamp(self):
        view_height, view_width = self.screen_height / self.zoom, self.screen_width / self.zoom

        if view_width >= self.box.width:
            self.x = self.box.centerx
        else:
            self.x = max(self.box.left + view_width / 2, min(self.box.right - view_width / 2, self.x))

        if view_height >= self.box.height:
            self.y = self.box.centery
        else:
            self.y = max(self.box.top + view_height / 2, min(self.box.bottom - view_height / 2, self.y))


    def set_zoom(self, zoom):
        self.zoom = max(self.min_zoom, min(self.max_zoom, zoom))
        self.clamp()

    def zoom_by(self, amount):
        self.set_zoom(self.zoom + amount)

    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        self.clamp()


    def world_to_screen(self, x, y):
        screen_x = (x - self.x) * self.zoom + self.screen_width / 2
        screen_y = (y - self.y) * self.zoom + self.screen_height / 2

        return screen_x, screen_y

    def world_rect_to_screen(self, rect):
        """
        Convert a world-space Rect to a screen-space Rect.
        """
        x, y = self.world_to_screen(rect.x, rect.y)

        return pygame.Rect(
            x,
            y,
            rect.width * self.zoom,
            rect.height * self.zoom
        )

    def screen_to_world(self, screen_x, screen_y):
        world_x = self.x + (screen_x - SCREEN_WIDTH / 2) / self.zoom
        world_y = self.y + (screen_y - SCREEN_HEIGHT / 2) / self.zoom
        return world_x, world_y






