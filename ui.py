import pygame
import os
from config import *

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')

class Button:
    def __init__(self, x, y, width, height, text, callback, 
                 color=LIGHT_GRAY, hover_color=GRAY, text_color=BLACK,
                 image_path=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.callback = callback
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.enabled = True
        self.hovered = False
        self.image = None
        
        if image_path and os.path.exists(image_path):
            self.image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(self.image, (width, height))
        
        self.font = pygame.font.Font(None, 24)
    
    def draw(self, screen):
        if self.image:
            screen.blit(self.image, self.rect)
        else:
            color = self.hover_color if self.hovered and self.enabled else self.color
            pygame.draw.rect(screen, color, self.rect)
            pygame.draw.rect(screen, DARK_GRAY, self.rect, 2)
            
            if self.text:
                text_surf = self.font.render(self.text, True, self.text_color)
                text_rect = text_surf.get_rect(center=self.rect.center)
                screen.blit(text_surf, text_rect)
        
        if not self.enabled:
            overlay = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
            overlay.fill((128, 128, 128, 128))
            screen.blit(overlay, self.rect)
    
    def handle_event(self, event):
        if not self.enabled:
            return False
        
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos) and event.button == 1:
                if self.callback:
                    self.callback()
                return True
        
        return False

class ResourceBar:
    def __init__(self, x, y, width, height, resource_type, icon_image=None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.resource_type = resource_type
        self.icon_image = icon_image
        
        self.font = pygame.font.Font(None, 20)
    
    def get_resource_color(self):
        colors = {
            'oxygen': (135, 206, 250),
            'power': (255, 255, 0),
            'minerals': (192, 192, 192),
            'credits': (255, 215, 0),
            'research_points': (138, 43, 226)
        }
        return colors.get(self.resource_type, GRAY)
    
    def get_resource_name(self):
        names = {
            'oxygen': '氧气',
            'power': '电力',
            'minerals': '矿物',
            'credits': '信用点',
            'research_points': '研究点'
        }
        return names.get(self.resource_type, self.resource_type)
    
    def draw(self, screen, current_value, max_value):
        bar_bg_rect = pygame.Rect(self.x + 30, self.y, self.width - 30, self.height)
        pygame.draw.rect(screen, DARK_GRAY, bar_bg_rect)
        pygame.draw.rect(screen, GRAY, bar_bg_rect, 1)
        
        if max_value > 0:
            ratio = min(current_value / max_value, 1.0)
            fill_width = int((self.width - 32) * ratio)
            bar_fill_rect = pygame.Rect(self.x + 31, self.y + 1, fill_width, self.height - 2)
            pygame.draw.rect(screen, self.get_resource_color(), bar_fill_rect)
        
        if self.icon_image:
            icon_rect = self.icon_image.get_rect(centery=self.y + self.height // 2, x=self.x)
            screen.blit(self.icon_image, icon_rect)
        
        value_text = f'{int(current_value)}/{max_value}'
        text_surf = self.font.render(value_text, True, WHITE)
        text_rect = text_surf.get_rect(center=bar_bg_rect.center)
        screen.blit(text_surf, text_rect)
        
        name_surf = self.font.render(self.get_resource_name(), True, WHITE)
        name_rect = name_surf.get_rect(x=self.x + 30, y=self.y - 18)
        screen.blit(name_surf, name_rect)

class UIPanel:
    def __init__(self, x, y, width, height, title=''):
        self.rect = pygame.Rect(x, y, width, height)
        self.title = title
        self.visible = True
        self.buttons = []
        self.font = pygame.font.Font(None, 24)
    
    def add_button(self, button):
        self.buttons.append(button)
    
    def draw(self, screen):
        if not self.visible:
            return
        
        pygame.draw.rect(screen, (40, 40, 50), self.rect)
        pygame.draw.rect(screen, GRAY, self.rect, 2)
        
        if self.title:
            title_surf = self.font.render(self.title, True, WHITE)
            title_rect = title_surf.get_rect(x=self.rect.x + 10, y=self.rect.y + 5)
            
            pygame.draw.rect(screen, (60, 60, 80), 
                           (self.rect.x, self.rect.y, self.rect.width, 30))
            screen.blit(title_surf, title_rect)
        
        for button in self.buttons:
            button.draw(screen)
    
    def handle_event(self, event):
        if not self.visible:
            return False
        
        for button in self.buttons:
            if button.handle_event(event):
                return True
        
        return False

class BuildPanel(UIPanel):
    def __init__(self, x, y, width, height, game_manager):
        super().__init__(x, y, width, height, '建造面板')
        self.game_manager = game_manager
        self.selected_building = None
        self._create_build_buttons()
    
    def _create_build_buttons(self):
        building_types = [
            ('habitat', '栖息地', (70, 130, 180)),
            ('mine', '矿场', (139, 69, 19)),
            ('power_plant', '发电厂', (100, 100, 100)),
            ('lab', '研究实验室', (180, 180, 200)),
            ('storage', '存储仓库', (205, 175, 149)),
        ]
        
        for i, (building_type, name, color) in enumerate(building_types):
            btn_x = self.rect.x + 10
            btn_y = self.rect.y + 40 + i * 55
            btn_width = self.rect.width - 20
            btn_height = 45
            
            btn = Button(
                btn_x, btn_y, btn_width, btn_height,
                name,
                lambda bt=building_type: self.select_building(bt),
                color=color,
                hover_color=(color[0] + 30, color[1] + 30, color[2] + 30),
                text_color=WHITE
            )
            self.buttons.append(btn)
    
    def select_building(self, building_type):
        self.selected_building = building_type
        self.game_manager.select_building(building_type)
    
    def update_building_buttons(self, resource_manager):
        building_types = ['habitat', 'mine', 'power_plant', 'lab', 'storage']
        for i, building_type in enumerate(building_types):
            if i < len(self.buttons):
                cost = BUILDING_COSTS.get(building_type, {})
                self.buttons[i].enabled = resource_manager.has_enough_resources(cost)

class InfoPanel(UIPanel):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, '信息面板')
        self.font_small = pygame.font.Font(None, 18)
        self.selected_building_info = None
    
    def set_selected_building(self, building, building_manager):
        if building:
            self.selected_building_info = {
                'name': building_manager.get_building_name(building.type),
                'type': building.type,
                'workers': building.assigned_workers,
                'max_workers': building.max_workers,
                'health': building.health,
                'active': building.active
            }
        else:
            self.selected_building_info = None
    
    def draw(self, screen):
        super().draw(screen)
        
        y_offset = self.rect.y + 40
        
        if self.selected_building_info:
            info = self.selected_building_info
            
            lines = [
                f"建筑: {info['name']}",
                f"工人: {info['workers']}/{info['max_workers']}",
                f"耐久: {info['health']}%",
                f"状态: {'运行中' if info['active'] else '已损坏'}"
            ]
            
            for line in lines:
                text_surf = self.font_small.render(line, True, WHITE)
                screen.blit(text_surf, (self.rect.x + 10, y_offset))
                y_offset += 25
        else:
            text_surf = self.font_small.render('点击建筑查看详情', True, GRAY)
            screen.blit(text_surf, (self.rect.x + 10, y_offset))

class MessageLog:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.messages = []
        self.font = pygame.font.Font(None, 18)
        self.max_messages = 10
    
    def add_message(self, text, color=WHITE):
        self.messages.append((text, color))
        if len(self.messages) > self.max_messages:
            self.messages.pop(0)
    
    def draw(self, screen):
        pygame.draw.rect(screen, (20, 20, 30), self.rect)
        pygame.draw.rect(screen, GRAY, self.rect, 1)
        
        y_offset = self.rect.y + 5
        for text, color in reversed(self.messages):
            text_surf = self.font.render(text, True, color)
            screen.blit(text_surf, (self.rect.x + 5, y_offset))
            y_offset += 20
            if y_offset > self.rect.y + self.rect.height - 5:
                break

class TechPanel(UIPanel):
    def __init__(self, x, y, width, height, tech_manager, game_manager):
        super().__init__(x, y, width, height, '科技树')
        self.tech_manager = tech_manager
        self.game_manager = game_manager
        self.font_small = pygame.font.Font(None, 16)
        self._create_tech_buttons()
    
    def _create_tech_buttons(self):
        techs = [
            ('advanced_mining', '高级采矿'),
            ('efficient_life_support', '生命维持'),
            ('solar_optimization', '太阳能优化'),
            ('asteroid_shield', '防护盾'),
        ]
        
        for i, (tech_id, name) in enumerate(techs):
            btn_x = self.rect.x + 10
            btn_y = self.rect.y + 40 + i * 70
            btn_width = self.rect.width - 20
            btn_height = 60
            
            btn = Button(
                btn_x, btn_y, btn_width, btn_height,
                name,
                lambda tid=tech_id: self.research_tech(tid),
                color=PURPLE,
                hover_color=(148, 53, 236),
                text_color=WHITE
            )
            self.buttons.append(btn)
    
    def research_tech(self, tech_id):
        resource_manager = self.game_manager.resource_manager
        success, message = self.tech_manager.research_tech(tech_id, resource_manager)
        
        if success:
            tech = self.tech_manager.get_tech_by_id(tech_id)
            for effect_key, effect_value in tech.effects.items():
                resource_manager.apply_tech_effect(tech_id, effect_value)
            
            self.game_manager.message_log.add_message(message, GREEN)
        else:
            self.game_manager.message_log.add_message(message, RED)
        
        self.update_tech_buttons(resource_manager)
    
    def update_tech_buttons(self, resource_manager):
        tech_ids = ['advanced_mining', 'efficient_life_support', 'solar_optimization', 'asteroid_shield']
        for i, tech_id in enumerate(tech_ids):
            if i < len(self.buttons):
                tech = self.tech_manager.get_tech_by_id(tech_id)
                if tech:
                    can_do, _ = tech.can_research(resource_manager)
                    self.buttons[i].enabled = can_do and not tech.researched
                    
                    if tech.researched:
                        self.buttons[i].color = (50, 100, 50)
                        self.buttons[i].text = f'{tech.name} ✓'
    
    def draw(self, screen):
        super().draw(screen)
        
        researched = self.tech_manager.get_researched_techs()
        available = self.tech_manager.get_available_techs()
        
        status_text = f'已研究: {len(researched)}/4'
        status_surf = self.font_small.render(status_text, True, WHITE)
        screen.blit(status_surf, (self.rect.x + 10, self.rect.y + self.rect.height - 25))
