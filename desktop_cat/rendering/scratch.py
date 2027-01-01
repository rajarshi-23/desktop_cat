"""Seated hind-paw scratches. Sides are named from the cat's perspective."""
from PIL import Image, ImageChops

from .heads import straight_head
from .idle import markings, straight_body
from .layers import layer, paint
from .palette import SEATED_WHITE, TOE, coats, tails
from .sprite_generator import validate
from .tail_shapes import curled_tail


# Paw and hock offsets from the centre, head tilt, drop and tail sway.
# Slide the toes out from behind the planted forepaw before lifting them.
_LIFT = (
    (15, 82, 15, 72, 0, 0, 0),
    (17, 81, 16, 72, 0, 0, 0),
    (19, 78, 17, 71, 2, 1, 1),
    (21, 74, 18, 70, 3, 1, 1),
    (22, 68, 19, 68, 4, 1, 1),
    (22, 61, 19, 66, 6, 2, 2),
    (21, 54, 18, 63, 9, 3, 2),
    (20, 47, 17, 59, 11, 3, 2),
    (20, 40, 16, 55, 13, 4, 1),
    (20, 34, 16, 52, 14, 4, 1),
    (20, 28, 15, 49, 16, 5, 0),
    (21, 35, 16, 52, 13, 4, -1),
)


def _leg(dst, sign, pose, fur, striped, patches):
    px, py, hx, hy = pose[:4]
    mask, d = layer()

    def point(x, y):
        return (48 + sign*x, y)

    def joint(x, y, r, shade):
        cx, cy = point(x, y)
        d.ellipse((cx-r, cy-r, cx+r, cy+r), shade)

    # The thigh and hock fold behind the chest.
    thigh_x = 48 + sign*14
    for r, shade in ((4, 1), (3, 3)):
        d.ellipse((thigh_x-r-4, min(hy, 60)-r, thigh_x+r+4, max(72, hy+2)+r), shade)
    paint(dst, mask, fur, patches, width=1)
    mask, d = layer()
    for r, shade in ((4, 1), (3, 3)):
        d.line([point(12, 66), point(hx, hy), point(px, py)], shade, 2*r+1)
        joint(hx, hy, r, shade)
    if py < hy-6:
        d.line([point(hx+2, hy), point(px+2, py)], 4)
        if striped:
            d.line([point(hx-3, hy-1), point(hx+3, hy-3)], 2, 2)
    # Keep the raised toes the same colour as the resting foot. Chest
    # patches belong to the thigh, not the passing paw.
    joint(px, py, 4, 5)
    joint(px, py-1, 3, 6)
    direction = 1 if py > 70 else -1
    for toe in (-2, 2):
        d.line([point(px+toe, py+3*direction), point(px+toe, py+2*direction)], TOE)
    foot = Image.new("RGBA", dst.size)
    paint(foot, mask, fur, width=1)
    dst.alpha_composite(foot)
    return foot


def scratch(frame, side, *, coat="Ginger", left="Green", right=None, tail=None,
            style=1, tuck=0):
    """Draw a lift pose or tuck the resting tail behind the body between sides."""
    if side not in ("Left", "Right"):
        raise ValueError("Expected Left or Right hind paw")
    if not isinstance(frame, int) or not 0 <= frame < len(_LIFT):
        raise ValueError("Expected scratch pose 0..11")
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
    curled_tail(curl, tails(coat)[tail], sway=_LIFT[frame][-1])
    if tuck:
        curl = curl.rotate(-4*tuck, center=(33, 81), resample=Image.Resampling.NEAREST)
    if sign < 0:
        curl = curl.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    dst.alpha_composite(curl, (sign * (0, 2, 6, 10, 16, 22)[tuck], 0))
    pose = _LIFT[frame]
    if frame:
        foot = _leg(dst, sign, pose, fur, striped, body_marks)
    straight_body(dst, fur, striped, body_marks, True, False,
                  raised_hind=sign if frame else 0)
    if frame >= 8:
        left = right = None
    head = straight_head(base, striped, head_marks, left, right, False,
                         ear=sign*2 if frame == 10 else 0)
    angle, dy = pose[4:6]
    if angle:
        head = head.rotate(sign*angle, center=(48, 28), resample=Image.Resampling.NEAREST)
    face = Image.new("RGBA", dst.size)
    face.alpha_composite(head, (-sign*(dy//2), dy))
    dst.alpha_composite(face)
    if frame:
        # The foot crosses in front of the cheek, but the forelegs
        # still cover the lower part of the hind leg.
        overlap = ImageChops.multiply(face.getchannel("A"), foot.getchannel("A"))
        dst.paste(foot, mask=overlap)
    return dst


def scratch_loop(**options):
    """Scratch each side three times, returning to the normal seated pose."""
    lift = [(i, delay) for i, delay in enumerate((600, 70, 60, 50, 50, 50, 50, 50, 50, 50))]
    beats = lift + [(10, 90), (11, 80), (10, 90), (11, 80), (10, 100)]
    beats += lift[:0:-1] + [(0, 420)]
    for side, other in (("Right", "Left"), ("Left", "Right")):
        poses = [scratch(i, side, **options) for i in range(len(_LIFT))]
        for frame, delay in beats:
            yield poses[frame], delay
        for tuck in range(1, 6):
            yield scratch(0, side, tuck=tuck, **options), 60
        for tuck in range(4, 0, -1):
            yield scratch(0, other, tuck=tuck, **options), 60
    yield scratch(0, "Right", **options), 250
