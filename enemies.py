import random

import pygame

from bullet import Bullet
from constants import *

class Enemy(pygame.sprite.Sprite):
    """Walks to its target building and attacks it once in range."""

    _image_cache = {}

    def __init__(self, x, y, enemy_id=1):
        super().__init__()
        self.enemy_id = enemy_id
        self.pos = pygame.Vector2(x, y)  # position in world space
        self.target = None
        self.cooldown_left = 0.0

        data = ENEMIES_DATA[enemy_id]
        self.name = data["name"]
        self.color = data["color"]
        self.radius = data["radius"]
        self.health = data["health"]
        self.damage = data["damage"]
        self.speed = data["speed"]
        self.attack_range = data["attack_range"]
        self.attack_cooldown = data["attack_cooldown"]
        self.gold_reward = data["gold_reward"]
        self.bullet_speed = data["bullet_speed"]
        self.bullet_img = self._load_image(data["bullet_img"])

        # placeholder graphics
        size = self.radius * 2
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.circle(self.image, self.color, (self.radius, self.radius), self.radius)
        self.rect = self.image.get_rect(center=(round(x), round(y)))

    @classmethod
    def _load_image(cls, path):
        if path is None:
            return None
        if path not in cls._image_cache:
            cls._image_cache[path] = pygame.image.load(path).convert_alpha()
        return cls._image_cache[path]

    def set_target(self, building):
        self.target = building

    def distance_to(self, pos):
        return self.pos.distance_to(pos)

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.kill()

    def update(self, dt, bullets):
        self.cooldown_left = max(0.0, self.cooldown_left - dt)
        if self.target is None or not self.target.alive():
            return

        distance_left = self.target.distance_to(self.pos) - self.radius - self.attack_range
        if distance_left > RANGE_TOLERANCE:
            self.move_to_target(min(self.speed * dt, distance_left))
        elif self.cooldown_left == 0:
            self.attack(bullets)
            self.cooldown_left = self.attack_cooldown

    def move_to_target(self, step):
        direction = pygame.Vector2(self.target.rect.center) - self.pos
        self.pos += direction.normalize() * step
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    # melee by default, ranged enemies override this
    def attack(self, bullets):
        self.target.take_damage(self.damage)

    # enemies draw themselves
    def draw(self, screen, camera):
        screen_rect = camera.world_rect_to_screen(self.rect)
        screen.blit(pygame.transform.scale(self.image, screen_rect.size), screen_rect)


class WarriorEnemy(Enemy):
    ID = 1

    def __init__(self, x, y):
        super().__init__(x, y, enemy_id=self.ID)


class TankEnemy(Enemy):
    ID = 2

    def __init__(self, x, y):
        super().__init__(x, y, enemy_id=self.ID)


class ArcherEnemy(Enemy):
    ID = 3

    def __init__(self, x, y):
        super().__init__(x, y, enemy_id=self.ID)

    def attack(self, bullets):
        bullet = Bullet(
            pos=self.pos,
            target=self.target,
            damage=self.damage,
            speed=self.bullet_speed,
            image=self.bullet_img,
        )
        bullets.add(bullet)


# random point on the border of the world
def random_edge_position():
    side = random.choice("NSWE")
    if side == "N":
        return random.uniform(0, WORLD_WIDTH), 0
    if side == "S":
        return random.uniform(0, WORLD_WIDTH), WORLD_HEIGHT
    if side == "W":
        return 0, random.uniform(0, WORLD_HEIGHT)
    return WORLD_WIDTH, random.uniform(0, WORLD_HEIGHT)
