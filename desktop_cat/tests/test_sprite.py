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

    def test_straight_views(self):
        for pose in ("Standing", "Sitting"):
            for coat, colors in coats.items():
                for tail in tails(coat):
                    for style in ((1, 2) if len(colors) > 1 else (1,)):
                        for facing in ("Front", "Back"):
                            with self.subTest(pose=pose, coat=coat, tail=tail, style=style, facing=facing):
                                sprite = render(coat, "Blue", "Amber", tail, style, facing, pose)
                                self.assertEqual(sprite.size, (96, 96))
                                self.assertEqual(sprite.mode, "RGBA")
                                self.assertEqual(sprite.getbbox()[3], 90)
                                self.assertEqual(set(sprite.getchannel("A").getdata()), {0, 255})
                                if facing == "Back":
                                    self.assertEqual(sprite, render(coat, "Green", "Green", tail,
                                                                   style, facing, pose))

    def test_shared_eyes(self):
        for color in eyes:
            standing = render(left=color)
            sitting = render(left=color, pose="Sitting")
            self.assertEqual(standing.crop((74, 21, 83, 30)), sitting.crop((64, 26, 73, 35)))
            for pose, y in (("Sitting", 27), ("Standing", 40)):
                front = render(left="Blue", right=color, facing="Front", pose=pose)
                for x, eye in ((39, color), (57, "Blue")):
                    self.assertEqual(front.getpixel((x, y+4)),
                                     ImageColor.getcolor(eyes[eye][1], "RGBA"))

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

    def test_classic_seated_back_matches_nape(self):
        for coat in ("Black and white", "Calico"):
            for facing, x in (("Right", 45), ("Left", 50)):
                with self.subTest(coat=coat, facing=facing):
                    cat = render(coat, pose="Sitting", facing=facing)
                    self.assertEqual(cat.getpixel((x, 33)), cat.getpixel((x, 34)))

    def test_invalid_tail(self):
        with self.assertRaises(ValueError):
            render("Ginger", tail="Black solid")
