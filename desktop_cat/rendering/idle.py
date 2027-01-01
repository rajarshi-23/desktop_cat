"""Front and rear bodies for sitting and standing."""
from functools import lru_cache

from PIL import Image

from .palette import SEATED_WHITE, TOE, coats, tails
from .heads import straight_head
from .layers import layer, paint
from .tail_shapes import curled_tail, raised_tail, rear_tail


def markings(coat, style, back):
    if coat not in ('Black and white', 'Calico'):
        return [], []
    other = 'Brown' if coat == 'Calico' else 'Black'
    if style == 1:
        head = [(other, [(21, 0, 49, 33)]), ('Black', [(48, 0, 75, 31)])]
        body = [(other, [(15, 26, 40, 67)]), ('Black', [(57, 28, 82, 73)])]
        if back:
            head = [('Black', [(21, 0, 53, 44)]), (other, [(43, 0, 76, 44)])]
            body = [('Black', [(14, 23, 62, 73)]), (other, [(41, 27, 78, 63)])]
    else:
        head = [('Black', [(24, 2, 44, 24)]), (other, [(52, 1, 73, 32)])]
        body = [(other, [(20, 58, 37, 76)]), ('Black', [(55, 38, 73, 58)])]
        if back:
            body.append((other, [(34, 39, 52, 57)]))
    return head, body


def legs(d, sitting, back, striped, lifting=False, *, spacing=None):
    # Draw one side of the stance in distances from the chest centre.
    for side in (-1, 1):
        if lifting and side == 1:
            # Keep the upper arm visible behind the folded wrist.
            d.polygon([(54, 49), (63, 48), (65, 60), (61, 68), (54, 64)], 1)
            d.polygon([(54, 48), (62, 48), (63, 60), (60, 65), (55, 62)], 3)
            d.line([(61, 50), (62, 57), (61, 60)], 4)
            continue
        def path(*points):
            return [(48 + side * x, y) for x, y in points]

        if back:
            # Broad thigh, angled hock, narrow heel.
            shadow = [(4, 55), (17, 49), (19, 60), (14, 72),
                      (15, 83), (5, 84), (7, 71), (3, 65)]
            fur = [(5, 51), (16, 50), (17, 60), (12, 72),
                   (13, 82), (7, 82), (9, 70), (5, 64)]
            light = [(15, 56), (14, 62), (11, 69)]
            paw = 10
        else:
            # The wrists turn in under the chest when seated.
            paw = 7 if sitting else 10
            if spacing is not None:
                paw = spacing
            shadow = [(5, 56), (15, 52), (16, 63), (paw + 4, 75),
                      (paw + 5, 84), (paw - 5, 84), (paw - 4, 75), (3, 65)]
            fur = [(6, 54), (14, 52), (14, 63), (paw + 3, 75),
                   (paw + 3, 82), (paw - 3, 82), (paw - 2, 74), (5, 64)]
            light = [(12, 60), (12, 64), (paw + 1, 73), (paw + 1, 77)]
        d.polygon(path(*shadow), 1)
        d.polygon(path(*fur), 3)
        d.line(path(*light), 4)
        if striped:
            d.line(path((5, 64), (9, 66), (14, 64)), 2, 2)
        x = 48 + side * paw
        d.rounded_rectangle((x - 6, 80, x + 6, 87), 3, 5)
        d.ellipse((x - 4, 80, x + 4, 84), 6)
        if not back:
            for toe in (-2, 2):
                d.line((x + toe, 85, x + toe, 87), TOE)


def exposed_hind_leg(d):
    # The folded knee narrows into the ankle behind the toes.
    d.polygon([(60, 60), (55, 64), (53, 70), (54, 74), (57, 78),
               (54, 80), (53, 84), (57, 86), (65, 86), (68, 81),
               (66, 76), (69, 69), (67, 63)], 1)
    d.ellipse((55, 60, 68, 76), 3)
    d.polygon([(56, 71), (60, 78), (65, 79), (67, 70)], 3)
    d.line([(56, 68), (56, 71), (58, 74), (61, 76)], 4, 2)
    d.arc((55, 60, 68, 76), 265, 350, 4, 2)
    d.line([(55, 79), (58, 77), (64, 77), (67, 79)], 1, 2)
    d.rounded_rectangle((55, 78, 67, 85), 3, 5)
    d.ellipse((57, 78, 65, 82), 6)
    for x in (59, 63):
        d.line((x, 83, x, 85), TOE)


def straight_body(dst, base, striped, patches, sitting, back, lifting=False, *, fold=None,
                  raised_hind=0):
    a, d = layer()
    spacing = None
    if fold is not None:
        # The hips stay behind the ribcage. Only the folded knees fan out.
        spread, belly, spacing = fold
        floor = min(85, 82 + spread)
        top = 46 if spread == 4 else 48
        d.ellipse((31-spread, top, 65+spread, belly), 1)
        d.ellipse((32-spread, top+1, 64+spread, belly-2), 3)
        for side in (-1, 1):
            x = 48 + side * 12
            knee = x + side * spread
            ankle = x + side * min(spread, 3)
            d.polygon([(x-5, 55), (x+5, 55), (knee+5, 68), (ankle+4, floor-3),
                       (ankle-4, floor-3), (knee-5, 68)], 1)
            d.ellipse((knee-5, 57, knee+5, floor-5), 3)
    elif sitting:
        d.ellipse((26, 46, 70, 86), 1)
        d.ellipse((27, 47, 69, 84), 3)
        d.rounded_rectangle((29, 66, 67, 87), 8, 1)
        d.ellipse((28, 51, 68, 84), 3)
    else:
        for x in (31, 55):
            d.polygon([(x, 56), (x + 10, 56), (x + 9, 81), (x + 1, 81)], 1)
            d.rounded_rectangle((x, 77, x + 10, 82), 2, 2)
    d.ellipse((31, 31, 65, 72), 1)
    d.ellipse((32, 31, 64, 69), 3)
    d.ellipse((36, 35, 60, 60), 4 if back else 5)
    if back:
        d.ellipse((33, 44, 63, 76 if sitting else 68), 3)
        if sitting:
            d.ellipse((30, 53, 66, 83), 3)
        if striped:
            for y in (43, 50, 57):
                d.polygon([(32, y), (41, y + 2), (33, y + 4)], 2)
                d.polygon([(64, y), (55, y + 2), (63, y + 4)], 2)
    else:
        d.polygon([(36, 47), (48, 66), (60, 47)], 5)
        d.polygon([(40, 44), (47, 56), (49, 53), (51, 56), (56, 44)], 6)
        if fold is not None:
            for side in (-1, 1):
                x = 48 + side * (12 + min(spread, 3))
                d.rounded_rectangle((x-5, floor-6, x+5, floor), 3, 5)
                if spread >= 2:
                    d.arc((x-5, 60, x+5, 79), 194, 344, 4, 2)
        elif sitting:
            if lifting:
                exposed_hind_leg(d)
            for x in ((28,) if lifting else (28, 57)):
                if raised_hind and (x-48)*raised_hind > 0:
                    # Pull the lifted heel clear of the floor behind the foreleg.
                    d.polygon([(48 + raised_hind*u, v) for u, v in
                               ((24, 46), (17, 51), (16, 63), (14, 71),
                                (11, 80), (10, 87), (24, 87))], 0)
                    continue
                d.rounded_rectangle((x, 78, x + 11, 85), 3, 5)
                d.arc((x - 1, 59, x + 11, 79), 194, 344, 4, 2)
    if back and sitting:
        d.arc((29, 55, 66, 83), 193, 239, 4, 2)
        d.arc((30, 55, 67, 83), 301, 347, 4, 2)
    else:
        if fold is not None:
            if belly < 73:
                d.rectangle((46, belly, 50, 87), 0)
        elif not sitting:
            d.rectangle((46, 70, 50, 87), 0)
        legs(d, sitting, back, striped, lifting, spacing=spacing)
    # The rear crease crosses the colored patches on multicolor coats.
    # Wait until the knees are wide enough to contain the seated crease.
    if base == SEATED_WHITE and not (back and patches) and (fold is None or spread >= 3):
        for sign in (-1, 1):
            if (lifting and sign == 1) or sign == raised_hind:
                continue
            if back:
                crease = [(19, 64), (16, 60), (13, 58)]
            else:
                crease = [(19, 78), (16, 77), (12, 78), (12, 80), (6, 79), (2, 81)]
            d.line([(48 + sign * x, y) for x, y in crease], 2)
    paint(dst, a, base, patches)


@lru_cache(maxsize=128)
def straight_view(coat, left, right, tail, style, sitting, back, *, sleepy=False,
                  sway=0, ear=0):
    base = coats[coat][-1]
    striped = coat in ('Ginger', 'Gray tabby')
    head_marks, body_marks = markings(coat, style, back)
    dst = Image.new('RGBA', (96, 96))
    choice = tails(coat)[tail]
    if sitting and not back:
        curled_tail(dst, choice, sway, bend=round(sway / 2))
        dst = dst.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    elif not back:
        raised_tail(dst, choice)
    head = straight_head(base, striped, head_marks, left, right, back, sleepy=sleepy, ear=ear)
    # Place the shoulders in front of the nape only in the rear standing view.
    if back and not sitting:
        dst.alpha_composite(head, (0, 8))
    body_color = SEATED_WHITE if sitting and base == 'White' else base
    straight_body(dst, body_color, striped, body_marks, sitting, back)
    if not back or sitting:
        dst.alpha_composite(head, (0, 0 if sitting else 13))
    if back:
        rear_tail(dst, choice, sitting)
    return dst
