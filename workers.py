# -*- coding: utf-8 -*-
import pygame
import os
from config import *
from font_manager import render_text

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')

class Worker:
    def __init__(self, worker_id, name=None):
        self.id = worker_id
        self.name = name or f'工人_{worker_id}'
        self.assigned_building = None
        self.status = 'idle'
        self.health = 100
        self.hunger = 100
        
        self.image = None
        self.load_image()
    
    def load_image(self):
        image_path = os.path.join(ASSETS_DIR, 'worker.png')
        if os.path.exists(image_path):
            self.image = pygame.image.load(image_path).convert_alpha()
    
    def assign_to_building(self, building):
        if building.can_assign_worker():
            self.assigned_building = building
            self.status = 'working'
            building.assign_worker()
            return True
        return False
    
    def unassign(self):
        if self.assigned_building:
            self.assigned_building.remove_worker()
            self.assigned_building = None
            self.status = 'idle'
            return True
        return False
    
    def daily_update(self, oxygen_sufficient, power_sufficient):
        if not oxygen_sufficient:
            self.health -= 20
        elif not power_sufficient:
            self.health -= 5
        else:
            self.health = min(100, self.health + 2)
        
        self.hunger -= 10
        if self.hunger <= 0:
            self.hunger = 0
            self.health -= 10
        
        return self.health > 0
    
    def feed(self):
        self.hunger = 100
        return True
    
    def is_alive(self):
        return self.health > 0

class WorkerManager:
    def __init__(self):
        self.workers = []
        self.next_worker_id = 1
        self.worker_image = None
    
    def load_assets(self):
        image_path = os.path.join(ASSETS_DIR, 'worker.png')
        if os.path.exists(image_path):
            self.worker_image = pygame.image.load(image_path).convert_alpha()
    
    def add_worker(self, name=None):
        worker = Worker(self.next_worker_id, name)
        self.workers.append(worker)
        self.next_worker_id += 1
        return worker
    
    def remove_worker(self, worker_id):
        for i, worker in enumerate(self.workers):
            if worker.id == worker_id:
                worker.unassign()
                del self.workers[i]
                return True
        return False
    
    def get_idle_workers(self):
        return [w for w in self.workers if w.status == 'idle' and w.is_alive()]
    
    def get_assigned_workers(self):
        return [w for w in self.workers if w.status == 'working' and w.is_alive()]
    
    def get_total_workers(self):
        return len([w for w in self.workers if w.is_alive()])
    
    def get_idle_count(self):
        return len(self.get_idle_workers())
    
    def get_assigned_count(self):
        return len(self.get_assigned_workers())
    
    def can_assign_worker(self):
        return self.get_idle_count() > 0
    
    def assign_worker_to_building(self, building):
        idle_workers = self.get_idle_workers()
        if idle_workers and building.can_assign_worker():
            worker = idle_workers[0]
            return worker.assign_to_building(building)
        return False
    
    def unassign_worker_from_building(self, building):
        for worker in self.workers:
            if worker.assigned_building == building:
                return worker.unassign()
        return False
    
    def daily_update(self, oxygen_sufficient, power_sufficient):
        dead_workers = []
        for worker in self.workers:
            alive = worker.daily_update(oxygen_sufficient, power_sufficient)
            if not alive:
                dead_workers.append(worker)
        
        for worker in dead_workers:
            worker.unassign()
        
        return dead_workers
    
    def feed_workers(self, food_cost=None):
        for worker in self.workers:
            if worker.is_alive():
                worker.feed()
        return True
    
    def get_workers_in_building(self, building):
        return [w for w in self.workers if w.assigned_building == building]
    
    def can_reproduce(self, max_capacity, resource_manager):
        alive_workers = [w for w in self.workers if w.is_alive()]
        
        if len(alive_workers) < 2:
            return False, '工人数量不足（至少需要2人）'
        
        if len(alive_workers) >= max_capacity:
            return False, '已达到栖息地容量上限'
        
        if resource_manager.get_resource('oxygen') < 30:
            return False, '氧气不足（需要至少30）'
        
        if resource_manager.get_resource('credits') < 20:
            return False, '信用点不足（需要至少20）'
        
        return True, '可以繁殖'
    
    def reproduce(self, max_capacity, resource_manager):
        import random
        
        can_do, message = self.can_reproduce(max_capacity, resource_manager)
        if not can_do:
            return False, message
        
        reproduction_chance = 0.15
        
        if random.random() < reproduction_chance:
            resource_manager.remove_resource('oxygen', 20)
            resource_manager.remove_resource('credits', 15)
            
            new_worker = self.add_worker()
            new_worker.health = 80
            new_worker.hunger = 100
            
            return True, f'新工人 {new_worker.name} 出生了！'
        
        return False, '今天没有新工人出生'
    
    def draw_workers_on_building(self, screen, building, offset_x=0, offset_y=0):
        workers_in_building = self.get_workers_in_building(building)
        if not workers_in_building:
            return
        
        if self.worker_image:
            worker_icon = pygame.transform.scale(self.worker_image, (20, 20))
        else:
            worker_icon = None
        
        for i, worker in enumerate(workers_in_building[:3]):
            x = building.x + offset_x + 10 + i * 15
            y = building.y + offset_y + GRID_SIZE - 25
            
            if worker_icon:
                screen.blit(worker_icon, (x, y))
            else:
                pygame.draw.circle(screen, BLUE, (x + 10, y + 10), 8)
                pygame.draw.circle(screen, (100, 180, 255), (x + 10, y + 10), 8, 2)
        
        if len(workers_in_building) > 3:
            more_text = render_text(f'+{len(workers_in_building) - 3}', 16, WHITE)
            screen.blit(more_text, (building.x + offset_x + GRID_SIZE - 30, building.y + offset_y + GRID_SIZE - 20))
