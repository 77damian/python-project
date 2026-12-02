from constants import WAVES
from enemies import WarriorEnemy, TankEnemy, ArcherEnemy, random_edge_position


class WaveManager:
    """Spawns enemy waves one after another."""

    ENEMY_TYPES = {
        1: WarriorEnemy,
        2: TankEnemy,
        3: ArcherEnemy,
    }

    def __init__(self, game_state, spawn_box):
        self.game_state = game_state
        self.spawn_box = spawn_box
        self.finished = False
        self.start_wave(1)

    def start_wave(self, number):
        wave = WAVES[number]
        self.queue = [enemy_id for enemy_id, count in wave["enemies"].items() for _ in range(count)]
        self.spawn_interval = wave["spawn_interval"]
        self.timer = wave["delay"]
        self.game_state["wave"] = number

    # on the edge of the box, heading for the target building
    def spawn_enemy(self, enemy_id, target):
        enemy = self.ENEMY_TYPES[enemy_id](*random_edge_position(self.spawn_box))
        enemy.set_target(target)
        return enemy

    def update(self, dt, enemies, target):
        if self.queue:
            self.timer -= dt
            if self.timer <= 0:
                enemies.add(self.spawn_enemy(self.queue.pop(0), target))
                self.timer = self.spawn_interval
        elif not enemies:
            if self.game_state["wave"] < len(WAVES):
                self.start_wave(self.game_state["wave"] + 1)
            else:
                self.finished = True
