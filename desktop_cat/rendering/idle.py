"""Front and rear views for the two static idle poses."""
from functools import lru_cache

from PIL import Image, ImageDraw

from .sitting import curled_tail
from .sprite_generator import coats, layer, outline, paint, relaxed_eye, tail_curve, tails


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


def straight_body(dst, base, striped, patches, sitting, back):
    a, d = layer()
    if sitting:
        d.ellipse((26, 46, 70, 86), 1)
        d.ellipse((27, 47, 69, 84), 3)
        d.rounded_rectangle((29, 66, 67, 87), 8, 1)
        d.ellipse((28, 51, 68, 84), 3)
    else:
        for x in (32, 54):
            d.rounded_rectangle((x, 56, x + 10, 81), 4, 1)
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
        for x in (34, 51):
            d.rounded_rectangle((x - 1, 56, x + 11, 86), 5, 1)
            d.rounded_rectangle((x, 55, x + 10, 83), 5, 3)
            d.line((x + 2, 64, x + 2, 78), 4)
            if striped:
                d.arc((x, 61, x + 10, 68), 10, 170, 2, 2)
            d.rounded_rectangle((x - 1, 80, x + 11, 87), 3, 5)
            d.ellipse((x + 1, 80, x + 9, 84), 6)
            for toe in (3, 7):
                d.line((x + toe, 86, x + toe, 87), 2)
    paint(dst, a, base, patches)


@lru_cache(maxsize=128)
def straight_view(coat, left, right, tail, style, sitting, back):
    base = coats[coat][-1]
    striped = coat in ('Ginger', 'Gray tabby')
    head_marks, body_marks = markings(coat, style, back)
    dst = Image.new('RGBA', (96, 96))
    choice = tails(coat)[tail]
    if sitting:
        curled_tail(dst, choice)
        if not back:
            dst = dst.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    elif not back:
        raised_tail(dst, choice)
    head = straight_head(base, striped, head_marks, left, right, back)
    # The shoulders hide the nape from behind. The tail overlaps the spine.
    if back and not sitting:
        dst.alpha_composite(head, (0, 8))
    straight_body(dst, base, striped, body_marks, sitting, back)
    if back and not sitting:
        raised_tail(dst, choice)
    else:
        dst.alpha_composite(head, (0, 0 if sitting else 13))
    return dst
