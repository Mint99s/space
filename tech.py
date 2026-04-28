# -*- coding: utf-8 -*-
from config import *

class Technology:
    def __init__(self, tech_id, name, cost, effects, description=''):
        self.id = tech_id
        self.name = name
        self.cost = cost
        self.effects = effects
        self.description = description
        self.researched = False
        self.research_progress = 0
    
    def can_research(self, resource_manager):
        if self.researched:
            return False, '该科技已研究完成'
        
        if not resource_manager.has_enough_resources(self.cost):
            return False, '研究资源不足'
        
        return True, '可以研究'
    
    def research(self, resource_manager):
        can_do, message = self.can_research(resource_manager)
        if not can_do:
            return False, message
        
        resource_manager.pay_resources(self.cost)
        self.researched = True
        
        return True, f'研究完成: {self.name}'

class TechManager:
    def __init__(self):
        self.technologies = {}
        self._init_technologies()
    
    def _init_technologies(self):
        tech_data = {
            'advanced_mining': {
                'name': '高级采矿技术',
                'cost': TECH_COSTS['advanced_mining'],
                'effects': TECH_EFFECTS['advanced_mining'],
                'description': '矿物产量提升50%'
            },
            'efficient_life_support': {
                'name': '高效生命维持系统',
                'cost': TECH_COSTS['efficient_life_support'],
                'effects': TECH_EFFECTS['efficient_life_support'],
                'description': '氧气消耗减少50%'
            },
            'solar_optimization': {
                'name': '太阳能优化',
                'cost': TECH_COSTS['solar_optimization'],
                'effects': TECH_EFFECTS['solar_optimization'],
                'description': '电力产量提升50%'
            },
            'asteroid_shield': {
                'name': '小行星防护盾',
                'cost': TECH_COSTS['asteroid_shield'],
                'effects': TECH_EFFECTS['asteroid_shield'],
                'description': '陨石伤害减少50%'
            }
        }
        
        for tech_id, data in tech_data.items():
            self.technologies[tech_id] = Technology(
                tech_id,
                data['name'],
                data['cost'],
                data['effects'],
                data['description']
            )
    
    def get_available_techs(self):
        return [tech for tech in self.technologies.values() if not tech.researched]
    
    def get_researched_techs(self):
        return [tech for tech in self.technologies.values() if tech.researched]
    
    def can_research_any(self, resource_manager):
        for tech in self.technologies.values():
            can_do, _ = tech.can_research(resource_manager)
            if can_do:
                return True
        return False
    
    def research_tech(self, tech_id, resource_manager):
        if tech_id in self.technologies:
            return self.technologies[tech_id].research(resource_manager)
        return False, '科技不存在'
    
    def get_tech_modifiers(self):
        modifiers = {
            'mining_bonus': 1.0,
            'oxygen_consumption_reduction': 1.0,
            'power_bonus': 1.0,
            'meteor_damage_reduction': 1.0
        }
        
        for tech in self.get_researched_techs():
            for effect_key, effect_value in tech.effects.items():
                if effect_key in modifiers:
                    if 'bonus' in effect_key:
                        modifiers[effect_key] = effect_value
                    elif 'reduction' in effect_key:
                        modifiers[effect_key] = effect_value
        
        return modifiers
    
    def get_tech_by_id(self, tech_id):
        return self.technologies.get(tech_id)
    
    def format_cost_display(self, tech):
        cost_str = []
        if 'research_points' in tech.cost:
            cost_str.append(f'研究点数: {tech.cost["research_points"]}')
        if 'credits' in tech.cost:
            cost_str.append(f'信用点: {tech.cost["credits"]}')
        return ', '.join(cost_str)
