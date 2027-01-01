import unittest
from unittest.mock import patch
from io import BytesIO

from PIL import Image

from desktop_cat.rendering import coats, render, tails
from desktop_cat.rendering.gifs import YAWN, save_gif
from desktop_cat.rendering.yawn import yawn


class YawnTests(unittest.TestCase):
    def test_ear_flick_during_recovery(self):
        for coat in coats:
            idle = render(coat=coat, pose="Sitting", facing="Front")
            for i, offset in enumerate((0, 1, 0, -2, -3, -2, 0, 2, 0)):
                for side, target in (("Left", 52), ("Right", 22)):
                    frame = yawn(i, coat=coat, ear_side=side)
                    for x in (22, 52):
                        ear = frame.crop((x, 4+offset, x+23, 19+offset))
                        moved = ear != idle.crop((x, 4, x+23, 19))
                        self.assertEqual(moved, x == target and i in (5, 6, 7))

    def test_choose_once_per_export(self):
        for side in ("Left", "Right"):
            chosen, fixed = BytesIO(), BytesIO()
            with patch("desktop_cat.rendering.gifs.choose_ear", return_value=side) as choose:
                save_gif(chosen, YAWN)
                choose.assert_called_once_with()
            save_gif(fixed, YAWN, ear_side=side)
            self.assertEqual(chosen.getvalue(), fixed.getvalue())

    def test_seated_yawn(self):
        for coat in coats:
            for style in (1, 2):
                with self.subTest(coat=coat, style=style):
                    options = dict(coat=coat, style=style, tail=list(tails(coat))[-1],
                                   left="Amber", right="Blue")
                    idle = render(**options, pose="Sitting", facing="Front")
                    frames = [yawn(i, **options) for i in range(9)]
                    self.assertEqual(frames[0], idle)
                    self.assertEqual(frames[-1], idle)
                    for frame in frames:
                        self.assertEqual((frame.size, frame.mode), ((96, 96), "RGBA"))
                        self.assertEqual(frame.getbbox()[3], 90)
                        self.assertGreater(frame.getbbox()[1], 0)
                        self.assertEqual({v for _, v in frame.getchannel("A").getcolors()}, {0, 255})
                        self.assertEqual(frame.crop((0, 51, 96, 96)), idle.crop((0, 51, 96, 96)))
                    mouth = [dict((color, n) for n, color in f.getcolors()).get(
                        (89, 34, 59, 255), 0) for f in frames]
                    self.assertEqual(mouth.index(max(mouth)), 4)
                    self.assertEqual([i for i, n in enumerate(mouth) if n], [2, 3, 4, 5, 6])

    def test_front_only_gif(self):
        outputs = []
        for facing in ("Left", "Right"):
            data = BytesIO()
            save_gif(data, YAWN, facing, coat="White", left="Blue", ear_side="Right")
            outputs.append(data.getvalue())
            with Image.open(data) as gif:
                self.assertEqual((gif.n_frames, gif.info["loop"]), (9, 0))
                gif.seek(4)
                self.assertEqual(gif.info["duration"], 500)
        self.assertEqual(*outputs)

    def test_invalid_frame(self):
        for frame in (-1, 9, 1.5):
            with self.assertRaises(ValueError):
                yawn(frame)
