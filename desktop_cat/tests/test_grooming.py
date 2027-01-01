import unittest
from io import BytesIO

from PIL import Image

from desktop_cat.rendering import coats, render, tails
from desktop_cat.rendering.gifs import GROOMING, save_gif
from desktop_cat.rendering.grooming import lick_paw


class GroomingTests(unittest.TestCase):
    def test_seated_loop(self):
        for coat in coats:
            for style in (1, 2):
                with self.subTest(coat=coat, style=style):
                    options = dict(coat=coat, style=style, tail=list(tails(coat))[-1],
                                   left="Blue", right="Amber")
                    idle = render(**options, pose="Sitting", facing="Front")
                    frames = [lick_paw(i, **options) for i in range(8)]
                    self.assertEqual(frames[0], idle)
                    self.assertEqual(frames[-1], idle)
                    for frame in frames:
                        self.assertEqual((frame.size, frame.mode), ((96, 96), "RGBA"))
                        self.assertEqual(frame.getbbox()[3], 90)
                        self.assertEqual(set(frame.getchannel("A").getdata()), {0, 255})
                        self.assertEqual(frame.crop((34, 80, 47, 90)), idle.crop((34, 80, 47, 90)))
                    self.assertEqual([i for i, frame in enumerate(frames)
                                      if frame.getpixel((52, 47)) == (255, 135, 147, 255)], [3, 5])

    def test_front_only_export(self):
        outputs = []
        for facing in ("Left", "Right"):
            data = BytesIO()
            save_gif(data, GROOMING, facing, coat="Black")
            outputs.append(data.getvalue())
            with Image.open(data) as gif:
                self.assertEqual((gif.n_frames, gif.info["loop"]), (8, 0))
        self.assertEqual(*outputs)

    def test_invalid_frame(self):
        for frame in (-1, 8, 1.5):
            with self.assertRaises(ValueError):
                lick_paw(frame)
