import os
import re

svg_folder_outline = os.path.join(os.path.dirname(__file__), "white")  # folder where all your SVGs are

new_color = "#FFFFFF"      # use "#00aa00" or "rgb(0,170,0)" for fixed color

        
for filename in os.listdir(svg_folder_outline):
    if filename.endswith(".svg"):
        path = os.path.join(svg_folder_outline, filename)
        
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        
        # replace any stroke="..." with stroke="new_color"
        new_content = re.sub(r'stroke="[^"]*"', f'stroke="{new_color}"', content)
        
        # if no stroke exists, inject it in <path ...>
        if 'stroke=' not in new_content:
            new_content = re.sub(r'(<path[^>]+)', r'\1 stroke="' + new_color + '"', new_content)
        
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated {filename} -> {new_color}")
