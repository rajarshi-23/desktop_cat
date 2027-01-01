import random
import unittest
from io import BytesIO

from PIL import Image

from desktop_cat.rendering import coats, render, tails
from desktop_cat.rendering.blink import slow_blink
from desktop_cat.rendering.front_idle import LOOP_MS, idle_timeline
from desktop_cat.rendering.gifs import FRONT_IDLE, save_gif


class FrontIdleTests(unittest.TestCase):
    def test_independent_tracks(self):
        states = set()
        for seed in range(50):
            steps = list(idle_timeline(random.Random(seed)))
            self.assertEqual(steps[0][:3], (0, 0, 0))
            self.assertEqual(steps[-1][:3], (0, 0, 0))
            self.assertEqual(sum(step[3] for step in steps), LOOP_MS)
            self.assertTrue(all(ms > 0 and ms % 10 == 0 for *_, ms in steps))
            states.update(step[:3] for step in steps)
        self.assertIn((0, 0, 4), states)
        self.assertIn((0, 0, -4), states)
        self.assertTrue(any(blink == 2 and sway for blink, sway, ear in states))
        self.assertTrue(any(ear and sway for blink, sway, ear in states))

    def test_seated_body_and_bounds(self):
        for coat in coats:
            for tail in tails(coat):
                options = dict(coat=coat, tail=tail, left="Blue", right="Amber")
                idle = render(**options, facing="Front", pose="Sitting")
                self.assertEqual(slow_blink(0, **options), idle)
                for sign in (-1, 1):
                    f = slow_blink(1, sway=4*sign, ear=4*sign, **options)
                    self.assertEqual(f.crop((0, 44, 74, 96)), idle.crop((0, 44, 74, 96)))
                    self.assertEqual(f.getbbox()[3], 90)
                    self.assertLess(f.getbbox()[2], 96)
                    self.assertEqual({v for _, v in f.getchannel("A").getcolors()}, {0, 255})

    def test_export_duration(self):
        data = BytesIO()
        save_gif(data, FRONT_IDLE, rng=random.Random(3), coat="White", left="Blue")
        with Image.open(data) as gif:
            self.assertEqual(gif.info["loop"], 0)
            duration = 0
            for i in range(gif.n_frames):
                gif.seek(i)
                duration += gif.info["duration"]
            self.assertEqual(duration, LOOP_MS)
