import unittest
from io import BytesIO

from PIL import Image, ImageChops

from desktop_cat.rendering import coats, render
from desktop_cat.rendering.blink import BLINK_MS, slow_blink
from desktop_cat.rendering.gifs import BLINK, save_gif


class BlinkTests(unittest.TestCase):
    def test_only_eyes_move(self):
        for coat in coats:
            options = dict(coat=coat, left="Amber", right="Blue")
            idle = render(**options, pose="Sitting", facing="Front")
            frames = [slow_blink(i, **options) for i in range(5)]
            self.assertEqual(frames[0], idle)
            self.assertEqual(frames[4], idle)
            self.assertEqual(frames[1], frames[3])
            self.assertEqual(len({f.tobytes() for f in frames}), 3)
            for frame in frames:
                self.assertEqual(frame.getchannel("A"), idle.getchannel("A"))
                diff = ImageChops.difference(frame.convert("RGB"), idle.convert("RGB"))
                for x in (39, 57):
                    diff.paste("black", (x-4, 23, x+5, 32))
                self.assertIsNone(diff.getbbox())

    def test_half_closed_eye_colors(self):
        base = slow_blink(1)
        for side, x in (("left", 57), ("right", 39)):
            options = dict(left="Green", right="Green")
            options[side] = "Amber"
            changed = slow_blink(1, **options)
            box = ImageChops.difference(base.convert("RGB"), changed.convert("RGB")).getbbox()
            self.assertGreaterEqual(box[0], x-4)
            self.assertLessEqual(box[2], x+5)

    def test_timing(self):
        self.assertEqual(sum(BLINK_MS[1:4]), 280)
        data = BytesIO()
        save_gif(data, BLINK, facing="Left")
        with Image.open(data) as gif:
            self.assertEqual(gif.n_frames, len(BLINK_MS))
            for i, delay in enumerate(BLINK_MS):
                gif.seek(i)
                self.assertEqual(gif.info["duration"], delay)
