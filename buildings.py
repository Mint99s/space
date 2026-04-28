import pygame
import os
from config import *

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')

class Building:
    def __init__(self, building_type, grid_x, grid_y):
        self.type = building_type
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.x = grid_x * GRID_SIZE
        self.y = grid_y * GRID_SIZE
        self.assigned_workers = 0
        self.max_workers = BUILDING_EFFECTS[building_type]['workers']
        self.active = True
        self.health = 100
        
        self.image = self.load_image()
    
    def load_image(self):
        image_path = os.path.join(ASSETS_DIR, f'{self.type}.png')
        if os.path.exists(image_path):
            image = pygame.image.load(image_path).convert_alpha()
            return pygame.transform.scale(image, (GRID_SIZE, GRID_SIZE))
        return None
    
    def get_production(self, tech_modifiers):
        if not self.active or self.assigned_workers == 0:
            return {}
        
        effects = BUILDING_EFFECTS[self.type]
        production = {}
        
        worker_efficiency = self.assigned_workers / self.max_workers
        
        if 'minerals_production' in effects:
            base_amount = effects['minerals_production'] * worker_efficiency
            production['minerals'] = base_amount * tech_modifiers.get('mining_bonus', 1.0)
        
        if 'power_production' in effects:
            base_amount = effects['power_production'] * worker_efficiency
            production['power'] = base_amount * tech_modifiers.get('power_bonus', 1.0)
        
        if 'oxygen_production' in effects:
            production['oxygen'] = effects['oxygen_production'] * worker_efficiency
        
        if 'research_points' in effects:
            production['research_points'] = effects['research_points'] * worker_efficiency
        
        return production
    
    def take_damage(self, damage, meteor_reduction=1.0):
        actual_damage = damage * meteor_reduction
        self.health -= actual_damage
        if self.health <= 0:
            self.active = False
            self.health = 0
        return self.health
    
    def repair(self, minerals_cost):
        if self.health < 100:
            self.health = 100
            self.active = True
            return True
        return False
    
    def can_assign_worker(self):
        return self.assigned_workers < self.max_workers and self.active
    
    def assign_worker(self):
        if self.can_assign_worker():
            self.assigned_workers += 1
            return True
        return False
    
    def remove_worker(self):
        if self.assigned_workers > 0:
            self.assigned_workers -= 1
            return True
        return False
    
    def get_storage_bonus(self):
        if 'storage_bonus' in BUILDING_EFFECTS[self.type] and self.active and self.assigned_workers > 0:
            return BUILDING_EFFECTS[self.type]['storage_bonus']
        return 0
    
    def draw(self, screen, offset_x=0, offset_y=0):
        if self.image:
            screen.blit(self.image, (self.x + offset_x, self.y + offset_y))
        else:
            pygame.draw.rect(screen, GRAY, (self.x + offset_x, self.y + offset_y, GRID_SIZE, GRID_SIZE))
        
        if not self.active:
            s = pygame.Surface((GRID_SIZE, GRID_SIZE), pygame.SRCALPHA)
            s.fill((255, 0, 0, 128))
            screen.blit(s, (self.x + offset_x, self.y + offset_y))
        
        if self.health < 100:
            bar_width = GRID_SIZE - 10
            bar_height = 6
            health_ratio = self.health / 100
            
            bar_x = self.x + offset_x + 5
            bar_y = self.y + offset_y + GRID_SIZE - 10
            
            pygame.draw.rect(screen, DARK_GRAY, (bar_x, bar_y, bar_width, bar_height))
            pygame.draw.rect(screen, RED if health_ratio < 0.5 else YELLOW, 
                           (bar_x, bar_y, int(bar_width * health_ratio), bar_height))
        
        if self.max_workers > 0:
            font = pygame.font.Font(None, 20)
            worker_text = font.render(f'{self.assigned_workers}/{self.max_workers}', True, WHITE)
            text_rect = worker_text.get_rect(topright=(self.x + offset_x + GRID_SIZE - 5, self.y + offset_y + 5))
            
            s = pygame.Surface((text_rect.width + 4, text_rect.height + 2), pygame.SRCALPHA)
            s.fill((0, 0, 0, 128))
            screen.blit(s, (text_rect.x - 2, text_rect.y - 1))
            
            screen.blit(worker_text, text_rect)

class BuildingManager:
    def __init__(self):
        self.buildings = []
        self.grid = [[None for _ in range(GRID_HEIGHT)] for _ in range(GRID_WIDTH)]
    
    def add_building(self, building_type, grid_x, grid_y, resource_manager):
        if grid_x < 0 or grid_x >= GRID_WIDTH or grid_y < 0 or grid_y >= GRID_HEIGHT:
            return False, '位置无效'
        
        if self.grid[grid_x][grid_y] is not None:
            return False, '该位置已有建筑'
        
        cost = BUILDING_COSTS.get(building_type, {})
        if not resource_manager.has_enough_resources(cost):
            return False, '资源不足'
        
        resource_manager.pay_resources(cost)
        
        building = Building(building_type, grid_x, grid_y)
        self.buildings.append(building)
        self.grid[grid_x][grid_y] = building
        
        if building_type == 'storage':
            storage_bonus = building.get_storage_bonus()
            resource_manager.add_storage_capacity('minerals', storage_bonus)
            resource_manager.add_storage_capacity('credits', storage_bonus // 2)
        
        return True, f'建造成功: {self.get_building_name(building_type)}'
    
    def remove_building(self, grid_x, grid_y):
        building = self.grid[grid_x][grid_y]
        if building:
            self.buildings.remove(building)
            self.grid[grid_x][grid_y] = None
            return True
        return False
    
    def get_building_at(self, grid_x, grid_y):
        if 0 <= grid_x < GRID_WIDTH and 0 <= grid_y < GRID_HEIGHT:
            return self.grid[grid_x][grid_y]
        return None
    
    def get_all_production(self, tech_modifiers):
        total_production = {
            'oxygen': 0,
            'power': 0,
            'minerals': 0,
            'research_points': 0
        }
        
        for building in self.buildings:
            production = building.get_production(tech_modifiers)
            for resource, amount in production.items():
                if resource in total_production:
                    total_production[resource] += amount
        
        return total_production
    
    def get_total_workers_assigned(self):
        return sum(b.assigned_workers for b in self.buildings)
    
    def get_max_workers(self):
        return sum(b.max_workers for b in self.buildings if b.type == 'habitat')
    
    def apply_meteor_damage(self, damage, meteor_reduction):
        import random
        
        if not self.buildings:
            return []
        
        damaged_buildings = []
        
        num_targets = random.randint(1, min(3, len(self.buildings)))
        targets = random.sample(self.buildings, num_targets)
        
        for building in targets:
            old_health = building.health
            new_health = building.take_damage(damage, meteor_reduction)
            damaged_buildings.append({
                'building': building,
                'old_health': old_health,
                'new_health': new_health,
                'destroyed': not building.active
            })
        
        return damaged_buildings
    
    def get_building_name(self, building_type):
        names = {
            'habitat': '栖息地',
            'mine': '矿场',
            'power_plant': '发电厂',
            'lab': '研究实验室',
            'storage': '存储仓库'
        }
        return names.get(building_type, building_type)
    
    def get_building_description(self, building_type):
        descriptions = {
            'habitat': '提供氧气和工人居住空间',
            'mine': '开采矿物资源',
            'power_plant': '产生电力供应',
            'lab': '产生研究点数用于科技升级',
            'storage': '增加资源存储上限'
        }
        return descriptions.get(building_type, '')
    
    def draw(self, screen, offset_x=0, offset_y=0):
        for building in self.buildings:
            building.draw(screen, offset_x, offset_y)
