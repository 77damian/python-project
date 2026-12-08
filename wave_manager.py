from itertools import count

from constants import ENDLESS
from enemies import WarriorEnemy, TankEnemy, ArcherEnemy, random_edge_position


# never ending waves, denser every time
def endless_waves():
    multipliers = ENDLESS["multipliers"]
    for number in count():
        growth = multipliers["count"] ** number
        interval = ENDLESS["spawn_interval"] * multipliers["spawn_interval"] ** number
        yield {
            "delay": ENDLESS["delay"],
            "spawn_interval": max(ENDLESS["min_spawn_interval"], interval),
            "enemies": {enemy_id: round(base * growth) for enemy_id, base in ENDLESS["enemies"].items()},
        }


class WaveManager:
    """Spawns enemy waves one after another."""

    ENEMY_TYPES = {
        1: WarriorEnemy,
        2: TankEnemy,
        3: ArcherEnemy,
    }

    def __init__(self, game_state, spawn_box, waves):
        self.game_state = game_state
        self.spawn_box = spawn_box
        self.waves = iter(waves)
        self.finished = False
        self.game_state["wave"] = 0
        self.start_wave(next(self.waves))

    def start_wave(self, wave):
        self.queue = [enemy_id for enemy_id, amount in wave["enemies"].items() for _ in range(amount)]
        self.spawn_interval = wave["spawn_interval"]
        self.timer = wave["delay"]
        self.game_state["wave"] += 1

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
            wave = next(self.waves, None)
            if wave is None:
                self.finished = True
            else:
                self.start_wave(wave)
