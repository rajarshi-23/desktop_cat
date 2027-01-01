"""Seated front yawn. The head lifts while the lower jaw drops."""
import random

from PIL import Image, ImageDraw

from .heads import straight_head
from .idle import markings, straight_body
from .palette import SEATED_WHITE, coats, outline, tails, tones
from .sprite_generator import render, validate
from .tail_shapes import curled_tail


# Head offset, mouth height and hold time in milliseconds.
POSES = (
    (0, 0, 900), (1, 0, 180), (0, 4, 140), (-2, 9, 180),
    (-3, 14, 500), (-2, 10, 160), (0, 5, 120), (2, 0, 300), (0, 0, 650),
)


def _mouth(head, base, height):
    d = ImageDraw.Draw(head)
    bottom = 35 + height
    radius = 3 + height // 4
    if height >= 9:
        # Extend the chin beyond the normal head silhouette.
        chin = (40, 34, 56, bottom + 4)
        d.ellipse(chin, tones[base][4])
        d.arc(chin, 0, 180, outline, 2)
    d.ellipse((48-radius, 35, 48+radius, bottom), "#59223b", outline)
    if height >= 9:
        for x in (45, 51):
            d.polygon([(x-1, 37), (x+1, 37), (x, 39)], "#fff9eb")
    tongue = radius - 2
    d.ellipse((48-tongue, bottom-height//3, 48+tongue, bottom-1), "#f58491")
    if height >= 9:
        d.line((48, bottom-height//3, 48, bottom-2), "#ca5269")


def choose_ear():
    """Choose once per yawn. Left and right are the cat's own sides."""
    return random.choice(("Left", "Right"))


def yawn(frame, *, coat="Ginger", left="Green", right=None, tail=None, style=1,
         ear_side="Left"):
    if ear_side not in ("Left", "Right"):
        raise ValueError("Expected Left or Right ear")
    if not isinstance(frame, int) or not 0 <= frame < len(POSES):
        raise ValueError("Expected yawn frame 0..8")
    if frame in (0, len(POSES) - 1):
        return render(coat, left, right, tail, style, "Front", "Sitting")
    _, tail = validate(coat, left, right, tail, style, "Front", "Sitting")
    dy, height, _ = POSES[frame]
    base = coats[coat][-1]
    striped = coat in ("Ginger", "Gray tabby")
    head_marks, body_marks = markings(coat, style, False)
    dst = Image.new("RGBA", (96, 96))
    curled_tail(dst, tails(coat)[tail])
    dst = dst.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    straight_body(dst, SEATED_WHITE if base == "White" else base,
                  striped, body_marks, True, False)
    # Flick one ear as the jaw relaxes, leaving the held yawn still.
    # Positive offsets move the ear on the viewer's right (the cat's left).
    ear = {5: 1, 6: 4, 7: 1}.get(frame, 0) * (1 if ear_side == "Left" else -1)
    head = straight_head(base, striped, head_marks, None, None, False, ear=ear)
    if height:
        _mouth(head, base, height)
    dst.alpha_composite(head, (0, dy))
    return dst
