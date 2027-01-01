"""Front-facing seated grooming, with the cat's left forepaw raised."""
from PIL import Image, ImageDraw

from .heads import straight_head
from .idle import markings, straight_body
from .layers import layer, paint
from .palette import SEATED_WHITE, TOE, coats, outline, tails
from .sprite_generator import render, validate
from .tail_shapes import curled_tail


def raised_paw(dst, base, striped, x, y):
    mask, d = layer()
    # The elbow stays low as the wrist folds in toward the muzzle.
    d.polygon([(x-5, y), (x+5, y), (64, 61), (62, 67),
               (56, 69), (52, 65), (52, 60)], 1)
    d.polygon([(x-4, y), (x+4, y), (62, 61), (60, 66),
               (56, 67), (54, 63)], 3)
    d.line([(x+3, y+3), (60, 61), (59, 64)], 4, 2)
    if striped:
        d.line([(53, 61), (57, 62), (62, 59)], 2, 2)
    d.rounded_rectangle((x-6, y-5, x+6, y+5), 5, 5)
    d.ellipse((x-4, y-4, x+4, y+1), 6)
    for toe in (-2, 2):
        d.line((x+toe, y-5, x+toe, y-3), TOE)
    paint(dst, mask, base, width=1)


def lick_paw(frame, *, coat="Ginger", left="Green", right=None, tail=None, style=1):
    """Eight poses from seated rest through two licks and back to rest."""
    if not isinstance(frame, int) or not 0 <= frame <= 7:
        raise ValueError("Expected paw lick frame 0..7")
    if frame in (0, 7):
        return render(coat, left, right, tail, style, "Front", "Sitting")
    right, tail = validate(coat, left, right, tail, style, "Front", "Sitting")
    base = coats[coat][-1]
    fur = SEATED_WHITE if base == "White" else base
    striped = coat in ("Ginger", "Gray tabby")
    head_marks, body_marks = markings(coat, style, False)
    dst = Image.new("RGBA", (96, 96))
    curled_tail(dst, tails(coat)[tail])
    dst = dst.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    straight_body(dst, fur, striped, body_marks, True, False, lifting=True)

    lifting = frame in (1, 6)
    licking = frame in (3, 5)
    if not lifting:
        left = right = None
    head = straight_head(base, striped, head_marks, left, right, False)
    dx, dy = (1, 2) if lifting else (3, 7 if licking else 4)
    dst.alpha_composite(head, (dx, dy))
    raised_paw(dst, fur, striped, 56 if lifting else 54, 60 if lifting else 51)
    if licking:
        d = ImageDraw.Draw(dst)
        d.rounded_rectangle((49, 43, 55, 49), 3, outline)
        d.rounded_rectangle((50, 44, 54, 48), 2, "#ff8793")
        d.line((52, 44, 52, 46), "#cb4b68")
    return dst
