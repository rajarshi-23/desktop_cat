"""Standing pivot through the front view. Frame zero faces the incoming direction."""
from functools import lru_cache

from PIL import Image, ImageDraw

from .heads import profile_head, straight_head
from .idle import markings
from .layers import layer, paint
from .palette import TOE, coats, tails
from .sprite_generator import render, validate
from .tail_shapes import tail_curve

# From broadside toward front. Each pair of feet pivots in a different beat.
# hip, shoulder, near/far hind paw, near/far forepaw, near/far wrist lift
STANCE = (
    (29, 61, 23, 41, 62, 72, 0, 3),
    (33, 57, 28, 45, 51, 68, 4, 0),
    (40, 52, 34, 52, 40, 61, 0, 0),
)


def pivot_tail(dst, choice, step):
    color, pattern = choice
    # Curl progressively behind the back, leaving the tip visible above the ears.
    root, bend, end, tip = (
        ((30, 51), (5, 44), (17, 16), (31, 11)),
        ((33, 53), (9, 40), (24, 17), (38, 9)),
        ((40, 54), (25, 42), (35, 18), (45, 7)),
    )[step]
    x, y = end
    mask = tail_curve([(root, bend, (x-8, y+10), end),
                       (end, (x+3, y-4), (tip[0]-2, tip[1]+2), tip)])
    clip = mask.copy()
    d = ImageDraw.Draw(mask)
    if pattern in ('rings', 'both'):
        for v in (23, 31, 39):
            d.line((0, v-3, 55, v+4), 2, 3)
    d.line((x-3, y+2, x+2, y-2), 4, 2)
    mask.paste(0, mask=clip.point([255]+[0]*255))
    marks = [('White', [(x-5, 2, tip[0]+6, y+4)])] if pattern in ('both', 'tip') else []
    paint(dst, mask, color, marks)


def pivot_body(dst, base, coat, style, step):
    hip, chest, rear, far_rear, front, far_front, lift, far_lift = STANCE[step]
    striped = coat in ('Ginger', 'Gray tabby')
    a, d = layer()
    x, y = far_rear, 84-step
    d.polygon([(x-9, 51), (x+3, 50), (x+4, y-2), (x-4, y-2)], 1)
    d.rounded_rectangle((x-5, y-5, x+5, y), 2, 2)
    paint(dst, a, base)

    a, d = layer()
    d.ellipse((hip-12, 35, chest+15, 68), 1)
    d.ellipse((hip-11, 34, chest+14, 65), 3)
    d.ellipse((hip, 35, chest+5, 43), 4)
    d.ellipse((hip-11, 39, hip+12, 67), 3)
    # Fold the hind leg beneath the haunch as the chest comes forward.
    y = 87-step*2
    d.polygon([(hip-10, 51), (hip+9, 56), (rear+3, 73), (rear+4, y-2),
               (rear-5, y-2), (rear-7, 71)], 1)
    d.polygon([(hip-9, 50), (hip+6, 55), (rear, 72), (rear+2, y-3),
               (rear-4, y-3), (rear-6, 71)], 3)
    d.rounded_rectangle((rear-5, y-6, rear+6, y), 2, 5)
    d.ellipse((rear-2, y-6, rear+5, y-3), 6)
    d.line((rear+2, y-1, rear+2, y), TOE)
    if striped:
        for u in range(hip, chest-2, 8):
            d.polygon([(u, 36), (u+5, 36), (u+1, 45)], 2)
        for v in (51, 57):
            d.polygon([(hip-10,v), (hip,v+2), (hip-10,v+4)], 2)
    d.ellipse((chest-15, 30, chest+15, 68), 3)
    bib = chest+7-3*step
    d.ellipse((bib-10, 35, bib+9, 60), 5)
    d.polygon([(bib-10, 47), (bib, 65), (bib+9, 47)], 5)
    d.polygon([(bib-7, 44), (bib, 56), (bib+6, 44)], 6)
    for x, rise, shoulder in ((far_front, far_lift, chest+10), (front, lift, chest-4-3*step)):
        y = 87-rise
        d.polygon([(shoulder-7, 53), (shoulder+6, 54), (x+4, y-4), (x-5, y-4)], 1)
        d.polygon([(shoulder-7, 50), (shoulder+5, 51), (x+2, y-4), (x-4, y-4)], 3)
        if striped:
            d.arc((shoulder-6, 56, shoulder+5, 66), 32, 150, 2, 2)
        d.rounded_rectangle((x-6, y-7, x+6, y), 3, 5)
        d.ellipse((x-4, y-7, x+4, y-3), 6)
        for toe in (-2, 2):
            d.line((x+toe, y-2, x+toe, y), TOE)
    d.polygon([(bib-7, 46), (bib, 62), (bib+6, 46)], 5)
    d.polygon([(bib-5, 44), (bib, 56), (bib+4, 44)], 6)
    marks = []
    if coat in ('Calico', 'Black and white'):
        other = 'Brown' if coat == 'Calico' else 'Black'
        back, flank = (other, 'Black') if style == 1 else ('Black', other)
        marks = [(back, [(hip-3, 27, chest+2, 55)]),
                 (flank, [(hip-16, 32, hip+6, 65)])]
    paint(dst, a, base, marks)


@lru_cache(maxsize=128)
def _pivot(step, leaving, facing, coat, left, right, tail, style):
    dst = Image.new('RGBA', (96, 96))
    base = coats[coat][-1]
    pivot_tail(dst, tails(coat)[tail], step)
    pivot_body(dst, base, coat, style, step)
    mirror = facing == 'Left'
    if mirror:
        left, right = right, left
    if step == 0 and leaving:
        profile_head(dst, base, coat, style, right, -2, -2)
    else:
        # On exit the gaze leads the shoulders by one drawing.
        poses = ((20, 3, 9), (13, 7, 6), (6, 11, 2))
        if leaving:
            poses = (None, (17, 5, 9), (9, 9, 5))
        dx, dy, yaw = poses[step]
        marks, _ = markings(coat, style, False)
        if mirror:
            marks = [(color, [(96-r, t, 96-l, b) for l,t,r,b in boxes])
                     for color, boxes in marks]
        head = straight_head(base, coat in ('Ginger', 'Gray tabby'), marks, left, right, False, yaw)
        dst.alpha_composite(head, (dx, dy))
    return dst.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if mirror else dst


def turn(frame, facing='Right', *, coat='Ginger', left='Green', right=None, tail=None, style=1):
    """Nine frames from facing to the opposite side, with the approved front at 4."""
    if facing not in ('Left', 'Right') or not isinstance(frame, int) or not 0 <= frame <= 8:
        raise ValueError('Expected a side direction and turn frame 0..8')
    right, tail = validate(coat, left, right, tail, style, facing)
    if frame > 4:
        facing = 'Left' if facing == 'Right' else 'Right'
    if frame in (0, 4, 8):
        return render(coat, left, right, tail, style, 'Front' if frame == 4 else facing)
    step = min(frame, 8-frame) - 1
    return _pivot(step, frame > 4, facing, coat, left, right, tail, style).copy()
