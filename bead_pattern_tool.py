#!/usr/bin/env python3
"""
Bead Pattern Tool - converts images to fuse bead / perler grid patterns
with brand color matching and CSV export.
"""
from PIL import Image
import argparse
import csv
import sys
from typing import Dict, List, Tuple

# Brand color palettes
PALETTES = {
    "hama": {
        "White": (255, 255, 255),
        "Black": (0, 0, 0),
        "Red": (255, 0, 0),
        "Orange": (255, 128, 0),
        "Yellow": (255, 255, 0),
        "Green": (0, 255, 0),
        "Blue": (0, 0, 255),
        "Purple": (128, 0, 128),
        "Pink": (255, 192, 203),
        "Brown": (139, 69, 19),
        "Gray": (128, 128, 128),
        "Beige": (245, 222, 179),
    },
    "perler": {
        "White": (255, 255, 255),
        "Black": (0, 0, 0),
        "Red": (255, 0, 0),
        "Orange": (255, 128, 0),
        "Yellow": (255, 255, 0),
        "Green": (0, 255, 0),
        "Blue": (0, 0, 255),
        "Purple": (128, 0, 128),
        "Pink": (255, 192, 203),
        "Brown": (139, 69, 19),
        "Gray": (128, 128, 128),
        "Beige": (245, 222, 179),
    }
}

def rgb_to_nearest(rgb: Tuple[int, int, int], palette: Dict[str, Tuple[int, int, int]]) -> str:
    """Find the nearest color in the palette."""
    min_dist = float('inf')
    nearest = None
    for name, color in palette.items():
        dist = sum((a - b) ** 2 for a, b in zip(rgb, color))
        if dist < min_dist:
            min_dist = dist
            nearest = name
    return nearest

def main():
    parser = argparse.ArgumentParser(description="Convert image to bead pattern")
    parser.add_argument("input", help="Input image file")
    parser.add_argument("--colors", default="hama", choices=list(PALETTES.keys()), help="Color palette")
    parser.add_argument("--output", help="Output CSV file")
    parser.add_argument("--size", type=int, default=50, help="Grid size")
    args = parser.parse_args()
    
    try:
        img = Image.open(args.input)
        img = img.resize((args.size, args.size), Image.Resampling.LANCZOS)
        
        palette = PALETTES[args.colors]
        counts: Dict[str, int] = {}
        
        for y in range(args.size):
            for x in range(args.size):
                rgb = img.getpixel((x, y))[:3]
                color_name = rgb_to_nearest(rgb, palette)
                counts[color_name] = counts.get(color_name, 0) + 1
        
        if args.output:
            with open(args.output, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["color", "r", "g", "b", "count"])
                for name, count in sorted(counts.items(), key=lambda x: -x[1]):
                    r, g, b = palette[name]
                    writer.writerow([name, r, g, b, count])
            print(f"Wrote {args.output}")
        else:
            for name, count in sorted(counts.items(), key=lambda x: -x[1]):
                print(f"{name}: {count}")
                
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
