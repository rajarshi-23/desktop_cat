import unittest
from io import BytesIO

from PIL import Image

from desktop_cat.rendering import coats, render, tails
from desktop_cat.rendering.gifs import SCRATCH, save_gif
from desktop_cat.rendering.scratch import scratch, scratch_loop


class ScratchTests(unittest.TestCase):
    def test_paw_over_cheek_but_behind_foreleg(self):
        idle = render(coat="Calico", pose="Sitting", facing="Front")
        for side, sign in (("Left", 1), ("Right", -1)):
            contact = scratch(10, side, coat="Calico")
            # Both toe creases must show, including the one over the dark cheek.
            for x in (18, 22):
                self.assertEqual(contact.getpixel((48 + sign*x, 25)), (120, 107, 134, 255))
            # The planted foreleg keeps its markings in front of the raised hock.
            x = 48 + sign*12
            leg = (x-1, 60, x+2, 71)
            self.assertEqual(contact.crop(leg), idle.crop(leg))

    def test_lift_stays_close_to_the_haunch(self):
        for side in ("Left", "Right"):
            edges = []
            for i in range(12):
                left, _, right, _ = scratch(i, side).getbbox()
                edges.append(right if side == "Left" else 97-left)
            # No sudden new silhouette beside the resting leg.
            self.assertLessEqual(max(edges) - edges[0], 3)
            self.assertTrue(all(abs(a-b) <= 2 for a, b in zip(edges, edges[1:])))

    def test_opposite_tail_and_planted_forepaws(self):
        for coat in coats:
            for style in (1, 2):
                options = dict(coat=coat, style=style, left="Amber", right="Blue",
                               tail=list(tails(coat))[-1])
                idle = render(**options, pose="Sitting", facing="Front")
                self.assertEqual(scratch(0, "Right", **options), idle)
                for side in ("Left", "Right"):
                    # The cat's left paw is on the right of the image.
                    for i in range(12):
                        frame = scratch(i, side, **options)
                        self.assertEqual((frame.mode, frame.size), ("RGBA", (96, 96)))
                        self.assertEqual({v for _, v in frame.getchannel("A").getcolors()}, {0, 255})
                        x0, y0, x1, y1 = frame.getbbox()
                        self.assertGreater(min(x0, y0, 96-x1), 0)
                        self.assertEqual(y1, 90)
                        self.assertEqual((x0 < 10, x1 > 86), (side == "Left", side == "Right"))
                        # Exclude the hind toes and the crease above the forepaws.
                        feet = (37, 82, 60, 90)
                        self.assertEqual(frame.crop(feet), idle.crop(feet))
                        if i == 0:
                            # The curled tail overlaps the body outline below row 73.
                            self.assertEqual(frame.crop((24, 0, 73, 74)), idle.crop((24, 0, 73, 74)))
                    contact = scratch(10, side, **options)
                    x = 66 if side == "Left" else 30
                    self.assertTrue(idle.getpixel((x, 80))[3])
                    self.assertFalse(contact.getpixel((x, 80))[3])

    def test_tail_switch_and_loop(self):
        self.assertEqual(scratch(0, "Left", tuck=5), scratch(0, "Right", tuck=5))
        frames = list(scratch_loop())
        self.assertEqual(frames[0][0], frames[-1][0])
        for side in ("Left", "Right"):
            contact = scratch(10, side)
            self.assertEqual(sum(cat == contact for cat, _ in frames), 3)
        data = BytesIO()
        save_gif(data, SCRATCH)
        with Image.open(data) as gif:
            self.assertEqual(gif.info["loop"], 0)
            duration = 0
            for i in range(gif.n_frames):
                gif.seek(i)
                duration += gif.info["duration"]
            self.assertEqual(duration, sum(ms for _, ms in frames))

    def test_validation(self):
        for frame, side, tuck in ((12, "Left", 0), (1, "Front", 0), (3, "Right", 1)):
            with self.assertRaises(ValueError):
                scratch(frame, side, tuck=tuck)
