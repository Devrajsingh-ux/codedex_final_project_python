
from PIL import Image, ImageDraw
import random

frames = []
width, height = 300, 300
num_frames = 30

def draw_gradient(draw, width, height):
    for y in range(height):
        r = int(255 * y / height)
        g = int(128 + 127 * y / height)
        b = int(255 - 255 * y / height)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

for i in range(num_frames):
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    # Gradient background
    draw_gradient(draw, width, height)
    # Moving ball with color change
    x = 40 + i * 7
    y = 80 + int(60 * (1 + random.uniform(-0.2, 0.2)) * abs((i % 15) - 7))
    r = 35
    ball_color = (255 - i * 8, 50 + i * 6, 120 + i * 4)
    draw.ellipse((x - r, y - r, x + r, y + r), fill=ball_color, outline='black', width=3)
    # Sparkles
    for _ in range(10):
        sx = random.randint(0, width)
        sy = random.randint(0, height)
        draw.ellipse((sx, sy, sx + 4, sy + 4), fill=(255, 255, 255, 128))
    frames.append(img)

frames[0].save('amazing_gif.gif', format='GIF', append_images=frames[1:],
               save_all=True, duration=80, loop=0)
print('GIF created: amazing_gif.gif')
