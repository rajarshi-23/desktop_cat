import unittest

from PIL import Image

from desktop_cat.rendering import coats, motion, render
from desktop_cat.rendering.motion import STEP, foot


class MotionTests(unittest.TestCase):
    def test_ground_contact_across_wrap(self):
        for hind in (False, True):
            for far in (False, True):
                contacts = 0
                for frame in range(6):
                    x, lift = foot(frame, hind, far)
                    next_x, next_lift = foot((frame + 1) % 6, hind, far)
                    if lift == next_lift == 0:
                        self.assertEqual(x, STEP + next_x)
                        contacts += 1
                self.assertEqual(contacts, 3)

    def test_walk_and_fold(self):
        for coat in coats:
            for style in (1, 2):
                for action, count in [('Walk', 6), ('Sit', 5)]:
                    frames = set()
                    for f in range(count):
                        cat = motion(action, f, coat=coat, style=style)
                        self.assertEqual(cat.mode, 'RGBA')
                        self.assertEqual(cat.size, (96, 96))
                        self.assertEqual(cat.getbbox()[3], 90)
                        self.assertEqual(len(cat.getchannel('A').getcolors()), 2)
                        mirror = motion(action, f, coat=coat, style=style, facing='Left')
                        self.assertEqual(mirror, cat.transpose(Image.Transpose.FLIP_LEFT_RIGHT))
                        frames.add(cat.tobytes())
                    self.assertEqual(len(frames), count)

    def test_endpoints_and_idle(self):
        for facing in ('Left', 'Right'):
            for f, pose in [(0, 'Standing'), (4, 'Sitting')]:
                options = dict(left='Blue', right='Amber', facing=facing)
                idle = render(pose=pose, **options)
                self.assertEqual(motion('Sit', f, **options), idle)
                self.assertNotEqual(motion(pose, blink=True, **options), idle)
                self.assertNotEqual(motion(pose, sway=4, **options), idle)

    def test_eye_choice_and_independent_images(self):
        for facing, eye in [('Left', 'Blue'), ('Right', 'Amber')]:
            cat = motion('Walk', left='Blue', right='Amber', facing=facing)
            self.assertEqual(cat, motion('Walk', left=eye, facing=facing))
            cat.putpixel((0, 0), (255, 255, 255, 255))
            self.assertEqual(motion('Walk', facing=facing, left=eye).getpixel((0, 0))[3], 0)

    def test_invalid_choices(self):
        for options in [dict(frame=6), dict(frame=-1), dict(facing='Front'),
                        dict(tail='Black solid'), dict(sway=5)]:
            with self.assertRaises(ValueError):
                motion('Walk', **options)
