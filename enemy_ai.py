from towers.towers import Tower


# keeps its tower until destroyed, else the nearest one in aggro range, else the crystal
def choose_target(enemy, buildings, crystal):
    if isinstance(enemy.target, Tower) and enemy.target.alive():
        return enemy.target

    towers = [
        building for building in buildings
        if isinstance(building, Tower) and building.distance_to(enemy.pos) <= enemy.aggro_range
    ]
    return min(towers, key=lambda tower: tower.distance_to(enemy.pos), default=crystal)
