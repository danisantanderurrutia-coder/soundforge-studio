import json

with open('/Users/danielsantander/Documents/caldero_freja/images_data.js', 'r', encoding='utf-8') as f:
    content = f.read()
    json_str = content.replace('const ARCANO_IMAGES = ', '').rstrip(';').strip()
    images = json.loads(json_str)

with open('/Users/danielsantander/Documents/caldero_freja/template.html', 'r', encoding='utf-8') as f:
    tmpl = f.read()

tmpl = tmpl.replace("__IMG_FREJA__", images['freja_avatar'])
tmpl = tmpl.replace("__IMG_DRAGON__", images['arcano_dragon'])
tmpl = tmpl.replace("__IMG_READING__", images['arcano_reading'])
tmpl = tmpl.replace("__IMG_SIGIL__", images['arcano_sigil'])
tmpl = tmpl.replace("__IMG_TOWER__", images['arcano_tower_window'])

with open('/Users/danielsantander/Documents/caldero_freja/index.html', 'w', encoding='utf-8') as f:
    f.write(tmpl)

with open('/Users/danielsantander/.gemini/antigravity/brain/eecbb917-aa35-4739-8c47-8c896496d32e/caldero_freja.html', 'w', encoding='utf-8') as f:
    f.write(tmpl)

print("SUCCESS: Generated index.html and caldero_freja.html via template replacement!")
