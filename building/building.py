import os
import pygame
from constants import *
from ui.bar import draw_entity_health_bar


class Building(pygame.sprite.Sprite):
    def __init__(self, world_x, world_y):
        super().__init__()
        self.health = 100
        self.max_health = self.health
        self.hp_bar_timer = 0.0
        self.show_health_bar = True

        self.world_x, self.world_y = world_x, world_y
        self.x, self.y = self.world_x * TILE_SIZE, self.world_y * TILE_SIZE
        self.rect = pygame.Rect(self.x, self.y, TILE_SIZE, TILE_SIZE)
        self.size = None

        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        self.image.fill((255, 0, 0, 150))

    def update(self, dt, enemies=None, bullets=None):
        if self.hp_bar_timer > 0.0:
            self.hp_bar_timer = max(0.0, self.hp_bar_timer - dt)
        if self.health <= 0:
            self.kill()

    def draw_health_bar(self, screen, camera):
        if not self.show_health_bar or self.hp_bar_timer <= 0.0:
            return
        screen_rect = camera.world_rect_to_screen(self.rect)
        draw_entity_health_bar(
            screen,
            screen_rect,
            self.health,
            self.max_health,
            self.hp_bar_timer,
            camera.zoom,
            fill_color=(65, 205, 90),
        )

    def draw(self, screen, camera):
        pygame.draw.rect(screen, "red", camera.world_rect_to_screen(self.rect))
        self.draw_health_bar(screen, camera)

    def draw_preview(self, screen, camera, can_place=True):
        color = (0, 0, 255, 120) if can_place else (255, 0, 0, 120)
        pygame.draw.rect(screen, color, camera.world_rect_to_screen(self.rect))

    def change_location(self, x, y):
        self.x = x
        self.y = y
        self.world_x = x // TILE_SIZE
        self.world_y = y // TILE_SIZE
        self.rect.topleft = (self.x, self.y)

    def get_rect(self):
        return self.rect

    def take_damage(self, amount):
        self.health -= amount
        if self.show_health_bar:
            self.hp_bar_timer = HEALTH_BAR_DURATION

    # distance from a world point to the nearest edge of the building (0 if inside)
    def distance_to(self, point):
        closest = (
            max(self.rect.left, min(point.x, self.rect.right)),
            max(self.rect.top, min(point.y, self.rect.bottom)),
        )
        return point.distance_to(closest)


class Crystal(Building):
    _image = None

    def __init__(self, world_x, world_y):
        super().__init__(world_x, world_y)
        self.health = CRYSTAL_HEALTH
        self.max_health = CRYSTAL_HEALTH
        self.show_health_bar = False  # Already displayed on the HUD
        self.building_size = 2
        self.x, self.y = self.world_x * TILE_SIZE, self.world_y * TILE_SIZE
        self.rect = pygame.Rect(self.x, self.y, TILE_SIZE * self.building_size, TILE_SIZE * self.building_size)
        if Crystal._image is None:
            Crystal._image = pygame.image.load(CRYSTAL_IMAGE).convert_alpha()

    def draw(self, screen, camera):
        screen_rect = camera.world_rect_to_screen(self.rect)
        scaled_img = pygame.transform.scale(Crystal._image, screen_rect.size)
        screen.blit(scaled_img, screen_rect)


class Wall(Building):
    _image_cache = {}

    def __init__(self, world_x, world_y, wall_id=4):
        super().__init__(world_x, world_y)
        self.wall_id = wall_id
        data = WALLS_DATA[wall_id]
        self.name = data["name"]
        self.health = data["health"]
        self.max_health = self.health
        self.cost = data["cost"]
        self.sprite = self.load_icon(data["img"], wall_id)

    @classmethod
    def load_icon(cls, path, wall_id=4):
        key = (path, wall_id)
        if key not in cls._image_cache:
            if path and os.path.exists(path):
                cls._image_cache[key] = pygame.image.load(path).convert_alpha()
            else:
                # Fallback simple tile sprite if PNG hasn't been created yet
                surf = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                base_col = (196, 118, 68) if wall_id == 4 else (92, 178, 152)
                border_col = (128, 72, 38) if wall_id == 4 else (52, 112, 95)
                surf.fill(base_col)
                pygame.draw.rect(surf, border_col, (0, 0, TILE_SIZE, TILE_SIZE), 3)
                cls._image_cache[key] = surf
        return cls._image_cache[key]

    def draw_preview(self, screen, camera, can_place=True):
        screen_rect = camera.world_rect_to_screen(self.rect)
        preview = pygame.transform.scale(self.sprite, screen_rect.size)
        if not can_place:
            preview.fill((255, 70, 70, 160), special_flags=pygame.BLEND_RGBA_MULT)
        else:
            preview.set_alpha(150)
        screen.blit(preview, screen_rect)

    def draw(self, screen, camera):
        screen_rect = camera.world_rect_to_screen(self.rect)
        scaled = pygame.transform.scale(self.sprite, screen_rect.size)
        screen.blit(scaled, screen_rect)
        self.draw_health_bar(screen, camera)


class CopperWall(Wall):
    ID = 4

    def __init__(self, world_x, world_y):
        super().__init__(world_x, world_y, wall_id=self.ID)


class BerylliumWall(Wall):
    ID = 5

    def __init__(self, world_x, world_y):
        super().__init__(world_x, world_y, wall_id=self.ID)