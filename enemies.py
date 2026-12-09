import math
import random

import pygame

from bullet import Bullet
from constants import *
from enemy_ai import choose_target
from ui.bar import draw_entity_health_bar

class Enemy(pygame.sprite.Sprite):
    """Walks to its target building and attacks it once in range."""

    _image_cache = {}

    def __init__(self, x, y, enemy_id=1):
        super().__init__()
        self.enemy_id = enemy_id
        self.pos = pygame.Vector2(x, y)  # position in world space
        self.target = None
        self.cooldown_left = 0.0
        self.angle = 90.0
        self.moving = False
        self.walk_distance = 0.0
        self.recoil_timer = 0.0

        data = ENEMIES_DATA[enemy_id]
        self.name = data["name"]
        self.radius = data["radius"]
        self.health = data["health"]
        self.max_health = self.health
        self.hp_bar_timer = 0.0
        self.damage = data["damage"]
        self.speed = data["speed"]
        self.attack_range = data["attack_range"]
        self.aggro_range = data["aggro_range"]
        self.attack_cooldown = data["attack_cooldown"]
        self.gold_reward = data["gold_reward"]
        self.bullet_speed = data["bullet_speed"]
        self.bullet_img = self._load_image(data["bullet_img"])

        self.model_scale = data["scale"]
        self.weapon_offset = data["weapon_offset"]
        self.leg_swing = data["leg_swing"]
        self.stride = data["stride"]
        self.parts = {part: self._load_image(path) for part, path in data["images"].items()}
        if self.parts["cell"] is not None:
            # tinted copy, the cached image stays white
            self.parts["cell"] = self.parts["cell"].copy()
            self.parts["cell"].fill(ENEMY_CELL_COLOR, special_flags=pygame.BLEND_RGB_MULT)

        self.rect = pygame.Rect(0, 0, self.radius * 2, self.radius * 2)
        self.rect.center = (round(x), round(y))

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
        self.hp_bar_timer = HEALTH_BAR_DURATION
        if self.health <= 0:
            self.kill()

    def update(self, dt, bullets, buildings, crystal):
        self.hp_bar_timer = max(0.0, self.hp_bar_timer - dt)
        self.cooldown_left = max(0.0, self.cooldown_left - dt)
        self.recoil_timer = max(0.0, self.recoil_timer - dt)
        self.moving = False
        self.target = choose_target(self, buildings, crystal)
        if self.target is None or not self.target.alive():
            return

        self.face_target()
        distance_left = self.target.distance_to(self.pos) - self.radius - self.attack_range
        if distance_left > RANGE_TOLERANCE:
            self.move_to_target(min(self.speed * dt, distance_left))
        elif self.cooldown_left == 0:
            self.attack(bullets)
            self.cooldown_left = self.attack_cooldown
            self.recoil_timer = ENEMY_RECOIL_TIME

    def face_target(self):
        direction = pygame.Vector2(self.target.rect.center) - self.pos
        self.angle = -math.degrees(math.atan2(direction.y, direction.x))

    def move_to_target(self, step):
        direction = pygame.Vector2(self.target.rect.center) - self.pos
        self.pos += direction.normalize() * step
        self.rect.center = (round(self.pos.x), round(self.pos.y))
        self.moving = True
        self.walk_distance += step

    # melee by default, ranged enemies override this
    def attack(self, bullets):
        self.target.take_damage(self.damage)

    # forward shift of the left leg, the right one mirrors it
    def leg_offset(self):
        if not self.moving:
            return 0.0
        return math.sin(self.walk_distance / self.stride * math.tau) * self.leg_swing

    # layers the model facing up
    def compose_frame(self):
        frame = pygame.Surface((ENEMY_CANVAS_SIZE, ENEMY_CANVAS_SIZE), pygame.SRCALPHA)
        center = ENEMY_CANVAS_SIZE // 2

        def blit(image, dx=0, dy=0):
            frame.blit(image, image.get_rect(center=(center + dx, center + dy)))

        def blit_pair(image, dx, right_dy, left_dy):
            blit(image, dx, right_dy)
            blit(pygame.transform.flip(image, True, False), -dx, left_dy)

        swing = self.leg_offset()
        blit_pair(self.parts["leg"], 0, swing, -swing)
        blit(self.parts["base"])

        recoil = ENEMY_RECOIL * self.recoil_timer / ENEMY_RECOIL_TIME
        blit_pair(self.parts["weapon"], self.weapon_offset, recoil, recoil)

        blit(self.parts["body"])
        if self.parts["cell"] is not None:
            blit(self.parts["cell"])
        return frame

    # enemies draw themselves
    def draw(self, screen, camera):
        size = max(1, round(ENEMY_CANVAS_SIZE * self.model_scale * camera.zoom))
        scaled = pygame.transform.scale(self.compose_frame(), (size, size))
        rotated = pygame.transform.rotate(scaled, self.angle + SPRITE_ANGLE_OFFSET)
        center = camera.world_to_screen(self.pos.x, self.pos.y)
        screen.blit(rotated, rotated.get_rect(center=(round(center[0]), round(center[1]))))

        if self.hp_bar_timer > 0.0:
            world_rect = pygame.Rect(
                self.pos.x - self.radius,
                self.pos.y - self.radius,
                self.radius * 2,
                self.radius * 2,
            )
            screen_rect = camera.world_rect_to_screen(world_rect)
            draw_entity_health_bar(
                screen,
                screen_rect,
                self.health,
                self.max_health,
                self.hp_bar_timer,
                camera.zoom,
                fill_color=(220, 60, 60),
            )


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


# random point on the edge of the box
def random_edge_position(box):
    side = random.choice("NSWE")
    if side == "N":
        return random.uniform(box.left, box.right), box.top
    if side == "S":
        return random.uniform(box.left, box.right), box.bottom
    if side == "W":
        return box.left, random.uniform(box.top, box.bottom)
    return box.right, random.uniform(box.top, box.bottom)
