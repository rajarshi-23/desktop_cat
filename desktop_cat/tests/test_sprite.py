import unittest
from PIL import Image
from desktop_cat.rendering.sprite_generator import coats, eyes, tails, render


class SpriteTests(unittest.TestCase):
    def test_profiles(self):
        for coat, colors in coats.items():
            for tail in tails(coat):
                for style in ((1, 2) if len(colors) > 1 else (1,)):
                    for left in eyes:
                        for right in eyes:
                            with self.subTest(coat=coat, tail=tail, style=style, left=left, right=right):
                                args = (coat, left, right, tail, style)
                                a = render(*args)
                                b = render(*args, facing="Left")
                                for sprite in (a, b):
                                    self.assertEqual(sprite.size, (96, 96))
                                    self.assertEqual(sprite.mode, "RGBA")
                                    self.assertEqual(sprite.getbbox()[3], 90)
                                self.assertEqual(a, render(coat, right, right, tail, style))
                                self.assertEqual(b.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
                                                 render(coat, left, left, tail, style))

    def test_classic_nape_matches_cheek(self):
        for coat in ("Black and white", "Calico"):
            sprite = render(coat)
            self.assertEqual(sprite.getpixel((54, 30)), sprite.getpixel((55, 30)), coat)

    def test_invalid_tail(self):
        with self.assertRaises(ValueError):
            render("Ginger", tail="Black solid")
