"""Front and rear views for the two static idle poses."""
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFilter

from .sitting import curled_tail
from .sprite_generator import SEATED_WHITE, TOE, coats, layer, outline, paint, relaxed_eye, tail_curve, tails


def raised_tail(dst, choice):
    color, pattern = choice
    a = tail_curve([[(48, 60), (48, 43), (60, 39), (52, 21)],
                    [(52, 21), (49, 13), (40, 15), (42, 7)]])
    clip = a.copy()
    d = ImageDraw.Draw(a)
    if pattern in ('both', 'rings'):
        for x, y, rise in [(53, 23, -3), (54, 31, 1), (53, 39, 4), (50, 47, 4)]:
            d.line((x - 6, y, x + 6, y + rise), 2, 3)
    d.arc((26, 12, 55, 43), 276, 359, 4, 2)
    a.paste(0, mask=clip.point([255] + [0] * 255))
    tip = [('White', [(32, 2, 54, 18)])] if pattern in ('both', 'tip') else []
    paint(dst, a, color, tip)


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


def straight_head(base, striped, patches, left, right, back):
    dst = Image.new('RGBA', (96, 96))
    a, d = layer()
    d.ellipse((28, 14, 68, 43), 1)
    d.ellipse((28, 13, 68, 41), 3)
    def points(sign, *pairs):
        return [(48 + sign * x, y) for x, y in pairs]

    for sign in (-1, 1):
        d.polygon(points(sign, (6, 17), (17, 6), (18, 6), (18, 25)), 3)
        d.polygon(points(sign, (17, 25), (22, 30), (19, 30), (20, 34), (12, 39)), 3)
        if back:
            d.polygon(points(sign, (8, 17), (17, 8), (16, 19)), 4)
        if striped:
            for y in (27, 32):
                d.polygon(points(sign, (19, y), (13, y + 2), (19, y + 3)), 2)
    d.ellipse((34, 14, 62, 29), 4)
    d.ellipse((31, 17, 65, 37), 3)
    if striped:
        for x in (42, 48, 54):
            d.polygon([(x - 2, 15), (x + 2, 15), (x, 30 if back else 21)], 2)
    if not back:
        d.ellipse((36, 30, 60, 41), 5)
        for x in (38, 48):
            d.ellipse((x, 31, x + 10, 37), 6)
    paint(dst, a, base, patches)
    if back:
        return dst
    d = ImageDraw.Draw(dst)
    for sign, eye in ((-1, right), (1, left)):
        d.polygon(points(sign, (10, 17), (17, 9), (16, 22)), outline)
        d.polygon(points(sign, (12, 17), (16, 12), (15, 20)), '#ee8477')
        d.line(points(sign, (13, 17), (15, 18)), '#ffb18d')
        relaxed_eye(d, eye, 48 + sign * 9, 27)
        d.line(points(sign, (0, 35), (2, 36), (4, 35)), outline)
        d.line(points(sign, (9, 33), (21, 32)), '#9b675f')
        d.line(points(sign, (9, 35), (19, 38)), '#9b675f')
    d.polygon([(46, 32), (50, 32), (48, 35)], outline)
    d.line((47, 32, 49, 32), '#db7375')
    return dst


def legs(d, sitting, back, striped):
    # Draw one side of the stance in distances from the chest centre.
    for side in (-1, 1):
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


def rear_tail(dst, choice, sitting):
    color, pattern = choice
    if sitting:
        curves = [[(48, 72), (43, 84), (24, 85), (16, 78)],
                  [(16, 78), (10, 73), (10, 66), (16, 61)]]
        rings = [(17, 73, 11, 80), (24, 77, 21, 86), (32, 76, 32, 87), (38, 74, 42, 84)]
        tip = (6, 53, 25, 69)
        highlight = [(14, 69), (15, 73), (19, 77), (24, 79)]
    else:
        curves = [[(48, 54), (56, 42), (83, 48), (85, 30)],
                  [(85, 30), (85, 21), (82, 15), (77, 14)]]
        rings = [(78, 28, 90, 29), (77, 34, 87, 40), (70, 38, 76, 48), (62, 40, 65, 52)]
        tip = (64, 4, 90, 21)
        highlight = [(82, 22), (83, 30), (81, 36), (76, 40)]
    a = tail_curve(curves)
    clip = a.copy()
    d = ImageDraw.Draw(a)
    if pattern in ('both', 'rings'):
        for line in rings:
            d.line(line, 2, 3)
    d.line(highlight, 4, 2)
    a.paste(0, mask=clip.point([255] + [0] * 255))
    marks = [('White', [tip])] if pattern in ('both', 'tip') else []
    # Leave the join open where the tail grows out of the rump.
    contour = a.point([0] + [255] * 255).filter(ImageFilter.MaxFilter(5))
    x, y = curves[0][0]
    start = 220 if sitting else 30
    ImageDraw.Draw(contour).pieslice((x - 11, y - 11, x + 11, y + 11), start, start + 128, 0)
    dst.paste(outline, (0, 0, 96, 96), contour)
    paint(dst, a, color, marks, width=0)


def straight_body(dst, base, striped, patches, sitting, back):
    a, d = layer()
    if sitting:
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
        if sitting:
            for x in (28, 57):
                d.rounded_rectangle((x, 78, x + 11, 85), 3, 5)
                d.arc((x - 1, 59, x + 11, 79), 194, 344, 4, 2)
    if back and sitting:
        d.arc((29, 55, 66, 83), 193, 239, 4, 2)
        d.arc((30, 55, 67, 83), 301, 347, 4, 2)
    else:
        if not sitting:
            d.rectangle((46, 70, 50, 87), 0)
        legs(d, sitting, back, striped)
    # The rear crease crosses the colored patches on multicolor coats.
    if base == SEATED_WHITE and not (back and patches):
        for sign in (-1, 1):
            if back:
                crease = [(19, 64), (16, 60), (13, 58)]
            else:
                crease = [(19, 78), (16, 77), (12, 78), (12, 80), (6, 79), (2, 81)]
            d.line([(48 + sign * x, y) for x, y in crease], 2)
    paint(dst, a, base, patches)


@lru_cache(maxsize=128)
def straight_view(coat, left, right, tail, style, sitting, back):
    base = coats[coat][-1]
    striped = coat in ('Ginger', 'Gray tabby')
    head_marks, body_marks = markings(coat, style, back)
    dst = Image.new('RGBA', (96, 96))
    choice = tails(coat)[tail]
    if sitting and not back:
        curled_tail(dst, choice)
        dst = dst.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    elif not back:
        raised_tail(dst, choice)
    head = straight_head(base, striped, head_marks, left, right, back)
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
