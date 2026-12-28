import unittest

from desktop_cat.rendering import coats, render, turn
from desktop_cat.rendering.patrol import patrol


class TurnTests(unittest.TestCase):
    def test_approved_poses_and_bounds(self):
        for coat in coats:
            for start, end in [('Left', 'Right'), ('Right', 'Left')]:
                options = dict(coat=coat, left='Blue', right='Amber', style=2)
                frames = [turn(i, start, **options) for i in range(9)]
                for i, direction in [(0, start), (4, 'Front'), (8, end)]:
                    self.assertEqual(frames[i], render(facing=direction, **options))
                self.assertEqual(len({im.tobytes() for im in frames}), 9)
                for im in frames:
                    self.assertEqual((im.mode, im.size), ('RGBA', (96, 96)))
                    self.assertEqual(im.getbbox()[3], 90)
                    self.assertEqual({v for _, v in im.getchannel('A').getcolors()}, {0, 255})

    def test_eye_sides(self):
        for start in ('Left', 'Right'):
            for i in range(1, 7):
                base = turn(i, start)
                for side in ('left', 'right'):
                    self.assertNotEqual(base, turn(i, start, **{'left': 'Green', 'right': 'Green', side: 'Blue'}))
            visible = 'right' if start == 'Left' else 'left'
            self.assertNotEqual(turn(7, start), turn(7, start, **{'left': 'Green', 'right': 'Green', visible: 'Blue'}))

    def test_patrol_turns_in_place(self):
        frames = list(patrol(528))
        self.assertEqual(len(frames), 162)
        for offset, x, direction in [(72, 432, 'Right'), (153, 0, 'Left')]:
            for i in range(9):
                pos, image, delay = frames[offset+i]
                self.assertEqual(pos, x)
                self.assertEqual(image, turn(i, direction))
                self.assertGreater(delay, 0)

    def test_validation(self):
        for frame, facing in [(-1, 'Left'), (9, 'Right'), (0, 'Front')]:
            with self.assertRaises(ValueError):
                turn(frame, facing)
