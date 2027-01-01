"""Seated hind-paw scratches. Sides are named from the cat's perspective."""
from PIL import Image

from .heads import straight_head
from .idle import markings, straight_body
from .layers import layer, paint
from .palette import SEATED_WHITE, TOE, coats, tails
from .sprite_generator import validate
from .tail_shapes import curled_tail


# Paw and hock centres measured outward from the body's centre line,
# followed by head tilt and vertical offset. The last two poses rub the ear.
_LIFT = (
    (16, 79, 20, 73, 0, 0),
    (21, 68, 24, 72, 4, 1),
    (25, 52, 26, 67, 9, 3),
    (23, 39, 26, 61, 13, 4),
    (21, 26, 24, 53, 16, 5),
    (22, 34, 26, 58, 13, 4),
)


def _leg(dst, sign, pose, fur, striped, patches):
    px, py, hx, hy, _, _ = pose
    mask, d = layer()

    def point(x, y):
        return (48 + sign*x, y)

    def joint(x, y, r, shade):
        cx, cy = point(x, y)
        d.ellipse((cx-r, cy-r, cx+r, cy+r), shade)

    # Keep the knee attached to the haunch as the hock swings out.
    for r, shade in ((5, 1), (4, 3)):
        d.polygon([point(15, 60), point(hx-r, hy), point(px-r+1, py),
                   point(px+r-1, py), point(hx+r, hy), point(22, 71),
                   point(16, 74)], shade)
        joint(hx, hy, r, shade)
        joint(19, 66, r+3, shade)
    d.line([point(25, 65), point(24, 68), point(21, 71)], 4, 2)
    d.line([point(hx+2, hy), point(px+2, py)], 4, 2)
    if striped:
        d.line([point(hx-5, hy+1), point(hx+4, hy-2)], 2, 2)
    joint(px, py, 5, 5)
    joint(px, py-1, 3, 6)
    for toe in (-2, 2):
        d.line([point(px+toe, py-4), point(px+toe, py-3)], TOE)
    paint(dst, mask, fur, patches, width=1)


def scratch(frame, side, *, coat="Ginger", left="Green", right=None, tail=None,
            style=1, tuck=0):
    """Draw a lift pose or tuck the resting tail behind the body between sides."""
    if side not in ("Left", "Right"):
        raise ValueError("Expected Left or Right hind paw")
    if not isinstance(frame, int) or not 0 <= frame < len(_LIFT):
        raise ValueError("Expected scratch pose 0..5")
    if not isinstance(tuck, int) or not 0 <= tuck <= 5 or (frame and tuck):
        raise ValueError("Only tuck the tail at rest, in steps 0..5")
    right, tail = validate(coat, left, right, tail, style, "Front", "Sitting")
    sign = 1 if side == "Left" else -1
    base = coats[coat][-1]
    fur = SEATED_WHITE if base == "White" else base
    striped = coat in ("Ginger", "Gray tabby")
    head_marks, body_marks = markings(coat, style, False)
    dst = Image.new("RGBA", (96, 96))
    # Mirror just the tail. The coat patches and eye colours stay put.
    curl = Image.new("RGBA", dst.size)
    curled_tail(curl, tails(coat)[tail], sway=(0, 1, 2, 1, 0, -1)[frame])
    if tuck:
        curl = curl.rotate(-4*tuck, center=(33, 81), resample=Image.Resampling.NEAREST)
    if sign < 0:
        curl = curl.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    dst.alpha_composite(curl, (sign * (0, 2, 6, 10, 16, 22)[tuck], 0))
    straight_body(dst, fur, striped, body_marks, True, False,
                  raised_hind=sign if frame else 0)
    pose = _LIFT[frame]
    if frame:
        _leg(dst, sign, pose, fur, striped, body_marks)
    if frame >= 3:
        left = right = None
    head = straight_head(base, striped, head_marks, left, right, False,
                         ear=sign*2 if frame == 4 else 0)
    angle, dy = pose[-2:]
    if angle:
        head = head.rotate(sign*angle, center=(48, 28), resample=Image.Resampling.NEAREST)
    dst.alpha_composite(head, (-sign*(dy//2), dy))
    return dst


def scratch_loop(**options):
    """Scratch each side three times, returning to the normal seated pose."""
    beats = ((0, 600), (1, 100), (2, 90), (3, 80), (4, 90), (5, 80),
             (4, 90), (5, 80), (4, 100), (3, 100), (2, 100), (1, 120), (0, 420))
    for side, other in (("Right", "Left"), ("Left", "Right")):
        poses = [scratch(i, side, **options) for i in range(len(_LIFT))]
        for frame, delay in beats:
            yield poses[frame], delay
        for tuck in range(1, 6):
            yield scratch(0, side, tuck=tuck, **options), 60
        for tuck in range(4, 0, -1):
            yield scratch(0, other, tuck=tuck, **options), 60
    yield scratch(0, "Right", **options), 250
