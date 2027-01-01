"""Side motion. Advance the sprite by STEP pixels per walking frame."""
from functools import lru_cache

from PIL import Image

from .heads import profile_head
from .layers import layer, paint
from .palette import coats, tails
from .sitting import seated
from .sprite_generator import validate
from .standing import finish, near_legs, paw, standing, trunk
from .tail_shapes import draw_tail

STEP = 6
# Four planted samples, then a bent wrist and forward reach.
STRIDE = ((9, 0), (3, 0), (-3, 0), (-9, 0), (-5, 5), (5, 4))


def foot(frame, hind, far):
    phase = (frame + 2 * hind + 3 * far) % len(STRIDE)
    dx, lift = STRIDE[phase]
    return (26 if hind else 58) + dx, lift


def leg(d, hind, far, x, lift, drop=0):
    """Bend the hock behind the knee and fold the foreleg under the chest."""
    ankle = x + 4
    y = 83 - lift
    if hind:
        knee = 31 + (ankle - 30) // 3
        hock = ankle - 3 - lift // 2
        path = [(28, 52 + drop), (knee, 63 + drop // 2),
                (hock, 73 - lift + drop // 4), (ankle, y)]
    else:
        wrist = (ankle + 61) // 2 - lift
        path = [(61, 54), (60, 63), (wrist, 73 - lift), (ankle, y)]
    for i, (start, end) in enumerate(zip(path, path[1:])):
        width = (15 if hind else 13, 10, 8)[i]
        d.line((start, end), 1, width)
        r = width // 2
        u, v = end
        d.ellipse((u-r, v-r, u+r, v+r), 1)
    if far:
        d.rounded_rectangle((x, y-1, x+10, y+3), 2, 2)
    else:
        d.line(path, 3, 6, joint='curve')
        paw(d, x, lift)


def walk(dst, base, coat, style, frame):
    a, d = layer()
    rear = foot(frame, True, True)
    front = foot(frame, False, True)
    x, lift = rear
    hock = max(20, x - 3 - lift // 2)
    d.polygon([(23,54), (45,56), (hock+6,76-lift), (x+7,83-lift),
               (x,85-lift), (hock-4,74-lift), (21,63)], 1)
    x, lift = front
    wrist = (x+62)//2 - lift
    d.polygon([(56,52), (75,48), (wrist+8,71-lift), (x+7,83-lift),
               (x,83-lift), (wrist-1,71-lift)], 1)
    for x, lift in (rear, front):
        d.rounded_rectangle((x,82-lift,x+10,86-lift), 2, 2)
    paint(dst, a, base)
    a, d = layer()
    trunk(d)
    near_legs(d, foot(frame, True, False), foot(frame, False, False))
    finish(dst, a, d, base, coat, style)


def fold(dst, base, coat, style, phase):
    """Lower the pelvis while the chest stays high and the feet tuck under."""
    drop = 5 * phase
    a, d = layer()
    leg(d, True, True, 34 + phase, 0, drop)
    leg(d, False, True, 66 - phase, 0)
    paint(dst, a, base)
    a, d = layer()
    neck = 55 - 2 * phase
    d.polygon([(19, 50+drop), (29, 36+drop), (neck, 32), (neck+6, 24),
               (neck+21, 27), (neck+19, 55), (60, 65+drop), (30, 68+drop)], 1)
    d.polygon([(20, 50+drop), (29, 36+drop), (neck, 32), (neck+6, 24),
               (neck+21, 27), (neck+18, 54), (54, 62+drop), (30, 65+drop)], 3)
    d.line([(26, 41+drop), (neck, 33)], 4, 2)
    d.ellipse((55-2*phase, 34, 77-phase, 61), 5)
    leg(d, False, False, 58-2*phase, 0)
    d.ellipse((50-2*phase, 39, 68-phase, 64), 3)
    d.polygon([(71-4*phase, 39), (78-2*phase, 39), (74-phase, 49),
               (73-2*phase, 53+phase), (70-2*phase, 50), (68-2*phase, 55)], 6)
    d.arc((51-2*phase, 42, 70-phase, 66), 147, 211, 2)
    leg(d, True, False, 17+4*phase, 0, drop)
    x, y = 17+phase, 39+drop
    d.ellipse((x, y, x+26, y+28), 1)
    d.ellipse((x, y, x+25, y+26), 3)
    d.arc((x+1, y+1, x+24, y+23), 190, 280, 4, 2)
    if coat in ('Ginger', 'Gray tabby'):
        for j in range(3):
            u, v = 30+7*j, 37+drop-j*phase
            d.polygon([(u,v), (u+5,v-2), (u+1,v+9)], 2)
        for v in (y+11, y+17):
            d.polygon([(x,v), (x+10,v+2), (x,v+4)], 2)
    finish(dst, a, d, base, coat, style, phase)


@lru_cache(maxsize=256)
def _profile(action, frame, coat, eye, tail, style, sway):
    if action in ('Standing', 'Sitting'):
        draw = standing if action == 'Standing' else seated
        return draw(coat, eye, tail, style, sway)
    dst = Image.new('RGBA', (96, 96))
    base = coats[coat][-1]
    choice = tails(coat)[tail]
    if action == 'Walk':
        draw_tail(dst, choice, (0, 2, 3, 0, -2, -3)[frame])
        walk(dst, base, coat, style, frame)
        dx, dy = 0, -4 + (frame % 3 == 1)
    else:
        draw_tail(dst, choice, frame, frame)
        fold(dst, base, coat, style, frame)
        dx, dy = -round(2.5 * frame), -4 + frame
    profile_head(dst, base, coat, style, eye, dx, dy)
    return dst


def motion(action, frame=0, *, coat='Ginger', left='Green', right=None,
           tail=None, style=1, facing='Right', blink=False, sway=0):
    """Walk frames 0..5, Sit frames 0..4 (reverse to rise), or a side idle."""
    if facing not in ('Left', 'Right'):
        raise ValueError('Motion requires a side view')
    count = {'Walk': 6, 'Sit': 5, 'Standing': 1, 'Sitting': 1}.get(action, 0)
    if not isinstance(frame, int) or not 0 <= frame < count:
        raise ValueError('Unknown action or frame')
    if not isinstance(sway, int) or abs(sway) > 4:
        raise ValueError('Tail sway must be between -4 and 4')
    right, tail = validate(coat, left, right, tail, style, facing)
    if action == 'Sit' and frame in (0, 4):
        action = 'Standing' if frame == 0 else 'Sitting'
        frame = 0
    eye = left if facing == 'Left' else right
    sprite = _profile(action, frame, coat, None if blink else eye, tail, style, sway)
    if facing == 'Left':
        return sprite.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return sprite.copy()
