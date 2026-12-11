#!/usr/bin/env python3
"""Tests for bead_pattern_tool.py"""
import unittest
from bead_pattern_tool import rgb_to_nearest, PALETTES

class TestBeadPatternTool(unittest.TestCase):
    def test_palette_exists(self):
        self.assertIn("hama", PALETTES)
        self.assertIn("perler", PALETTES)
    
    def test_rgb_to_nearest(self):
        palette = PALETTES["hama"]
        # Pure red should map to Red
        self.assertEqual(rgb_to_nearest((255, 0, 0), palette), "Red")
        # Pure white should map to White
        self.assertEqual(rgb_to_nearest((255, 255, 255), palette), "White")
    
    def test_color_count(self):
        # Just verify the function doesn't crash
        palette = PALETTES["perler"]
        result = rgb_to_nearest((128, 128, 128), palette)
        self.assertIsInstance(result, str)

if __name__ == "__main__":
    unittest.main()
