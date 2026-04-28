# -*- coding: utf-8 -*-
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60
GRID_SIZE = 64
GRID_WIDTH = 15
GRID_HEIGHT = 10

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (192, 192, 192)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)
DARK_BLUE = (0, 0, 139)
MARS_RED = (178, 34, 34)
MARS_LIGHT = (210, 105, 30)
MARS_DARK = (139, 69, 19)

DAILY_TICK = 300

BASE_RESOURCES = {
    'oxygen': 100,
    'power': 50,
    'minerals': 30,
    'credits': 100
}

DAILY_CONSUMPTION = {
    'oxygen': 5,
    'power': 3
}

BUILDING_COSTS = {
    'habitat': {'minerals': 20, 'credits': 50},
    'mine': {'minerals': 10, 'credits': 30},
    'power_plant': {'minerals': 15, 'credits': 40},
    'lab': {'minerals': 25, 'credits': 60},
    'storage': {'minerals': 12, 'credits': 35}
}

BUILDING_EFFECTS = {
    'habitat': {'oxygen_production': 10, 'workers': 2},
    'mine': {'minerals_production': 8, 'workers': 1},
    'power_plant': {'power_production': 15, 'workers': 1},
    'lab': {'research_points': 5, 'workers': 2},
    'storage': {'storage_bonus': 100}
}

TECH_COSTS = {
    'advanced_mining': {'research_points': 20, 'credits': 100},
    'efficient_life_support': {'research_points': 25, 'credits': 120},
    'solar_optimization': {'research_points': 15, 'credits': 80},
    'asteroid_shield': {'research_points': 30, 'credits': 150}
}

TECH_EFFECTS = {
    'advanced_mining': {'mining_bonus': 1.5},
    'efficient_life_support': {'oxygen_consumption_reduction': 0.5},
    'solar_optimization': {'power_bonus': 1.5},
    'asteroid_shield': {'meteor_damage_reduction': 0.5}
}

METEOR_CHANCE = 0.1
METEOR_DAMAGE = 20

FAILURE_CONDITIONS = {
    'oxygen_zero': '氧气耗尽，基地居民窒息死亡！',
    'power_zero': '电力耗尽，基地系统崩溃！',
    'credits_negative': '财政破产，基地被遗弃！'
}
