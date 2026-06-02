#!/usr/bin/env python3
"""
Auto-generate images.json from local folders.
This script scans all image folders and creates a JSON configuration file.
Run this whenever you add new images to update the gallery.
"""

import os
import json
import re
from pathlib import Path
from collections import defaultdict

# Image extensions to include
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.JPG', '.JPEG', '.PNG', '.GIF', '.WEBP'}

def natural_sort_key(text):
    """
    Create a sort key that handles natural sorting.
    Example: IMG_1, IMG_2, IMG_10 (not IMG_1, IMG_10, IMG_2)
    """
    return [int(c) if c.isdigit() else c.lower() for c in re.split(r'(\d+)', text)]

def get_image_files(directory):
    """Get all image files in a directory, sorted by name (natural sort)."""
    images = []
    
    if not os.path.isdir(directory):
        return images
    
    try:
        # Get all files and sort them naturally
        filenames = sorted(os.listdir(directory), key=natural_sort_key)
        
        for filename in filenames:
            filepath = os.path.join(directory, filename)
            if os.path.isfile(filepath):
                _, ext = os.path.splitext(filename)
                if ext in IMAGE_EXTENSIONS:
                    # Use relative path from script location
                    rel_path = os.path.join(os.path.basename(directory), filename)
                    images.append(rel_path)
    except PermissionError:
        print(f"⚠️  Permission denied accessing {directory}")
    
    return images

def generate_images_json():
    """Generate images.json from local folders."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    galleries = {}
    
    # Scan all subdirectories for images (sorted naturally)
    all_items = sorted(os.listdir(script_dir), key=natural_sort_key)
    
    for item in all_items:
        item_path = os.path.join(script_dir, item)
        
        # Skip hidden files, .git, and the script itself
        if item.startswith('.') or item.endswith('.py') or item.endswith('.html') or item.endswith('.json') or item.endswith('.md'):
            continue
        
        if os.path.isdir(item_path):
            images = get_image_files(item_path)
            
            if images:
                # Capitalize folder name for display
                display_name = item.replace('_', ' ').title()
                galleries[display_name] = images
                print(f"✓ {display_name}: {len(images)} images")
    
    if not galleries:
        print("❌ No images found in any folders!")
        return False
    
    # Generate JSON file
    output_file = os.path.join(script_dir, 'images.json')
    
    with open(output_file, 'w') as f:
        json.dump(galleries, f, indent=2)
    
    # Also generate embedded version for local file:// access
    embed_html_file = os.path.join(script_dir, 'index.html')
    if os.path.exists(embed_html_file):
        # Format galleries nicely for embedding
        js_code = "const embeddedImages = {\n"
        for name, images in galleries.items():
            js_code += f'            "{name}": [\n'
            for img in images:
                js_code += f'                "{img}",\n'
            js_code = js_code.rstrip(',\n') + '\n'
            js_code += '            ],\n'
        js_code = js_code.rstrip(',\n') + '\n        };\n'
        
        with open(embed_html_file, 'r') as f:
            html_content = f.read()
        
        # Find the embedded images constant and replace it
        import re
        pattern = r'const embeddedImages = \{[^}]*\};'
        
        if re.search(pattern, html_content, re.DOTALL):
            new_html = re.sub(pattern, js_code.rstrip() + ';', html_content, count=1, flags=re.DOTALL)
            with open(embed_html_file, 'w') as f:
                f.write(new_html)
            print(f"✓ Updated embedded images in index.html")
        else:
            print(f"⚠️  Could not find embedded images pattern in HTML")
    
    print(f"\n✅ Successfully generated {output_file}")
    print(f"Total galleries: {len(galleries)}")
    print(f"Total images: {sum(len(imgs) for imgs in galleries.values())}")
    
    return True

if __name__ == "__main__":
    generate_images_json()
