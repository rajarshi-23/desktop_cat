import unittest
from io import BytesIO

from PIL import Image

from desktop_cat.rendering import coats, motion, tails, turn
from desktop_cat.rendering.gifs import save_gif


class GifTests(unittest.TestCase):
    def test_custom_loops(self):
        for coat in coats:
            options = dict(coat=coat, style=2, tail=list(tails(coat))[-1],
                           left="Blue", right="Amber")
            for name, count, index, expected, position in (
                ("Walk and turn", 162, 0, motion("Walk", facing="Left", **options), (448, 24)),
                ("Walk, sit and rise", 124, 51, motion("Sitting", facing="Left", **options), (136, 8)),
                ("Turn close-up", 16, 4, turn(4, "Left", **options), (8, 8)),
            ):
                with self.subTest(coat=coat, animation=name):
                    data = BytesIO()
                    save_gif(data, name, facing="Left", **options)
                    with Image.open(data) as gif:
                        self.assertEqual(gif.info["loop"], 0)
                        self.assertEqual(gif.n_frames, count)
                        gif.seek(index)
                        self.assertEqual(gif.info["duration"], {
                            "Walk and turn": 100, "Walk, sit and rise": 120, "Turn close-up": 130,
                        }[name])
                        actual = gif.convert("RGB")
                        if name == "Turn close-up":
                            actual = actual.resize((112, 112), Image.Resampling.NEAREST)
                        x, y = position
                        sprite = actual.crop((x, y, x + 96, y + 96))
                        masked = Image.new("RGBA", expected.size)
                        masked.paste(sprite, mask=expected.getchannel("A"))
                        self.assertEqual(masked, expected)
