import unittest
from io import BytesIO

from PIL import Image

from desktop_cat.rendering import coats, render, tails, turn
from desktop_cat.rendering.front_sit import front_sit, front_sit_loop
from desktop_cat.rendering.gifs import FRONT_SIT, save_gif


class FrontSitTests(unittest.TestCase):
    def test_hips_settle_without_overshooting(self):
        frames = [front_sit(i) for i in range(9)]
        # Measure the side opposite the sweeping tail.
        for y in (56, 64, 68, 80):
            edges = [f.crop((0, y, 48, y+1)).getbbox()[0] for f in frames]
            self.assertEqual(edges, sorted(edges, reverse=True))
            self.assertEqual(edges[0], edges[2])
            self.assertEqual(edges[-2], edges[-1])

    def test_turn_to_sit(self):
        for coat in coats:
            for style in (1, 2):
                with self.subTest(coat=coat, style=style):
                    options = dict(coat=coat, tail=list(tails(coat))[-1], style=style,
                                   left="Blue", right="Amber")
                    frames = [front_sit(i, **options) for i in range(9)]
                    for side in ("Left", "Right"):
                        self.assertEqual(frames[0], turn(4, side, **options))
                    self.assertEqual(frames[-1], render(**options, facing="Front", pose="Sitting"))
                    self.assertEqual(len({f.tobytes() for f in frames}), 9)
                    for f in frames:
                        self.assertEqual((f.mode, f.size), ("RGBA", (96, 96)))
                        self.assertEqual({v for _, v in f.getchannel("A").getcolors()}, {0, 255})
                        self.assertEqual(f.getbbox()[3], 90)
                        for x in (40, 56):
                            self.assertEqual(f.getpixel((x, 89))[3], 255)

    def test_rise_and_export(self):
        loop = list(front_sit_loop(coat="White", left="Blue"))
        self.assertEqual(len(loop), 16)
        self.assertEqual(loop[1:8], loop[:8:-1])
        data = BytesIO()
        save_gif(data, FRONT_SIT, coat="White", left="Blue")
        with Image.open(data) as gif:
            self.assertEqual(gif.n_frames, len(loop))
            self.assertEqual(gif.info["loop"], 0)
            for i, (_, delay) in enumerate(loop):
                gif.seek(i)
                self.assertEqual(gif.info["duration"], delay)

    def test_invalid_frame(self):
        for frame in (-1, 9, 1.5):
            with self.assertRaises(ValueError):
                front_sit(frame)
