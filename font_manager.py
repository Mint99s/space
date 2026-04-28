# -*- coding: utf-8 -*-
import pygame
import os
import sys

class FontManager:
    _instance = None
    _fonts = {}
    _default_font_size = 24
    
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def __init__(self):
        self.chinese_font_paths = [
            "C:/Windows/Fonts/msyh.ttc",
            "C:/Windows/Fonts/simhei.ttf",
            "C:/Windows/Fonts/simsun.ttc",
            "C:/Windows/Fonts/msyhbd.ttc",
            "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
            "/System/Library/Fonts/PingFang.ttc",
        ]
        
        self._load_default_fonts()
    
    def _load_default_fonts(self):
        font_sizes = [12, 14, 16, 18, 20, 24, 28, 32, 36, 48]
        
        chinese_font = None
        for font_path in self.chinese_font_paths:
            if os.path.exists(font_path):
                try:
                    test_font = pygame.font.Font(font_path, 24)
                    test_surface = test_font.render("测试中文", True, (255, 255, 255))
                    if test_surface.get_width() > 0:
                        chinese_font = font_path
                        print(f"已找到中文字体: {font_path}")
                        break
                except:
                    continue
        
        if chinese_font is None:
            print("警告: 未找到支持中文的系统字体，中文可能显示为方框")
        
        for size in font_sizes:
            try:
                if chinese_font:
                    self._fonts[size] = pygame.font.Font(chinese_font, size)
                else:
                    self._fonts[size] = pygame.font.Font(None, size)
            except:
                self._fonts[size] = pygame.font.Font(None, size)
    
    def get_font(self, size=None):
        if size is None:
            size = self._default_font_size
        
        if size in self._fonts:
            return self._fonts[size]
        
        try:
            font = pygame.font.Font(None, size)
            self._fonts[size] = font
            return font
        except:
            return self._fonts.get(self._default_font_size, pygame.font.Font(None, 24))
    
    def render(self, text, size=None, color=(255, 255, 255), antialias=True):
        font = self.get_font(size)
        try:
            return font.render(text, antialias, color)
        except:
            try:
                return font.render(str(text), antialias, color)
            except:
                return font.render("?", antialias, color)

def get_font(size=None):
    return FontManager.get_instance().get_font(size)

def render_text(text, size=None, color=(255, 255, 255), antialias=True):
    return FontManager.get_instance().render(text, size, color, antialias)
