import unittest
from PIL import Image, ImageColor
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

    def test_sitting(self):
        for coat, colors in coats.items():
            for tail in tails(coat):
                for style in ((1, 2) if len(colors) > 1 else (1,)):
                    for left in eyes:
                        for right in eyes:
                            args = (coat, left, right, tail, style)
                            with self.subTest(args=args):
                                a = render(*args, pose="Sitting")
                                b = render(*args, facing="Left", pose="Sitting")
                                self.assertEqual(a.size, (96, 96))
                                self.assertEqual(a.mode, "RGBA")
                                self.assertEqual(a.getbbox()[3], 90)
                                self.assertEqual(set(a.getchannel("A").getdata()), {0, 255})
                                swapped = render(coat, right, left, tail, style, pose="Sitting")
                                self.assertEqual(b, swapped.transpose(Image.Transpose.FLIP_LEFT_RIGHT))

    def test_sitting_eyes_stay_on_cats_own_sides(self):
        for facing, amber_x, blue_x in (("Right", 53, 72), ("Left", 23, 42)):
            cat = render(left="Blue", right="Amber", facing=facing, pose="Sitting")
            for x, color in ((amber_x, "Amber"), (blue_x, "Blue")):
                self.assertEqual(cat.getpixel((x, 34)),
                                 ImageColor.getcolor(eyes[color][1], "RGBA"))

    def test_sitting_paws_are_staggered(self):
        alpha = render(pose="Sitting").getchannel("A")
        self.assertEqual([alpha.crop((x, 0, x + 1, 96)).getbbox()[3] - 1
                          for x in (42, 56, 69)], [87, 89, 87])

    def test_unknown_pose(self):
        with self.assertRaises(ValueError):
            render(pose="Flying")

    def test_classic_nape_matches_cheek(self):
        for coat in ("Black and white", "Calico"):
            sprite = render(coat)
            self.assertEqual(sprite.getpixel((54, 30)), sprite.getpixel((55, 30)), coat)

    def test_invalid_tail(self):
        with self.assertRaises(ValueError):
            render("Ginger", tail="Black solid")
