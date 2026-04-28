import os
from PIL import Image, ImageDraw, ImageFont
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import *

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')

def ensure_assets_dir():
    if not os.path.exists(ASSETS_DIR):
        os.makedirs(ASSETS_DIR)

def create_gradient(size, start_color, end_color, horizontal=True):
    width, height = size
    image = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    if horizontal:
        for x in range(width):
            ratio = x / width
            r = int(start_color[0] * (1 - ratio) + end_color[0] * ratio)
            g = int(start_color[1] * (1 - ratio) + end_color[1] * ratio)
            b = int(start_color[2] * (1 - ratio) + end_color[2] * ratio)
            draw.line([(x, 0), (x, height)], fill=(r, g, b, 255))
    else:
        for y in range(height):
            ratio = y / height
            r = int(start_color[0] * (1 - ratio) + end_color[0] * ratio)
            g = int(start_color[1] * (1 - ratio) + end_color[1] * ratio)
            b = int(start_color[2] * (1 - ratio) + end_color[2] * ratio)
            draw.line([(0, y), (width, y)], fill=(r, g, b, 255))
    
    return image

def create_habitat():
    image = Image.new('RGBA', (GRID_SIZE, GRID_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    center = GRID_SIZE // 2
    radius = GRID_SIZE // 2 - 4
    
    draw.ellipse([center - radius, center - radius, center + radius, center + radius], 
                 fill=(70, 130, 180), outline=(30, 90, 140), width=3)
    
    draw.ellipse([center - radius + 8, center - radius + 8, center + radius - 8, center + radius - 8], 
                 fill=(135, 206, 250), outline=(100, 180, 230), width=2)
    
    draw.ellipse([center - 8, center - 8, center + 8, center + 8], 
                 fill=(173, 216, 230), outline=(100, 180, 230), width=1)
    
    draw.line([(center, 4), (center, 12)], fill=(169, 169, 169), width=3)
    draw.rectangle([(center - 4, 2), (center + 4, 6)], fill=(255, 69, 0))
    
    return image

def create_mine():
    image = Image.new('RGBA', (GRID_SIZE, GRID_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.rectangle([(8, 20), (GRID_SIZE - 8, GRID_SIZE - 8)], 
                   fill=(139, 69, 19), outline=(101, 67, 33), width=3)
    
    draw.polygon([(4, 20), (GRID_SIZE - 4, 20), (GRID_SIZE // 2, 8)], 
                 fill=(160, 82, 45), outline=(101, 67, 33), width=2)
    
    draw.rectangle([(GRID_SIZE // 2 - 8, 25), (GRID_SIZE // 2 + 8, GRID_SIZE - 8)], 
                   fill=(30, 30, 30), outline=(101, 67, 33), width=1)
    
    draw.rectangle([(12, 25), (18, 40)], fill=(255, 215, 0), outline=(218, 165, 32), width=1)
    draw.rectangle([(GRID_SIZE - 18, 25), (GRID_SIZE - 12, 40)], 
                   fill=(255, 215, 0), outline=(218, 165, 32), width=1)
    
    return image

def create_power_plant():
    image = Image.new('RGBA', (GRID_SIZE, GRID_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.rectangle([(10, 30), (GRID_SIZE - 10, GRID_SIZE - 10)], 
                   fill=(70, 70, 70), outline=(40, 40, 40), width=3)
    
    draw.rectangle([(GRID_SIZE // 2 - 6, 10), (GRID_SIZE // 2 + 6, 35)], 
                   fill=(100, 100, 100), outline=(60, 60, 60), width=2)
    
    draw.polygon([(GRID_SIZE // 2, 12), (GRID_SIZE // 2 + 10, 20), (GRID_SIZE // 2, 28)], 
                 fill=(255, 255, 0), outline=(255, 200, 0), width=1)
    draw.polygon([(GRID_SIZE // 2, 16), (GRID_SIZE // 2 - 10, 24), (GRID_SIZE // 2, 32)], 
                 fill=(255, 255, 0), outline=(255, 200, 0), width=1)
    
    draw.rectangle([(15, 35), (25, 45)], fill=(50, 50, 50), outline=(30, 30, 30), width=1)
    draw.rectangle([(GRID_SIZE - 25, 35), (GRID_SIZE - 15, 45)], 
                   fill=(50, 50, 50), outline=(30, 30, 30), width=1)
    
    return image

def create_lab():
    image = Image.new('RGBA', (GRID_SIZE, GRID_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.rectangle([(5, 15), (GRID_SIZE - 5, GRID_SIZE - 5)], 
                   fill=(220, 220, 220), outline=(160, 160, 160), width=3)
    
    draw.rectangle([(10, 8), (GRID_SIZE - 10, 20)], 
                   fill=(100, 149, 237), outline=(65, 105, 225), width=2)
    
    draw.rectangle([(12, 30), (25, 50)], fill=(173, 216, 230), outline=(100, 149, 237), width=1)
    draw.ellipse([(14, 25), (23, 32)], fill=(173, 216, 230), outline=(100, 149, 237), width=1)
    
    draw.rectangle([(GRID_SIZE - 25, 30), (GRID_SIZE - 12, 45)], 
                   fill=(255, 182, 193), outline=(255, 105, 180), width=1)
    draw.line([(GRID_SIZE - 18, 30), (GRID_SIZE - 18, 25)], fill=(100, 149, 237), width=2)
    
    draw.ellipse([(GRID_SIZE // 2 - 8, 35), (GRID_SIZE // 2 + 8, 45)], 
                 fill=(255, 255, 255), outline=(160, 160, 160), width=1)
    draw.rectangle([(GRID_SIZE // 2 - 2, 38), (GRID_SIZE // 2 + 2, 42)], fill=(50, 50, 255))
    draw.rectangle([(GRID_SIZE // 2 - 4, 40), (GRID_SIZE // 2 + 4, 40)], fill=(50, 50, 255))
    
    return image

def create_storage():
    image = Image.new('RGBA', (GRID_SIZE, GRID_SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.rectangle([(5, 15), (GRID_SIZE - 5, GRID_SIZE - 5)], 
                   fill=(205, 175, 149), outline=(160, 120, 90), width=3)
    
    draw.rectangle([(8, 5), (GRID_SIZE - 8, 18)], 
                   fill=(139, 90, 43), outline=(101, 67, 33), width=2)
    
    draw.rectangle([(12, 20), (GRID_SIZE - 12, 35)], 
                   fill=(244, 164, 96), outline=(160, 120, 90), width=1)
    draw.rectangle([(12, 40), (GRID_SIZE - 12, 55)], 
                   fill=(244, 164, 96), outline=(160, 120, 90), width=1)
    
    draw.line([(GRID_SIZE // 2, 20), (GRID_SIZE // 2, 35)], fill=(160, 120, 90), width=2)
    draw.line([(GRID_SIZE // 2, 40), (GRID_SIZE // 2, 55)], fill=(160, 120, 90), width=2)
    
    return image

def create_ground():
    import random
    image = Image.new('RGBA', (GRID_SIZE, GRID_SIZE), MARS_DARK)
    draw = ImageDraw.Draw(image)
    
    for _ in range(20):
        x = random.randint(0, GRID_SIZE - 1)
        y = random.randint(0, GRID_SIZE - 1)
        size = random.randint(2, 5)
        color = MARS_LIGHT if random.random() > 0.5 else MARS_RED
        draw.ellipse([(x, y), (x + size, y + size)], fill=color)
    
    return image

def create_mars_ground():
    import random
    random.seed(42)
    
    image = Image.new('RGBA', (GRID_SIZE, GRID_SIZE), (180, 80, 40))
    draw = ImageDraw.Draw(image)
    
    for _ in range(30):
        x = random.randint(0, GRID_SIZE - 1)
        y = random.randint(0, GRID_SIZE - 1)
        size = random.randint(1, 4)
        colors = [(200, 100, 50), (160, 60, 30), (190, 90, 45), (170, 70, 35)]
        color = random.choice(colors)
        draw.ellipse([(x, y), (x + size, y + size)], fill=color)
    
    for _ in range(10):
        x = random.randint(0, GRID_SIZE - 1)
        y = random.randint(0, GRID_SIZE - 1)
        width = random.randint(3, 8)
        height = random.randint(2, 4)
        color = (140, 50, 25)
        draw.ellipse([(x, y), (x + width, y + height)], fill=color)
    
    return image

def create_worker():
    image = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.ellipse([(10, 4), (22, 16)], fill=(255, 228, 196), outline=(210, 180, 140), width=2)
    
    draw.rectangle([(8, 18), (24, 28)], fill=(65, 105, 225), outline=(30, 60, 180), width=1)
    
    draw.line([(8, 22), (4, 26)], fill=(65, 105, 225), width=3)
    draw.line([(24, 22), (28, 26)], fill=(65, 105, 225), width=3)
    
    draw.line([(12, 28), (12, 32)], fill=(50, 50, 150), width=3)
    draw.line([(20, 28), (20, 32)], fill=(50, 50, 150), width=3)
    
    draw.rectangle([(8, 2), (24, 10)], fill=(200, 200, 255), outline=(150, 150, 200), width=1)
    draw.ellipse([(12, 6), (20, 12)], fill=(100, 180, 255), outline=(50, 150, 230), width=1)
    
    return image

def create_mineral():
    image = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.polygon([(16, 4), (28, 12), (28, 24), (16, 32), (4, 24), (4, 12)], 
                 fill=(192, 192, 192), outline=(128, 128, 128), width=2)
    
    draw.polygon([(16, 8), (24, 14), (24, 22), (16, 28), (8, 22), (8, 14)], 
                 fill=(211, 211, 211), outline=(169, 169, 169), width=1)
    
    draw.polygon([(12, 10), (18, 12), (16, 18), (10, 16)], 
                 fill=(255, 255, 255), outline=(200, 200, 200), width=1)
    
    return image

def create_meteor():
    image = Image.new('RGBA', (48, 48), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.ellipse([(8, 8), (40, 40)], fill=(100, 100, 100), outline=(60, 60, 60), width=3)
    
    draw.ellipse([(12, 12), (22, 22)], fill=(80, 80, 80), outline=(50, 50, 50), width=1)
    draw.ellipse([(28, 18), (36, 26)], fill=(80, 80, 80), outline=(50, 50, 50), width=1)
    draw.ellipse([(16, 28), (28, 38)], fill=(80, 80, 80), outline=(50, 50, 50), width=1)
    
    draw.polygon([(4, 4), (10, 10), (6, 12)], fill=(255, 100, 50), outline=(255, 60, 0), width=1)
    draw.polygon([(40, 4), (34, 10), (38, 12)], fill=(255, 100, 50), outline=(255, 60, 0), width=1)
    draw.polygon([(4, 44), (10, 38), (6, 36)], fill=(255, 100, 50), outline=(255, 60, 0), width=1)
    draw.polygon([(40, 44), (34, 38), (38, 36)], fill=(255, 100, 50), outline=(255, 60, 0), width=1)
    
    return image

def create_button(width, height, color, hover_color, text, text_color=(255, 255, 255)):
    image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.rectangle([(0, 0), (width - 1, height - 1)], fill=color, outline=(0, 0, 0), width=2)
    
    draw.rectangle([(2, 2), (width - 3, height - 3)], fill=color)
    
    try:
        font = ImageFont.truetype("arial.ttf", 16)
    except:
        font = ImageFont.load_default()
    
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    text_x = (width - text_width) // 2
    text_y = (height - text_height) // 2
    
    draw.text((text_x, text_y), text, fill=text_color, font=font)
    
    return image

def create_resource_icons():
    icons = {}
    
    icon = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(icon)
    draw.ellipse([(4, 4), (28, 28)], fill=(135, 206, 250), outline=(65, 105, 225), width=2)
    draw.text((10, 8), "O2", fill=(255, 255, 255), font=ImageFont.load_default())
    icons['oxygen'] = icon
    
    icon = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(icon)
    draw.polygon([(16, 4), (24, 16), (18, 16), (18, 28), (14, 28), (14, 16), (8, 16)], 
                 fill=(255, 255, 0), outline=(255, 200, 0), width=2)
    icons['power'] = icon
    
    icon = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(icon)
    draw.polygon([(16, 4), (28, 12), (28, 24), (16, 32), (4, 24), (4, 12)], 
                 fill=(192, 192, 192), outline=(128, 128, 128), width=2)
    icons['minerals'] = icon
    
    icon = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(icon)
    draw.ellipse([(8, 8), (24, 24)], fill=(255, 215, 0), outline=(218, 165, 32), width=2)
    draw.text((12, 12), "$", fill=(255, 255, 255), font=ImageFont.load_default())
    icons['credits'] = icon
    
    return icons

def generate_all_assets():
    ensure_assets_dir()
    
    print("正在生成建筑素材...")
    
    habitat = create_habitat()
    habitat.save(os.path.join(ASSETS_DIR, 'habitat.png'))
    print("  - habitat.png")
    
    mine = create_mine()
    mine.save(os.path.join(ASSETS_DIR, 'mine.png'))
    print("  - mine.png")
    
    power_plant = create_power_plant()
    power_plant.save(os.path.join(ASSETS_DIR, 'power_plant.png'))
    print("  - power_plant.png")
    
    lab = create_lab()
    lab.save(os.path.join(ASSETS_DIR, 'lab.png'))
    print("  - lab.png")
    
    storage = create_storage()
    storage.save(os.path.join(ASSETS_DIR, 'storage.png'))
    print("  - storage.png")
    
    print("\n正在生成地表素材...")
    mars_ground = create_mars_ground()
    mars_ground.save(os.path.join(ASSETS_DIR, 'mars_ground.png'))
    print("  - mars_ground.png")
    
    print("\n正在生成单位素材...")
    worker = create_worker()
    worker.save(os.path.join(ASSETS_DIR, 'worker.png'))
    print("  - worker.png")
    
    mineral = create_mineral()
    mineral.save(os.path.join(ASSETS_DIR, 'mineral.png'))
    print("  - mineral.png")
    
    meteor = create_meteor()
    meteor.save(os.path.join(ASSETS_DIR, 'meteor.png'))
    print("  - meteor.png")
    
    print("\n正在生成按钮素材...")
    buttons = [
        ('build_habitat', '建造栖息地', (70, 130, 180)),
        ('build_mine', '建造矿场', (139, 69, 19)),
        ('build_power', '建造电厂', (100, 100, 100)),
        ('build_lab', '建造实验室', (220, 220, 220)),
        ('build_storage', '建造仓库', (205, 175, 149)),
        ('next_day', '下一天', (0, 150, 0)),
        ('assign_worker', '分配工人', (255, 165, 0)),
        ('research', '研究科技', (138, 43, 226)),
    ]
    
    for name, text, color in buttons:
        btn = create_button(140, 40, color, (color[0] + 30, color[1] + 30, color[2] + 30), text)
        btn.save(os.path.join(ASSETS_DIR, f'{name}_btn.png'))
        print(f"  - {name}_btn.png")
    
    btn_disabled = create_button(140, 40, (100, 100, 100), (120, 120, 120), "不可用", (150, 150, 150))
    btn_disabled.save(os.path.join(ASSETS_DIR, 'disabled_btn.png'))
    print("  - disabled_btn.png")
    
    print("\n正在生成资源图标...")
    icons = create_resource_icons()
    for name, icon in icons.items():
        icon.save(os.path.join(ASSETS_DIR, f'{name}_icon.png'))
        print(f"  - {name}_icon.png")
    
    print("\n所有素材生成完成！")
    print(f"素材目录: {ASSETS_DIR}")

if __name__ == "__main__":
    generate_all_assets()
