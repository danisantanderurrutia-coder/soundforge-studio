import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

size = 1024
img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# 1. Background Apple Squircle
# macOS app icon squircle shape
margin = 40
corner_radius = 210

# Outer squircle shadow
shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
sdraw = ImageDraw.Draw(shadow)
sdraw.rounded_rectangle([margin, margin + 20, size - margin, size - margin + 20], radius=corner_radius, fill=(0, 0, 0, 160))
shadow = shadow.filter(ImageFilter.GaussianBlur(25))
img.paste(shadow, (0, 0), shadow)

# Main background squircle
# Dark brushed titanium & dark navy gradient
bg_mask = Image.new("L", (size, size), 0)
bdraw = ImageDraw.Draw(bg_mask)
bdraw.rounded_rectangle([margin, margin, size - margin, size - margin], radius=corner_radius, fill=255)

bg_gradient = Image.new("RGBA", (size, size), (10, 14, 22, 255))
bg_draw = ImageDraw.Draw(bg_gradient)
for y in range(margin, size - margin):
    ratio = (y - margin) / (size - 2 * margin)
    r = int(18 + 12 * (1 - ratio))
    g = int(22 + 8 * (1 - ratio))
    b = int(32 + 25 * (1 - ratio))
    bg_draw.line([(margin, y), (size - margin, y)], fill=(r, g, b, 255))

img.paste(bg_gradient, (0, 0), bg_mask)

# Squircle border stroke
draw.rounded_rectangle([margin, margin, size - margin, size - margin], radius=corner_radius, outline=(70, 85, 115, 180), width=4)

# 2. Central Vinyl Disc with grooves
center_x, center_y = size // 2, size // 2 - 20
vinyl_radius = 360

# Vinyl shadow
v_shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
vs_draw = ImageDraw.Draw(v_shadow)
vs_draw.ellipse([center_x - vinyl_radius, center_y - vinyl_radius + 15, center_x + vinyl_radius, center_y + vinyl_radius + 15], fill=(0, 0, 0, 200))
v_shadow = v_shadow.filter(ImageFilter.GaussianBlur(18))
img.paste(v_shadow, (0, 0), v_shadow)

# Vinyl body
draw.ellipse([center_x - vinyl_radius, center_y - vinyl_radius, center_x + vinyl_radius, center_y + vinyl_radius], fill=(12, 14, 18, 255), outline=(45, 55, 75, 255), width=3)

# Concentric grooves
for r in range(160, vinyl_radius - 10, 8):
    alpha = 40 + int(30 * math.sin(r * 0.2))
    draw.ellipse([center_x - r, center_y - r, center_x + r, center_y + r], outline=(60, 75, 100, alpha), width=1)

# Glowing sheen reflection arcs
sheen = Image.new("RGBA", (size, size), (0, 0, 0, 0))
sh_draw = ImageDraw.Draw(sheen)
for angle in range(-45, 15):
    rad = math.radians(angle)
    x1 = center_x + int(math.cos(rad) * 160)
    y1 = center_y + int(math.sin(rad) * 160)
    x2 = center_x + int(math.cos(rad) * vinyl_radius)
    y2 = center_y + int(math.sin(rad) * vinyl_radius)
    sh_draw.line([(x1, y1), (x2, y2)], fill=(0, 245, 212, 28), width=3)

for angle in range(135, 195):
    rad = math.radians(angle)
    x1 = center_x + int(math.cos(rad) * 160)
    y1 = center_y + int(math.sin(rad) * 160)
    x2 = center_x + int(math.cos(rad) * vinyl_radius)
    y2 = center_y + int(math.sin(rad) * vinyl_radius)
    sh_draw.line([(x1, y1), (x2, y2)], fill=(255, 183, 3, 28), width=3)

sheen = sheen.filter(ImageFilter.GaussianBlur(4))
img.paste(sheen, (0, 0), sheen)

# 3. Vinyl Center Gold Label
label_radius = 145
draw.ellipse([center_x - label_radius, center_y - label_radius, center_x + label_radius, center_y + label_radius], fill=(25, 18, 10, 255), outline=(255, 183, 3, 220), width=4)

# Golden gradient ring
for r in range(120, label_radius):
    ratio = (r - 120) / 25
    draw.ellipse([center_x - r, center_y - r, center_x + r, center_y + r], outline=(int(255 * ratio), int(140 * ratio), 0, int(80 * ratio)), width=1)

# 4. Neon Audio Waveform / Lightning crest in center
# Wave bars
wave_bars = [35, 60, 95, 140, 110, 155, 90, 65, 40]
bar_w = 12
spacing = 16
total_w = len(wave_bars) * (bar_w + spacing) - spacing
start_x = center_x - total_w // 2

glow_layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
gdraw = ImageDraw.Draw(glow_layer)

for i, h in enumerate(wave_bars):
    bx = start_x + i * (bar_w + spacing)
    by1 = center_y - h // 2
    by2 = center_y + h // 2
    # Cyan to amber gradient
    if i < 4:
        col = (0, 245, 212, 255)
    elif i == 4:
        col = (255, 255, 255, 255)
    else:
        col = (255, 183, 3, 255)
    
    gdraw.rounded_rectangle([bx, by1, bx + bar_w, by2], radius=6, fill=col)

glow_blur = glow_layer.filter(ImageFilter.GaussianBlur(12))
img.paste(glow_blur, (0, 0), glow_blur)
img.paste(glow_layer, (0, 0), glow_layer)

# Center spindle hole
draw.ellipse([center_x - 18, center_y - 18, center_x + 18, center_y + 18], fill=(5, 5, 8, 255), outline=(120, 140, 170, 255), width=3)

# 5. Lower MPC 4-pad backlit array (embedded inside icon)
pad_y = size - margin - 150
pad_size = 90
pad_gap = 26
pads_total_w = 4 * pad_size + 3 * pad_gap
pad_start_x = (size - pads_total_w) // 2
pad_colors = [
    (255, 84, 0, 240),   # 808 Orange
    (255, 42, 133, 240),  # Snare Pink
    (0, 245, 212, 240),   # Hat Cyan
    (255, 183, 3, 240)    # Chop Gold
]

for idx in range(4):
    px = pad_start_x + idx * (pad_size + pad_gap)
    # Pad shadow
    draw.rounded_rectangle([px, pad_y + 4, px + pad_size, pad_y + pad_size + 4], radius=16, fill=(0, 0, 0, 180))
    # Pad base
    draw.rounded_rectangle([px, pad_y, px + pad_size, pad_y + pad_size], radius=16, fill=(24, 30, 42, 255), outline=pad_colors[idx], width=3)
    # Pad LED center
    draw.rounded_rectangle([px + 14, pad_y + 14, px + pad_size - 14, pad_y + pad_size - 14], radius=10, fill=pad_colors[idx])

# Save master PNG
output_png = "/Users/danielsantander/Documents/caldero_freja/soundforge_icon.png"
img.save(output_png, "PNG")
print("Saved 1024x1024 icon to", output_png)
