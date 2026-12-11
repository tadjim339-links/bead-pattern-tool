# Bead Pattern Tool

A Python tool that converts images into fuse bead / perler style color grids with brand color matching and CSV export.

## Features

- **Image to bead grid** — resizes any image to a bead grid
- **Brand color matching** — snaps each pixel to the nearest color in the palette
- **CSV output** — exports color counts for shopping lists

## Quick start

```bash
pip install -r requirements.txt
python bead_pattern_tool.py input.png --colors hama --output counts.csv
```

## Links

- [FuseBeadPatterns — Digital perler bead patterns for makers](https://fusebeadpatterns.com/)
- [Photo to Pattern Converter](https://fusebeadpatterns.com/en/tools/photo-to-pattern/)
- [Browse printable patterns by category](https://fusebeadpatterns.com/en/categories/)

## License

MIT
