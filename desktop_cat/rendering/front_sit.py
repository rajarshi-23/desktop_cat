"""Front sit and rise between the standing turn and seated gestures."""
from PIL import Image, ImageDraw

from .heads import straight_head
from .idle import markings, straight_body
from .layers import paint
from .palette import SEATED_WHITE, coats, tails
from .sprite_generator import render, validate
from .tail_shapes import tail_curve


# Head offset and (knee spread, belly bottom, forepaw spacing from centre).
# Let the hips drop before the chest lifts. Settle while the tail catches up.
_FOLD = (
    (14, (0, 71, 10)), (14, (0, 73, 10)), (13, (1, 76, 9)),
    (10, (2, 80, 9)), (6, (3, 84, 8)), (2, (4, 86, 7)), (0, None),
)

# The tail sweeps behind the ears and curls to the viewer's right.
# Each row gives the root, two control points, the bend and the tip.
_TAIL = (
    ((48, 60), (49, 43), (62, 36), (56, 21), (46, 7)),
    ((49, 61), (52, 43), (67, 39), (62, 24), (54, 9)),
    ((51, 64), (61, 49), (74, 47), (71, 31), (65, 15)),
    ((54, 69), (69, 60), (81, 57), (80, 40), (77, 24)),
    ((57, 74), (75, 71), (86, 66), (85, 49), (84, 35)),
    ((60, 78), (79, 79), (90, 71), (87, 56), (85, 44)),
    ((62, 81), (80, 84), (90, 74), (86, 61), (84, 50)),
)


def _sweep(dst, choice, index):
    color, pattern = choice
    root, a, b, bend, tip = _TAIL[index]
    x, y = bend
    tx, ty = tip
    mask = tail_curve([(root, a, b, bend), (bend, (x-1, y-5), (tx-1, ty+5), tip)])
    clip = mask.copy()
    d = ImageDraw.Draw(mask)
    if pattern in ("rings", "both"):
        for offset in (0, 7, 14):
            d.line((x-9, y+offset+2, x+7, y+offset-2), 2, 3)
    d.line((x-2, y+4, x-2, y-2), 4, 2)
    mask.paste(0, mask=clip.point([255] + [0]*255))
    marks = [("White", [(tx-9, ty-7, tx+9, ty+9)])] if pattern in ("tip", "both") else []
    paint(dst, mask, color, marks)


def front_sit(frame, *, coat="Ginger", left="Green", right=None, tail=None, style=1):
    """Play 0..8 to sit and 8..0 to stand."""
    if not isinstance(frame, int) or not 0 <= frame <= 8:
        raise ValueError("Expected front sit frame 0..8")
    if frame in (0, 8):
        return render(coat, left, right, tail, style, "Front", "Standing" if frame == 0 else "Sitting")
    right, tail = validate(coat, left, right, tail, style, "Front", "Sitting")
    base = coats[coat][-1]
    striped = coat in ("Ginger", "Gray tabby")
    head_marks, body_marks = markings(coat, style, False)
    dst = Image.new("RGBA", (96, 96))
    _sweep(dst, tails(coat)[tail], frame-1)
    dy, fold = _FOLD[frame-1]
    straight_body(dst, base, striped, body_marks, True, False, fold=fold)
    if base == "White":
        # Both palettes use identical geometry, keeping every edge fully opaque.
        shaded = dst.copy()
        straight_body(shaded, SEATED_WHITE, striped, body_marks, True, False, fold=fold)
        dst = Image.blend(dst, shaded, frame / 7)
    dst.alpha_composite(straight_head(base, striped, head_marks, left, right, False), (0, dy))
    return dst


def front_sit_loop(**options):
    """Hold each endpoint once. The tail follows the hips on the way down."""
    frames = [front_sit(i, **options) for i in range(9)]
    for i in (*range(9), *range(7, 0, -1)):
        yield frames[i], (850, 100, 90, 80, 70, 80, 100, 120, 1200)[i]
