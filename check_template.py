import re
with open('/Users/danielsantander/Documents/caldero_freja/build_hardware_studio.py') as f:
    code = f.read()
print("Has mpc-pad:", "mpc-pad" in code)
print("Has studioOscilloscope:", "studioOscilloscope" in code)
