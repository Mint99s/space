# -*- coding: utf-8 -*-
import pygame
import sys
import os
import random

from config import *
from resources import ResourceManager
from buildings import BuildingManager
from workers import WorkerManager
from tech import TechManager
from ui import Button, ResourceBar, BuildPanel, InfoPanel, TechPanel, MessageLog
from font_manager import FontManager, render_text

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')

class SpaceColonyGame:
    def __init__(self):
        pygame.init()
        self.font_manager = FontManager.get_instance()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('太空殖民模拟游戏')
        self.clock = pygame.time.Clock()
        
        self.game_state = 'playing'
        self.day = 1
        self.tick_counter = 0
        self.game_over = False
        self.failure_message = ''
        
        self.selected_building_type = None
        self.selected_building = None
        self.grid_offset_x = 50
        self.grid_offset_y = 80
        
        self.init_managers()
        self.load_assets()
        self.init_ui()
        self.init_starting_buildings()
    
    def init_managers(self):
        self.resource_manager = ResourceManager()
        self.building_manager = BuildingManager()
        self.worker_manager = WorkerManager()
        self.tech_manager = TechManager()
        
        for _ in range(3):
            self.worker_manager.add_worker()
    
    def load_assets(self):
        self.assets = {}
        
        asset_files = [
            'habitat.png', 'mine.png', 'power_plant.png', 
            'lab.png', 'storage.png', 'mars_ground.png',
            'worker.png', 'mineral.png', 'meteor.png'
        ]
        
        for asset_file in asset_files:
            path = os.path.join(ASSETS_DIR, asset_file)
            if os.path.exists(path):
                name = asset_file.replace('.png', '')
                self.assets[name] = pygame.image.load(path).convert_alpha()
        
        self.icons = {}
        icon_files = ['oxygen_icon.png', 'power_icon.png', 'minerals_icon.png', 'credits_icon.png']
        for icon_file in icon_files:
            path = os.path.join(ASSETS_DIR, icon_file)
            if os.path.exists(path):
                name = icon_file.replace('_icon.png', '')
                self.icons[name] = pygame.image.load(path).convert_alpha()
        
        self.worker_manager.load_assets()
    
    def init_ui(self):
        self.resource_bars = []
        resources = ['oxygen', 'power', 'minerals', 'credits']
        bar_width = 150
        bar_height = 25
        
        for i, resource in enumerate(resources):
            x = 50 + i * (bar_width + 30)
            y = 20
            icon = self.icons.get(resource)
            self.resource_bars.append(
                ResourceBar(x, y, bar_width, bar_height, resource, icon)
            )
        
        self.build_panel = BuildPanel(
            SCREEN_WIDTH - 220, 100, 200, 320, self
        )
        
        self.info_panel = InfoPanel(
            SCREEN_WIDTH - 220, 440, 200, 120
        )
        
        self.tech_panel = TechPanel(
            SCREEN_WIDTH - 220, 580, 200, 200, self.tech_manager, self
        )
        
        self.next_day_btn = Button(
            50, SCREEN_HEIGHT - 60, 140, 40,
            '下一天 (空格)',
            self.advance_day,
            color=(0, 150, 0),
            hover_color=(0, 180, 0),
            text_color=WHITE
        )
        
        self.assign_worker_btn = Button(
            210, SCREEN_HEIGHT - 60, 140, 40,
            '分配工人 (A)',
            self.assign_worker_to_selected,
            color=(255, 165, 0),
            hover_color=(255, 185, 0),
            text_color=WHITE
        )
        
        self.unassign_worker_btn = Button(
            370, SCREEN_HEIGHT - 60, 140, 40,
            '召回工人 (R)',
            self.unassign_worker_from_selected,
            color=(200, 100, 0),
            hover_color=(220, 120, 0),
            text_color=WHITE
        )
        
        self.message_log = MessageLog(
            50, SCREEN_HEIGHT - 180, 500, 100
        )
    
    def init_starting_buildings(self):
        self.building_manager.add_building('habitat', 3, 3, self.resource_manager)
        self.building_manager.add_building('power_plant', 5, 3, self.resource_manager)
        self.building_manager.add_building('mine', 4, 5, self.resource_manager)
        
        habitat = self.building_manager.get_building_at(3, 3)
        mine = self.building_manager.get_building_at(4, 5)
        power_plant = self.building_manager.get_building_at(5, 3)
        
        if habitat and mine:
            self.worker_manager.assign_worker_to_building(habitat)
            self.worker_manager.assign_worker_to_building(mine)
        
        self.message_log.add_message('欢迎来到火星殖民地！', CYAN)
        self.message_log.add_message('建造建筑，分配工人，管理资源生存下去！', GRAY)
    
    def select_building(self, building_type):
        self.selected_building_type = building_type
        building_name = self.building_manager.get_building_name(building_type)
        self.message_log.add_message(f'已选择建造: {building_name}，点击空地放置', YELLOW)
    
    def assign_worker_to_selected(self):
        if not self.selected_building:
            self.message_log.add_message('请先点击选择一个建筑', RED)
            return
        
        if not self.selected_building.can_assign_worker():
            if self.selected_building.assigned_workers >= self.selected_building.max_workers:
                self.message_log.add_message('该建筑工人已满', RED)
            elif not self.selected_building.active:
                self.message_log.add_message('该建筑已损坏，无法分配工人', RED)
            return
        
        if not self.worker_manager.can_assign_worker():
            self.message_log.add_message('没有空闲工人可分配', RED)
            return
        
        if self.worker_manager.assign_worker_to_building(self.selected_building):
            building_name = self.building_manager.get_building_name(self.selected_building.type)
            self.message_log.add_message(f'工人已分配到 {building_name}', GREEN)
    
    def unassign_worker_from_selected(self):
        if not self.selected_building:
            self.message_log.add_message('请先点击选择一个建筑', RED)
            return
        
        if self.worker_manager.unassign_worker_from_building(self.selected_building):
            building_name = self.building_manager.get_building_name(self.selected_building.type)
            self.message_log.add_message(f'工人已从 {building_name} 召回', ORANGE)
        else:
            self.message_log.add_message('该建筑没有分配的工人', RED)
    
    def advance_day(self):
        if self.game_over:
            return
        
        self.day += 1
        self.tick_counter = 0
        self.message_log.add_message(f'=== 第 {self.day} 天 ===', CYAN)
        
        production = self.building_manager.get_all_production(self.resource_manager.tech_modifiers)
        for resource, amount in production.items():
            if amount > 0:
                self.resource_manager.add_resource(resource, amount)
        
        if any(v > 0 for v in production.values()):
            prod_text = []
            if production.get('oxygen', 0) > 0:
                prod_text.append(f"氧气 +{int(production['oxygen'])}")
            if production.get('power', 0) > 0:
                prod_text.append(f"电力 +{int(production['power'])}")
            if production.get('minerals', 0) > 0:
                prod_text.append(f"矿物 +{int(production['minerals'])}")
            if production.get('research_points', 0) > 0:
                prod_text.append(f"研究 +{int(production['research_points'])}")
            if prod_text:
                self.message_log.add_message('产出: ' + ', '.join(prod_text), GREEN)
        
        oxygen_sufficient = self.resource_manager.get_resource('oxygen') > 20
        power_sufficient = self.resource_manager.get_resource('power') > 10
        
        oxygen_consumed, power_consumed = self.resource_manager.daily_consume()
        self.message_log.add_message(f'消耗: 氧气 -{int(oxygen_consumed)}, 电力 -{int(power_consumed)}', ORANGE)
        
        dead_workers = self.worker_manager.daily_update(oxygen_sufficient, power_sufficient)
        if dead_workers:
            self.message_log.add_message(f'{len(dead_workers)} 名工人死亡！', RED)
        
        max_worker_capacity = self.building_manager.get_max_workers() or 5
        if max_worker_capacity < 5:
            max_worker_capacity = 5
        
        reproduced, message = self.worker_manager.reproduce(max_worker_capacity, self.resource_manager)
        if reproduced:
            self.message_log.add_message(message, CYAN)
        
        if random.random() < METEOR_CHANCE:
            self.trigger_meteor_strike()
        
        failures = self.resource_manager.check_failure_conditions()
        if failures:
            self.game_over = True
            self.failure_message = FAILURE_CONDITIONS.get(failures[0], '游戏结束')
            self.message_log.add_message(f'失败: {self.failure_message}', RED)
    
    def trigger_meteor_strike(self):
        self.message_log.add_message('⚠️ 陨石来袭！', RED)
        
        meteor_reduction = self.resource_manager.tech_modifiers.get('meteor_damage_reduction', 1.0)
        damaged = self.building_manager.apply_meteor_damage(METEOR_DAMAGE, meteor_reduction)
        
        for d in damaged:
            building_name = self.building_manager.get_building_name(d['building'].type)
            if d['destroyed']:
                self.message_log.add_message(f'{building_name} 被摧毁！', RED)
            else:
                self.message_log.add_message(f'{building_name} 受损: {int(d["old_health"])}% -> {int(d["new_health"])}%', ORANGE)
    
    def handle_grid_click(self, pos):
        grid_x = (pos[0] - self.grid_offset_x) // GRID_SIZE
        grid_y = (pos[1] - self.grid_offset_y) // GRID_SIZE
        
        if 0 <= grid_x < GRID_WIDTH and 0 <= grid_y < GRID_HEIGHT:
            if self.selected_building_type:
                success, message = self.building_manager.add_building(
                    self.selected_building_type, grid_x, grid_y, self.resource_manager
                )
                
                if success:
                    self.message_log.add_message(message, GREEN)
                    self.selected_building_type = None
                    self.update_ui_buttons()
                else:
                    self.message_log.add_message(message, RED)
            else:
                building = self.building_manager.get_building_at(grid_x, grid_y)
                self.selected_building = building
                self.info_panel.set_selected_building(building, self.building_manager)
                
                if building:
                    name = self.building_manager.get_building_name(building.type)
                    self.message_log.add_message(f'选中: {name} (工人: {building.assigned_workers}/{building.max_workers})', GRAY)
        else:
            self.selected_building = None
            self.info_panel.set_selected_building(None, self.building_manager)
            self.selected_building_type = None
    
    def update_ui_buttons(self):
        self.build_panel.update_building_buttons(self.resource_manager)
        self.tech_panel.update_tech_buttons(self.resource_manager)
        
        if self.selected_building:
            self.assign_worker_btn.enabled = (
                self.selected_building.can_assign_worker() and 
                self.worker_manager.can_assign_worker()
            )
            self.unassign_worker_btn.enabled = self.selected_building.assigned_workers > 0
        else:
            self.assign_worker_btn.enabled = False
            self.unassign_worker_btn.enabled = False
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if self.game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.__init__()
                        return
                continue
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.advance_day()
                elif event.key == pygame.K_a:
                    self.assign_worker_to_selected()
                elif event.key == pygame.K_r:
                    self.unassign_worker_from_selected()
                elif event.key == pygame.K_ESCAPE:
                    self.selected_building_type = None
                    self.selected_building = None
                    self.info_panel.set_selected_building(None, self.building_manager)
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self._handle_mouse_click(event.pos)
            
            if event.type == pygame.MOUSEMOTION:
                self._handle_mouse_motion(event)
    
    def _handle_mouse_click(self, pos):
        grid_rect = pygame.Rect(
            self.grid_offset_x, self.grid_offset_y,
            GRID_WIDTH * GRID_SIZE, GRID_HEIGHT * GRID_SIZE
        )
        
        if grid_rect.collidepoint(pos):
            self.handle_grid_click(pos)
            self.update_ui_buttons()
            return
        
        for btn in self.build_panel.buttons:
            if btn.rect.collidepoint(pos) and btn.enabled and btn.callback:
                btn.callback()
                return
        
        for btn in self.tech_panel.buttons:
            if btn.rect.collidepoint(pos) and btn.enabled and btn.callback:
                btn.callback()
                return
        
        if self.next_day_btn.rect.collidepoint(pos) and self.next_day_btn.enabled and self.next_day_btn.callback:
            self.next_day_btn.callback()
            return
        
        if self.assign_worker_btn.rect.collidepoint(pos) and self.assign_worker_btn.enabled and self.assign_worker_btn.callback:
            self.assign_worker_btn.callback()
            return
        
        if self.unassign_worker_btn.rect.collidepoint(pos) and self.unassign_worker_btn.enabled and self.unassign_worker_btn.callback:
            self.unassign_worker_btn.callback()
            return
        
        self.selected_building_type = None
        self.selected_building = None
        self.info_panel.set_selected_building(None, self.building_manager)
    
    def _handle_mouse_motion(self, event):
        self.next_day_btn.handle_event(event)
        self.assign_worker_btn.handle_event(event)
        self.unassign_worker_btn.handle_event(event)
        
        for btn in self.build_panel.buttons:
            btn.handle_event(event)
        
        for btn in self.tech_panel.buttons:
            btn.handle_event(event)
    
    def draw_grid(self):
        ground = self.assets.get('mars_ground')
        
        for x in range(GRID_WIDTH):
            for y in range(GRID_HEIGHT):
                rect = pygame.Rect(
                    self.grid_offset_x + x * GRID_SIZE,
                    self.grid_offset_y + y * GRID_SIZE,
                    GRID_SIZE, GRID_SIZE
                )
                
                if ground:
                    self.screen.blit(ground, rect)
                else:
                    pygame.draw.rect(self.screen, MARS_DARK, rect)
                
                pygame.draw.rect(self.screen, MARS_RED, rect, 1)
        
        self.building_manager.draw(self.screen, self.grid_offset_x, self.grid_offset_y)
        
        for building in self.building_manager.buildings:
            self.worker_manager.draw_workers_on_building(
                self.screen, building, self.grid_offset_x, self.grid_offset_y
            )
        
        if self.selected_building:
            rect = pygame.Rect(
                self.grid_offset_x + self.selected_building.grid_x * GRID_SIZE,
                self.grid_offset_y + self.selected_building.grid_y * GRID_SIZE,
                GRID_SIZE, GRID_SIZE
            )
            pygame.draw.rect(self.screen, YELLOW, rect, 3)
        
        if self.selected_building_type:
            mouse_pos = pygame.mouse.get_pos()
            grid_x = (mouse_pos[0] - self.grid_offset_x) // GRID_SIZE
            grid_y = (mouse_pos[1] - self.grid_offset_y) // GRID_SIZE
            
            if 0 <= grid_x < GRID_WIDTH and 0 <= grid_y < GRID_HEIGHT:
                preview_rect = pygame.Rect(
                    self.grid_offset_x + grid_x * GRID_SIZE,
                    self.grid_offset_y + grid_y * GRID_SIZE,
                    GRID_SIZE, GRID_SIZE
                )
                
                existing_building = self.building_manager.get_building_at(grid_x, grid_y)
                
                if existing_building:
                    s = pygame.Surface((GRID_SIZE, GRID_SIZE), pygame.SRCALPHA)
                    s.fill((255, 0, 0, 100))
                    self.screen.blit(s, preview_rect)
                else:
                    s = pygame.Surface((GRID_SIZE, GRID_SIZE), pygame.SRCALPHA)
                    s.fill((0, 255, 0, 100))
                    self.screen.blit(s, preview_rect)
                    
                    preview_image = self.assets.get(self.selected_building_type)
                    if preview_image:
                        self.screen.blit(preview_image, preview_rect)
    
    def draw_hud(self):
        for i, bar in enumerate(self.resource_bars):
            resource = ['oxygen', 'power', 'minerals', 'credits'][i]
            current = self.resource_manager.get_resource(resource)
            max_val = self.resource_manager.get_max_storage(resource)
            bar.draw(self.screen, current, max_val)
        
        day_text = render_text(f'第 {self.day} 天', 24, WHITE)
        self.screen.blit(day_text, (SCREEN_WIDTH - 150, 25))
        
        worker_count = self.worker_manager.get_total_workers()
        idle_count = self.worker_manager.get_idle_count()
        worker_text = render_text(f'工人: {worker_count} (空闲: {idle_count})', 18, WHITE)
        self.screen.blit(worker_text, (SCREEN_WIDTH - 150, 50))
        
        self.build_panel.draw(self.screen)
        self.info_panel.draw(self.screen)
        self.tech_panel.draw(self.screen)
        
        self.next_day_btn.draw(self.screen)
        self.assign_worker_btn.draw(self.screen)
        self.unassign_worker_btn.draw(self.screen)
        
        self.message_log.draw(self.screen)
        
        if self.selected_building_type:
            building_name = self.building_manager.get_building_name(self.selected_building_type)
            cost = BUILDING_COSTS.get(self.selected_building_type, {})
            cost_text = ', '.join([f'{k}: {v}' for k, v in cost.items()])
            
            preview_text = f'建造: {building_name} (成本: {cost_text})'
            preview_surf = render_text(preview_text, 16, YELLOW)
            self.screen.blit(preview_surf, (self.grid_offset_x, self.grid_offset_y - 30))
            
            hint_surf = render_text('点击空地放置 | ESC取消', 14, GRAY)
            self.screen.blit(hint_surf, (self.grid_offset_x, self.grid_offset_y - 15))
    
    def draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        title_text = '游戏结束'
        title_surf = render_text(title_text, 48, RED)
        title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
        self.screen.blit(title_surf, title_rect)
        
        day_surf = render_text(f'存活天数: {self.day} 天', 28, WHITE)
        day_rect = day_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
        self.screen.blit(day_surf, day_rect)
        
        reason_surf = render_text(self.failure_message, 24, ORANGE)
        reason_rect = reason_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(reason_surf, reason_rect)
        
        restart_surf = render_text('按 R 键重新开始', 20, GRAY)
        restart_rect = restart_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        self.screen.blit(restart_surf, restart_rect)
    
    def draw(self):
        self.screen.fill(DARK_BLUE)
        
        self.draw_grid()
        self.draw_hud()
        
        if self.game_over:
            self.draw_game_over()
        
        pygame.display.flip()
    
    def update(self):
        self.tick_counter += 1
        
        if self.tick_counter >= DAILY_TICK and not self.game_over:
            self.advance_day()
        
        self.update_ui_buttons()
    
    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

def main():
    if not os.path.exists(ASSETS_DIR):
        print('素材目录不存在，请先运行 generate_assets.py 生成素材')
        print('正在自动生成素材...')
        
        from generate_assets import generate_all_assets
        generate_all_assets()
        
        print('\n素材生成完成，正在启动游戏...')
    
    game = SpaceColonyGame()
    game.run()

if __name__ == '__main__':
    main()
