# -*- coding: utf-8 -*-
class ResourceManager:
    def __init__(self):
        self.resources = {
            'oxygen': 100,
            'power': 50,
            'minerals': 30,
            'credits': 100,
            'research_points': 20
        }
        
        self.max_storage = {
            'oxygen': 200,
            'power': 100,
            'minerals': 100,
            'credits': 1000,
            'research_points': 100
        }
        
        self.daily_consumption = {
            'oxygen': 5,
            'power': 3
        }
        
        self.tech_modifiers = {
            'mining_bonus': 1.0,
            'oxygen_consumption_reduction': 1.0,
            'power_bonus': 1.0,
            'meteor_damage_reduction': 1.0
        }
    
    def add_resource(self, resource_type, amount):
        if resource_type in self.resources:
            self.resources[resource_type] = min(
                self.resources[resource_type] + amount,
                self.max_storage[resource_type]
            )
            return True
        return False
    
    def remove_resource(self, resource_type, amount):
        if resource_type in self.resources:
            if self.resources[resource_type] >= amount:
                self.resources[resource_type] -= amount
                return True
        return False
    
    def has_enough_resources(self, cost_dict):
        for resource, amount in cost_dict.items():
            if self.resources.get(resource, 0) < amount:
                return False
        return True
    
    def pay_resources(self, cost_dict):
        if self.has_enough_resources(cost_dict):
            for resource, amount in cost_dict.items():
                self.remove_resource(resource, amount)
            return True
        return False
    
    def daily_consume(self):
        oxygen_consumption = self.daily_consumption['oxygen'] * self.tech_modifiers['oxygen_consumption_reduction']
        power_consumption = self.daily_consumption['power']
        
        self.remove_resource('oxygen', oxygen_consumption)
        self.remove_resource('power', power_consumption)
        
        return oxygen_consumption, power_consumption
    
    def apply_tech_effect(self, tech_name, effect_value):
        if tech_name == 'advanced_mining':
            self.tech_modifiers['mining_bonus'] = effect_value
        elif tech_name == 'efficient_life_support':
            self.tech_modifiers['oxygen_consumption_reduction'] = effect_value
        elif tech_name == 'solar_optimization':
            self.tech_modifiers['power_bonus'] = effect_value
        elif tech_name == 'asteroid_shield':
            self.tech_modifiers['meteor_damage_reduction'] = effect_value
    
    def get_resource(self, resource_type):
        return self.resources.get(resource_type, 0)
    
    def get_max_storage(self, resource_type):
        return self.max_storage.get(resource_type, 0)
    
    def add_storage_capacity(self, resource_type, amount):
        if resource_type in self.max_storage:
            self.max_storage[resource_type] += amount
            return True
        return False
    
    def check_failure_conditions(self):
        failures = []
        
        if self.resources['oxygen'] <= 0:
            failures.append('oxygen_zero')
        if self.resources['power'] <= 0:
            failures.append('power_zero')
        if self.resources['credits'] < 0:
            failures.append('credits_negative')
        
        return failures
