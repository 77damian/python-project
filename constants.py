
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

CAMERA_SPEED = 500
ZOOM_SPEED = 0.25

TERRAIN_COLORS = {"W": "cyan", "G": "green"}

TILE_SIZE = 32
tile_size = TILE_SIZE

CRYSTAL_TOKEN = "C"
CRYSTAL_HEALTH = 1000

# world px; enemy counts as "in range" when it is this close to its attack range
RANGE_TOLERANCE = 0.5

SPRITE_ANGLE_OFFSET = -90

HEALTH_BAR_DURATION = 3.0
HEALTH_BAR_FADE_TIME = 0.5

TILESET_PATH = "assets/TileSet_V2.png"
CRYSTAL_IMAGE = "assets/crystal/Blue_crystal1.png"

WALL_IMAGES = {
    "copper": "assets/walls/copper-wall.png",
    "beryllium": "assets/walls/beryllium-wall.png",
}

TOWER_BASE_IMAGES = {
    1: "assets/towers/base/towerBaseLvl1.png",
    2: "assets/towers/base/towerBaseLvl2.png",
    3: "assets/towers/base/towerBaseLvl3.png",
    4: "assets/towers/base/towerBaseLvl4.png",
}

TOWER_HEAD_IMAGES = {
    "default": "assets/towers/head/towerHeadDefault.png",
    "area": "assets/towers/head/towerHeadArea.png",
    "long": "assets/towers/head/towerHeadLong.png",
}

BULLET_FIRE_IMAGES = {
    "default_small": "assets/bulletFire/bulletFireDefaultSmall.png",
    "default_big": "assets/bulletFire/bulletFireDefaultBig.png",
    "long": "assets/bulletFire/bulletFireLong.png",
}

# Ścieżki do grafik pocisków
BULLET_IMAGES = {
    "default": "assets/bullets/bulletDefault.png",
    "rocket_small": "assets/bullets/bulletRocketRangeSmall.png",
    "rocket_big": "assets/bullets/bulletRocketRangeBig.png",
}

TOWERS_DATA = {
    1: {
        "name": "BaseTower",
        "head": "default",
        "head_img": TOWER_HEAD_IMAGES["default"],
        "bullet_img": BULLET_IMAGES["default"],
        "fire_img": BULLET_FIRE_IMAGES["default_small"],
        "damage": 10,
        "range": 180,
        "fire_rate": 1.2,
        "splash_radius": 0,
        "bullet_speed": 350,
        "turn_speed": 240,
        "aim_tolerance": 12,
        "barrel_length": 14,
        "cost": 50,
    },

    3: {
            "name": "AreaTower",
            "head": "area",
            "head_img": TOWER_HEAD_IMAGES["area"],
            "bullet_img": BULLET_IMAGES["rocket_big"],
            "fire_img": BULLET_FIRE_IMAGES["default_big"],
            "damage": 50,
            "range": 300,
            "fire_rate": 0.5,
            "bullet_speed": 600,
            "splash_radius": 64,
            "turn_speed": 120,
            "aim_tolerance": 12,
            "barrel_length": 14,
            "cost": 150,
        },

    2: {
            "name": "LongTower",
            "head": "long",
            "head_img": TOWER_HEAD_IMAGES["long"],
            "bullet_img": BULLET_IMAGES["default"],
            "fire_img": BULLET_FIRE_IMAGES["long"],
            "damage": 50,
            "range": 300,
            "fire_rate": 0.5,
            "splash_radius": 0,
            "bullet_speed": 600,
            "turn_speed": 120,
            "aim_tolerance": 12,
            "barrel_length": 14,
            "cost": 100,
        },
}

WALLS_DATA = {
    4: {
        "name": "Copper",
        "img": WALL_IMAGES["copper"],
        "health": 250,
        "cost": 15,
    },
    5: {
        "name": "Beryllium",
        "img": WALL_IMAGES["beryllium"],
        "health": 600,
        "cost": 35,
    },
}

# unit model values are in sprite px
ENEMY_CANVAS_SIZE = 144
ENEMY_RECOIL = 5
ENEMY_RECOIL_TIME = 0.15  # seconds
ENEMY_CELL_COLOR = (242, 85, 85)

ENEMY_IMAGES = {
    "dagger": {
        "leg": "assets/units/dagger-leg.png",
        "base": "assets/units/dagger-base.png",
        "body": "assets/units/dagger.png",
        "weapon": "assets/units/weapons/large-weapon.png",
        "cell": None,
    },
    "fortress": {
        "leg": "assets/units/fortress-leg.png",
        "base": "assets/units/fortress-base.png",
        "body": "assets/units/fortress.png",
        "weapon": "assets/units/weapons/artillery.png",
        "cell": "assets/units/fortress-cell.png",
    },
    "nova": {
        "leg": "assets/units/nova-leg.png",
        "base": "assets/units/nova-base.png",
        "body": "assets/units/nova.png",
        "weapon": "assets/units/weapons/heal-weapon.png",
        "cell": "assets/units/nova-cell.png",
    },
}

# distances in world px, speeds in px/s, cooldown in seconds
# scale: world px per sprite px, stride: distance of one step cycle
ENEMIES_DATA = {
    1: {
        "name": "WarriorEnemy",
        "radius": 12,
        "health": 100,
        "damage": 10,
        "speed": 60,
        "attack_range": 4,
        "aggro_range": 300,
        "attack_cooldown": 1.0,
        "gold_reward": 10,
        "bullet_speed": 0,
        "bullet_img": None,
        "images": ENEMY_IMAGES["dagger"],
        "scale": 0.75,
        "weapon_offset": 16,
        "leg_swing": 7,
        "stride": 24,
    },
    2: {
        "name": "TankEnemy",
        "radius": 24,
        "health": 200,
        "damage": 40,
        "speed": 30,
        "attack_range": 4,
        "aggro_range": 300,
        "attack_cooldown": 2.0,
        "gold_reward": 25,
        "bullet_speed": 0,
        "bullet_img": None,
        "images": ENEMY_IMAGES["fortress"],
        "scale": 0.7,
        "weapon_offset": 36,
        "leg_swing": 9,
        "stride": 36,
    },
    3: {
        "name": "ArcherEnemy",
        "radius": 10,
        "health": 80,
        "damage": 6,
        "speed": 70,
        "attack_range": 180,
        "aggro_range": 300,
        "attack_cooldown": 1.5,
        "gold_reward": 15,
        "bullet_speed": 300,
        "bullet_img": BULLET_IMAGES["default"],
        "images": ENEMY_IMAGES["nova"],
        "scale": 0.65,
        "weapon_offset": 18,
        "leg_swing": 7,
        "stride": 24,
    },
}

# delay and spawn_interval in seconds
# enemies: {enemy id: count}, spawned in listed order
# level number matches assets/maps/level{number}.txt
LEVELS = {
    1: {
        "gold": 300,
        "waves": {
            1: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 3}},
            2: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 6}},
            3: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 8, 2: 1}},
        },
    },
    2: {
        "gold": 250,
        "waves": {
            1: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 5}},
            2: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 8, 3: 2}},
            3: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 10, 3: 3, 2: 2}},
            4: {"delay": 10.0, "spawn_interval": 1.2, "enemies": {1: 12, 3: 5, 2: 3}},
            5: {"delay": 10.0, "spawn_interval": 1.2, "enemies": {1: 14, 3: 6, 2: 4}},
        },
    },
    3: {
        "gold": 200,
        "waves": {
            1: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 5}},
            2: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 8, 3: 3}},
            3: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 8, 3: 3, 2: 2}},
            4: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 10, 3: 5, 2: 2}},
            5: {"delay": 10.0, "spawn_interval": 1.5, "enemies": {1: 10, 3: 5, 2: 3}},
            6: {"delay": 10.0, "spawn_interval": 1.2, "enemies": {1: 12, 3: 6, 2: 4}},
            7: {"delay": 10.0, "spawn_interval": 1.2, "enemies": {1: 14, 3: 8, 2: 5}},
        },
    },
}

# setup for the infinite level, multipliers apply per wave
ENDLESS = {
    "level": 3,
    "gold": 300,
    "delay": 8.0,
    "spawn_interval": 1.5,
    "min_spawn_interval": 0.15,
    "enemies": {1: 4, 3: 1, 2: 1},
    "multipliers": {"count": 1.15, "spawn_interval": 0.92},
}


# ______________________________________________------------------------------------------------
# TILE_ATLAS = {
#     'grass_default_1': (0 * tile_size, 6 * tile_size, tile_size, tile_size),
#     'grass_default_2': (1 * tile_size, 6 * tile_size, tile_size, tile_size),
#     'grass_default_3': (2 * tile_size, 6 * tile_size, tile_size, tile_size),
#     'grass_default_4': (3 * tile_size, 6 * tile_size, tile_size, tile_size),
#
#     'water_default': (0 * tile_size, 13 * tile_size, tile_size, tile_size),
#
#     'water_grass_16': (1 * tile_size, 7 * tile_size, tile_size, tile_size), #NW
#     'water_grass_32': (2 * tile_size, 7 * tile_size, tile_size, tile_size), #NE
#     'water_grass_48': (3 * tile_size, 7 * tile_size, tile_size, tile_size), #NW, NE
#     'water_grass_128': (4 * tile_size, 7 * tile_size, tile_size, tile_size), #SE
#     'water_grass_144': (5 * tile_size, 7 * tile_size, tile_size, tile_size), #nw, se
#     'water_grass_160': (6 * tile_size, 7 * tile_size, tile_size, tile_size), #ne, se
#     'water_grass_176': (7 * tile_size, 7 * tile_size, tile_size, tile_size), #ne, se, nw
#     'water_grass_64': (0 * tile_size, 8 * tile_size, tile_size, tile_size), #WS
#     'water_grass_80': (1 * tile_size, 8 * tile_size, tile_size, tile_size), #NW WS
#     'water_grass_96': (2 * tile_size, 8 * tile_size, tile_size, tile_size), #NE WS
#     'water_grass_112': (3 * tile_size, 8 * tile_size, tile_size, tile_size), #NW, NE, WS
#     'water_grass_192': (4 * tile_size, 8 * tile_size, tile_size, tile_size), #SE WS
#     'water_grass_208': (5 * tile_size, 8 * tile_size, tile_size, tile_size), #nw, se, WS
#     'water_grass_224': (6 * tile_size, 8 * tile_size, tile_size, tile_size), #ne, se, WS
#     'water_grass_240': (7 * tile_size, 8 * tile_size, tile_size, tile_size), #ne, se, nw, NE
#     'water_grass_84': (0 * tile_size, 9 * tile_size, tile_size, tile_size), #W
#     'water_grass_116': (1 * tile_size, 9 * tile_size, tile_size, tile_size), #W NE
#     'water_grass_212': (2 * tile_size, 9 * tile_size, tile_size, tile_size), #W SE
#     'water_grass_244': (3 * tile_size, 9 * tile_size, tile_size, tile_size), #W NE SE
#     'water_grass_49': (4 * tile_size, 9 * tile_size, tile_size, tile_size), #N
#     'water_grass_177': (5 * tile_size, 9 * tile_size, tile_size, tile_size), #N SE
#     'water_grass_113': (6 * tile_size, 9 * tile_size, tile_size, tile_size), #N WS
#     'water_grass_241': (7 * tile_size, 9 * tile_size, tile_size, tile_size), #N WS SE
#     'water_grass_168': (0 * tile_size, 10 * tile_size, tile_size, tile_size), #E
#     'water_grass_232': (1 * tile_size, 10 * tile_size, tile_size, tile_size), #E WS
#     'water_grass_184': (2 * tile_size, 10 * tile_size, tile_size, tile_size), #E NW
#     'water_grass_248': (3 * tile_size, 10 * tile_size, tile_size, tile_size), #E WS NW
#     'water_grass_194': (4 * tile_size, 10 * tile_size, tile_size, tile_size), #S
#     'water_grass_210': (5 * tile_size, 10 * tile_size, tile_size, tile_size), #S NW
#     'water_grass_226': (6 * tile_size, 10 * tile_size, tile_size, tile_size), #S NE
#     'water_grass_242': (7 * tile_size, 10 * tile_size, tile_size, tile_size), #S WN SE
#     'water_grass_252': (0 * tile_size, 11 * tile_size, tile_size, tile_size), #W E
#     'water_grass_243': (1 * tile_size, 11 * tile_size, tile_size, tile_size), #N S
#     'water_grass_117': (2 * tile_size, 11 * tile_size, tile_size, tile_size), #W N
#     'water_grass_245': (3 * tile_size, 11 * tile_size, tile_size, tile_size), #W N SE
#     'water_grass_185': (4 * tile_size, 11 * tile_size, tile_size, tile_size), #N E
#     'water_grass_249': (5 * tile_size, 11 * tile_size, tile_size, tile_size), #N E WS
#     'water_grass_234': (6 * tile_size, 11 * tile_size, tile_size, tile_size), #S E
#     'water_grass_250': (7 * tile_size, 11 * tile_size, tile_size, tile_size), #S E NW
#     'water_grass_214': (0 * tile_size, 12 * tile_size, tile_size, tile_size), #W S
#     'water_grass_246': (1 * tile_size, 12 * tile_size, tile_size, tile_size), #W S NE
#     'water_grass_253': (2 * tile_size, 12 * tile_size, tile_size, tile_size), #W N E
#     'water_grass_247': (3 * tile_size, 12 * tile_size, tile_size, tile_size), #N W S
#     'water_grass_254': (4 * tile_size, 12 * tile_size, tile_size, tile_size), #W S E
#     'water_grass_251': (5 * tile_size, 12 * tile_size, tile_size, tile_size), #N S E
#     'water_grass_5':   (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W
#     'water_grass_1':   (4 * tile_size, 8 * tile_size, tile_size, tile_size), # N
#     'water_grass_9':   (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E
#     'water_grass_4':   (0 * tile_size, 9 * tile_size, tile_size, tile_size), # W
#     'water_grass_8':   (0 * tile_size, 10 * tile_size, tile_size, tile_size), # E
#     'water_grass_6':   (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W
#     'water_grass_2':   (4 * tile_size, 10 * tile_size, tile_size, tile_size), # S
#     'water_grass_10':  (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E
#     'water_grass_13':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E
#     'water_grass_14':  (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E
#     'water_grass_7':   (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W
#     'water_grass_11':  (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E
#     'water_grass_15':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E
#     'water_grass_21':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW
#     'water_grass_41':  (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NE
#     'water_grass_70':  (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, SW
#     'water_grass_138': (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, SE
#     'water_grass_53':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, NE
#     'water_grass_57':  (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW, NE
#     'water_grass_198': (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, SW, SE
#     'water_grass_202': (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, SW, SE
#     'water_grass_87':  (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, SW
#     'water_grass_171': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NE, SE
#     'water_grass_61':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, NE
#     'water_grass_206': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, SW, SE
#     'water_grass_31':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NW
#     'water_grass_47':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NE
#     'water_grass_79':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + SW
#     'water_grass_143': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + SE
#     'water_grass_63':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NW, NE
#     'water_grass_207': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + SW, SE
#     'water_grass_95':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NW, SW
#     'water_grass_175': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NE, SE
#     'water_grass_159': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NW, SE
#     'water_grass_111': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NE, SW
#     'water_grass_127': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NW, NE, SW
#     'water_grass_191': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NW, NE, SE
#     'water_grass_223': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NW, SW, SE
#     'water_grass_239': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + NE, SW, SE
#     'water_grass_255': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # 4-cardinal + 4-corner
#     'water_grass_85':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, SW
#     'water_grass_169': (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NE, SE
#     'water_grass_86':  (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW, SW
#     'water_grass_170': (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NE, SE
#     'water_grass_37':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NE
#     'water_grass_25':  (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW
#     'water_grass_134': (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, SE
#     'water_grass_74':  (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, SW
#     'water_grass_151': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, SE
#     'water_grass_103': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NE, SW
#     'water_grass_155': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW, SE
#     'water_grass_107': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NE, SW
#     'water_grass_93':  (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, SW
#     'water_grass_173': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NE, SE
#     'water_grass_94':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW, SW
#     'water_grass_174': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NE, SE
#     'water_grass_68': (0 * tile_size, 9 * tile_size, tile_size, tile_size), # W WS
#     'water_grass_20': (0 * tile_size, 9 * tile_size, tile_size, tile_size), # W WN
#     'water_grass_17': (4 * tile_size, 9 * tile_size, tile_size, tile_size), # N WN
#     'water_grass_33': (4 * tile_size, 9 * tile_size, tile_size, tile_size), # N NE
#     'water_grass_40': (0 * tile_size, 10 * tile_size, tile_size, tile_size), # E NE
#     'water_grass_136': (0 * tile_size, 10 * tile_size, tile_size, tile_size), # E SE
#     'water_grass_66': (4 * tile_size, 10 * tile_size, tile_size, tile_size), # S WS
#     'water_grass_130': (4 * tile_size, 10 * tile_size, tile_size, tile_size), # S SE
#     'water_grass_119': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N W S WN WS NE
#     'water_grass_215': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N W S WN WS SE
#     'water_grass_125': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # W N E WN NE WS
#     'water_grass_189': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # W N E WN NE SE
#     'water_grass_187': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N E S NE SE WN
#     'water_grass_135': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N E S NE SE WS
#     'water_grass_222': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # W S E WS SE WN
#     'water_grass_238': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # W S E WS SE NE
#     'water_grass_133': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # W N SE WS
#     'water_grass_69': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # W N SE
#     'water_grass_213': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # W N WS WN SE
#     'water_grass_261': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # W N WS NE SE
#     'water_grass_105': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # E N WS NE
#     'water_grass_73': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # E N WS
#     'water_grass_233': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # E N WS NE SE
#     'water_grass_121': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # E N WS NE WN
#     'water_grass_26': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S E WN
#     'water_grass_154': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S E WN SE
#     'water_grass_186': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S E WN SE NE
#     'water_grass_218': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S E WN SE WS
#     'water_grass_38': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # W S NE
#     'water_grass_102': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # W S NE WS
#     'water_grass_118': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # W S NE WS WN
#     'water_grass_230': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # W S NE WS SE
# }


# AI GEN xd
TILE_ATLAS = {
    'grass_default_1': (0 * tile_size, 6 * tile_size, tile_size, tile_size),
    'grass_default_2': (1 * tile_size, 6 * tile_size, tile_size, tile_size),
    'grass_default_3': (2 * tile_size, 6 * tile_size, tile_size, tile_size),
    'grass_default_4': (3 * tile_size, 6 * tile_size, tile_size, tile_size),

    'water_default':   (0 * tile_size, 13 * tile_size, tile_size, tile_size),

    'water_grass_0':   (0 * tile_size, 13 * tile_size, tile_size, tile_size), # none (all water)
    'water_grass_1':   (4 * tile_size, 9 * tile_size, tile_size, tile_size),  # N
    'water_grass_2':   (4 * tile_size, 10 * tile_size, tile_size, tile_size), # S
    'water_grass_3':   (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S
    'water_grass_4':   (0 * tile_size, 9 * tile_size, tile_size, tile_size),  # W
    'water_grass_5':   (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W
    'water_grass_6':   (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W
    'water_grass_7':   (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W
    'water_grass_8':   (0 * tile_size, 10 * tile_size, tile_size, tile_size), # E
    'water_grass_9':   (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E
    'water_grass_10':  (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E
    'water_grass_11':  (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E
    'water_grass_12':  (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E
    'water_grass_13':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E
    'water_grass_14':  (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E
    'water_grass_15':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E
    'water_grass_16':  (1 * tile_size, 7 * tile_size, tile_size, tile_size),  # NW
    'water_grass_17':  (4 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NW
    'water_grass_18':  (5 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NW
    'water_grass_19':  (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NW
    'water_grass_20':  (0 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NW
    'water_grass_21':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW
    'water_grass_22':  (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW
    'water_grass_23':  (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW
    'water_grass_24':  (2 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NW
    'water_grass_25':  (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW
    'water_grass_26':  (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NW
    'water_grass_27':  (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW
    'water_grass_28':  (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NW
    'water_grass_29':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW
    'water_grass_30':  (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW
    'water_grass_31':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NW
    'water_grass_32':  (2 * tile_size, 7 * tile_size, tile_size, tile_size),  # NE
    'water_grass_33':  (4 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NE
    'water_grass_34':  (6 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NE
    'water_grass_35':  (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NE
    'water_grass_36':  (1 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NE
    'water_grass_37':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NE
    'water_grass_38':  (1 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NE
    'water_grass_39':  (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NE
    'water_grass_40':  (0 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NE
    'water_grass_41':  (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NE
    'water_grass_42':  (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NE
    'water_grass_43':  (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NE
    'water_grass_44':  (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NE
    'water_grass_45':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NE
    'water_grass_46':  (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NE
    'water_grass_47':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NE
    'water_grass_48':  (3 * tile_size, 7 * tile_size, tile_size, tile_size),  # NW, NE
    'water_grass_49':  (4 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NW, NE
    'water_grass_50':  (7 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NW, NE
    'water_grass_51':  (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NW, NE
    'water_grass_52':  (1 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NW, NE
    'water_grass_53':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, NE
    'water_grass_54':  (1 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW, NE
    'water_grass_55':  (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, NE
    'water_grass_56':  (2 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NW, NE
    'water_grass_57':  (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW, NE
    'water_grass_58':  (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NW, NE
    'water_grass_59':  (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW, NE
    'water_grass_60':  (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NW, NE
    'water_grass_61':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, NE
    'water_grass_62':  (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW, NE
    'water_grass_63':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NW, NE
    'water_grass_64':  (0 * tile_size, 8 * tile_size, tile_size, tile_size),  # SW
    'water_grass_65':  (6 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, SW
    'water_grass_66':  (4 * tile_size, 10 * tile_size, tile_size, tile_size), # S, SW
    'water_grass_67':  (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, SW
    'water_grass_68':  (0 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, SW
    'water_grass_69':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, SW
    'water_grass_70':  (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, SW
    'water_grass_71':  (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, SW
    'water_grass_72':  (1 * tile_size, 10 * tile_size, tile_size, tile_size), # E, SW
    'water_grass_73':  (5 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, SW
    'water_grass_74':  (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, SW
    'water_grass_75':  (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, SW
    'water_grass_76':  (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, SW
    'water_grass_77':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, SW
    'water_grass_78':  (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, SW
    'water_grass_79':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, SW
    'water_grass_80':  (1 * tile_size, 8 * tile_size, tile_size, tile_size),  # NW, SW
    'water_grass_81':  (6 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NW, SW
    'water_grass_82':  (5 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NW, SW
    'water_grass_83':  (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NW, SW
    'water_grass_84':  (0 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NW, SW
    'water_grass_85':  (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, SW
    'water_grass_86':  (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW, SW
    'water_grass_87':  (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, SW
    'water_grass_88':  (3 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NW, SW
    'water_grass_89':  (5 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW, SW
    'water_grass_90':  (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NW, SW
    'water_grass_91':  (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW, SW
    'water_grass_92':  (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NW, SW
    'water_grass_93':  (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, SW
    'water_grass_94':  (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW, SW
    'water_grass_95':  (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NW, SW
    'water_grass_96':  (2 * tile_size, 8 * tile_size, tile_size, tile_size),  # NE, SW
    'water_grass_97':  (6 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NE, SW
    'water_grass_98':  (6 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NE, SW
    'water_grass_99':  (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NE, SW
    'water_grass_100': (1 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NE, SW
    'water_grass_101': (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NE, SW
    'water_grass_102': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NE, SW
    'water_grass_103': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NE, SW
    'water_grass_104': (1 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NE, SW
    'water_grass_105': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NE, SW
    'water_grass_106': (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NE, SW
    'water_grass_107': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NE, SW
    'water_grass_108': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NE, SW
    'water_grass_109': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NE, SW
    'water_grass_110': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NE, SW
    'water_grass_111': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NE, SW
    'water_grass_112': (3 * tile_size, 8 * tile_size, tile_size, tile_size),  # NW, NE, SW
    'water_grass_113': (6 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NW, NE, SW
    'water_grass_114': (7 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NW, NE, SW
    'water_grass_115': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NW, NE, SW
    'water_grass_116': (1 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NW, NE, SW
    'water_grass_117': (2 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, NE, SW
    'water_grass_118': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW, NE, SW
    'water_grass_119': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, NE, SW
    'water_grass_120': (3 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NW, NE, SW
    'water_grass_121': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW, NE, SW
    'water_grass_122': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NW, NE, SW
    'water_grass_123': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW, NE, SW
    'water_grass_124': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NW, NE, SW
    'water_grass_125': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, NE, SW
    'water_grass_126': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW, NE, SW
    'water_grass_127': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NW, NE, SW
    'water_grass_128': (4 * tile_size, 7 * tile_size, tile_size, tile_size),  # SE
    'water_grass_129': (5 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, SE
    'water_grass_130': (4 * tile_size, 10 * tile_size, tile_size, tile_size), # S, SE
    'water_grass_131': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, SE
    'water_grass_132': (2 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, SE
    'water_grass_133': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, SE
    'water_grass_134': (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, SE
    'water_grass_135': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, SE
    'water_grass_136': (0 * tile_size, 10 * tile_size, tile_size, tile_size), # E, SE
    'water_grass_137': (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, SE
    'water_grass_138': (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, SE
    'water_grass_139': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, SE
    'water_grass_140': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, SE
    'water_grass_141': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, SE
    'water_grass_142': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, SE
    'water_grass_143': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, SE
    'water_grass_144': (5 * tile_size, 7 * tile_size, tile_size, tile_size),  # NW, SE
    'water_grass_145': (5 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NW, SE
    'water_grass_146': (5 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NW, SE
    'water_grass_147': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NW, SE
    'water_grass_148': (2 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NW, SE
    'water_grass_149': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, SE
    'water_grass_150': (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW, SE
    'water_grass_151': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, SE
    'water_grass_152': (2 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NW, SE
    'water_grass_153': (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW, SE
    'water_grass_154': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NW, SE
    'water_grass_155': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW, SE
    'water_grass_156': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NW, SE
    'water_grass_157': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, SE
    'water_grass_158': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW, SE
    'water_grass_159': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NW, SE
    'water_grass_160': (6 * tile_size, 7 * tile_size, tile_size, tile_size),  # NE, SE
    'water_grass_161': (5 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NE, SE
    'water_grass_162': (6 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NE, SE
    'water_grass_163': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NE, SE
    'water_grass_164': (3 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NE, SE
    'water_grass_165': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NE, SE
    'water_grass_166': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NE, SE
    'water_grass_167': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NE, SE
    'water_grass_168': (0 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NE, SE
    'water_grass_169': (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NE, SE
    'water_grass_170': (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NE, SE
    'water_grass_171': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NE, SE
    'water_grass_172': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NE, SE
    'water_grass_173': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NE, SE
    'water_grass_174': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NE, SE
    'water_grass_175': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NE, SE
    'water_grass_176': (7 * tile_size, 7 * tile_size, tile_size, tile_size),  # NW, NE, SE
    'water_grass_177': (5 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NW, NE, SE
    'water_grass_178': (7 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NW, NE, SE
    'water_grass_179': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NW, NE, SE
    'water_grass_180': (3 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NW, NE, SE
    'water_grass_181': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, NE, SE
    'water_grass_182': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW, NE, SE
    'water_grass_183': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, NE, SE
    'water_grass_184': (2 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NW, NE, SE
    'water_grass_185': (4 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW, NE, SE
    'water_grass_186': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NW, NE, SE
    'water_grass_187': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW, NE, SE
    'water_grass_188': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NW, NE, SE
    'water_grass_189': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, NE, SE
    'water_grass_190': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW, NE, SE
    'water_grass_191': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NW, NE, SE
    'water_grass_192': (4 * tile_size, 8 * tile_size, tile_size, tile_size),  # SW, SE
    'water_grass_193': (7 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, SW, SE
    'water_grass_194': (4 * tile_size, 10 * tile_size, tile_size, tile_size), # S, SW, SE
    'water_grass_195': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, SW, SE
    'water_grass_196': (2 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, SW, SE
    'water_grass_197': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, SW, SE
    'water_grass_198': (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, SW, SE
    'water_grass_199': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, SW, SE
    'water_grass_200': (1 * tile_size, 10 * tile_size, tile_size, tile_size), # E, SW, SE
    'water_grass_201': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, SW, SE
    'water_grass_202': (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, SW, SE
    'water_grass_203': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, SW, SE
    'water_grass_204': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, SW, SE
    'water_grass_205': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, SW, SE
    'water_grass_206': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, SW, SE
    'water_grass_207': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, SW, SE
    'water_grass_208': (5 * tile_size, 8 * tile_size, tile_size, tile_size),  # NW, SW, SE
    'water_grass_209': (7 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NW, SW, SE
    'water_grass_210': (5 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NW, SW, SE
    'water_grass_211': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NW, SW, SE
    'water_grass_212': (2 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NW, SW, SE
    'water_grass_213': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, SW, SE
    'water_grass_214': (0 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW, SW, SE
    'water_grass_215': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, SW, SE
    'water_grass_216': (3 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NW, SW, SE
    'water_grass_217': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW, SW, SE
    'water_grass_218': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NW, SW, SE
    'water_grass_219': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW, SW, SE
    'water_grass_220': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NW, SW, SE
    'water_grass_221': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, SW, SE
    'water_grass_222': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW, SW, SE
    'water_grass_223': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NW, SW, SE
    'water_grass_224': (6 * tile_size, 8 * tile_size, tile_size, tile_size),  # NE, SW, SE
    'water_grass_225': (7 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NE, SW, SE
    'water_grass_226': (6 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NE, SW, SE
    'water_grass_227': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NE, SW, SE
    'water_grass_228': (3 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NE, SW, SE
    'water_grass_229': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NE, SW, SE
    'water_grass_230': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NE, SW, SE
    'water_grass_231': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NE, SW, SE
    'water_grass_232': (1 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NE, SW, SE
    'water_grass_233': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NE, SW, SE
    'water_grass_234': (6 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NE, SW, SE
    'water_grass_235': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NE, SW, SE
    'water_grass_236': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NE, SW, SE
    'water_grass_237': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NE, SW, SE
    'water_grass_238': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NE, SW, SE
    'water_grass_239': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NE, SW, SE
    'water_grass_240': (7 * tile_size, 8 * tile_size, tile_size, tile_size),  # NW, NE, SW, SE
    'water_grass_241': (7 * tile_size, 9 * tile_size, tile_size, tile_size),  # N, NW, NE, SW, SE
    'water_grass_242': (7 * tile_size, 10 * tile_size, tile_size, tile_size), # S, NW, NE, SW, SE
    'water_grass_243': (1 * tile_size, 11 * tile_size, tile_size, tile_size), # N, S, NW, NE, SW, SE
    'water_grass_244': (3 * tile_size, 9 * tile_size, tile_size, tile_size),  # W, NW, NE, SW, SE
    'water_grass_245': (3 * tile_size, 11 * tile_size, tile_size, tile_size), # N, W, NW, NE, SW, SE
    'water_grass_246': (1 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, NW, NE, SW, SE
    'water_grass_247': (3 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, NW, NE, SW, SE
    'water_grass_248': (3 * tile_size, 10 * tile_size, tile_size, tile_size), # E, NW, NE, SW, SE
    'water_grass_249': (5 * tile_size, 11 * tile_size, tile_size, tile_size), # N, E, NW, NE, SW, SE
    'water_grass_250': (7 * tile_size, 11 * tile_size, tile_size, tile_size), # S, E, NW, NE, SW, SE
    'water_grass_251': (5 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, E, NW, NE, SW, SE
    'water_grass_252': (0 * tile_size, 11 * tile_size, tile_size, tile_size), # W, E, NW, NE, SW, SE
    'water_grass_253': (2 * tile_size, 12 * tile_size, tile_size, tile_size), # N, W, E, NW, NE, SW, SE
    'water_grass_254': (4 * tile_size, 12 * tile_size, tile_size, tile_size), # S, W, E, NW, NE, SW, SE
    'water_grass_255': (6 * tile_size, 12 * tile_size, tile_size, tile_size), # N, S, W, E, NW, NE, SW, SE
}