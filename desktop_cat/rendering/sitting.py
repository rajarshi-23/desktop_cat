"""Seated idle pose with a forward gaze and a curled tail."""
from functools import lru_cache

from PIL import Image, ImageDraw

from .sprite_generator import coats, eyes, layer, outline, paint, tail_curve, tails


def curled_tail(dst, choice):
    color, pattern = choice
    a = tail_curve([[(33, 81), (15, 85), (5, 74), (9, 62)],
                    [(9, 62), (10, 58), (15, 56), (14, 51)]])
    clip = a.copy()
    d = ImageDraw.Draw(a)
    if pattern in ('rings', 'both'):
        for x, y in [(7, 61), (5, 68), (8, 76)]:
            d.line((x - 2, y, x + 8, y + (3 if y == 61 else -4)), 2, 3)
    d.arc((6, 52, 37, 82), 166, 235, 4, 2)
    a.paste(0, mask=clip.point([255] + [0] * 255))
    tip = [('White', [(6, 44, 22, 60)])] if pattern in ('tip', 'both') else []
    paint(dst, a, color, tip)


def torso(dst, base, striped, patches):
    a, d = layer()
    d.polygon([(26, 65), (48, 35), (70, 36), (73, 54),
               (71, 68), (70, 85), (31, 87)], 1)
    d.ellipse((21, 52, 56, 87), 1)
    d.ellipse((22, 51, 54, 84), 3)
    d.polygon([(25, 62), (48, 34), (68, 38), (71, 54),
               (65, 80), (34, 81)], 3)
    d.line([(30, 57), (44, 40)], 4, 2)
    # The bib tapers between the forelegs.
    d.ellipse((48, 36, 72, 61), 5)
    d.polygon([(49, 51), (60, 72), (70, 53)], 5)
    d.polygon([(54, 43), (60, 59), (62, 55), (64, 58), (69, 43)], 6)
    d.polygon([(58, 64), (62, 68), (64, 86), (54, 86)], 1)
    d.line((60, 72, 60, 86), 2, 2)
    for x in (47, 62):
        d.polygon([(x, 59), (x + 9, 65), (x + 9, 84), (x, 84)], 3)
        d.line((x + 1, 66, x + 1, 81), 4)
    # Folded thigh, heel and the little back foot.
    d.arc((22, 54, 49, 85), 255, 405, 1, 2)
    d.ellipse((25, 56, 46, 81), 3)
    d.arc((23, 54, 47, 81), 196, 277, 4, 2)
    if striped:
        for y in (62, 69):
            d.polygon([(23, y), (35, y + 1), (23, y + 4)], 2)
        for x in (46, 62):
            d.arc((x, 65, x + 10, 72), 10, 170, 2, 2)
        d.polygon([(37, 49), (44, 55), (40, 45)], 2)
    d.rounded_rectangle((32, 82, 46, 87), 3, 5)
    d.ellipse((36, 82, 44, 85), 6)
    for x in (45, 61):
        d.rounded_rectangle((x - 1, 80, x + 13, 87), 3, 1)
        d.rounded_rectangle((x, 79, x + 12, 87), 3, 5)
        d.ellipse((x + 2, 80, x + 10, 84), 6)
        for toe in (4, 8):
            d.line((x + toe, 85, x + toe, 87), 2)
    paint(dst, a, base, patches)


def points(side, *coords):
    """Reflect facial details about the nose at x=60."""
    return [(60 + side * x, y) for x, y in coords]


def face(dst, base, striped, patches, near, far):
    a, d = layer()
    d.ellipse((40, 13, 80, 44), 1)
    d.ellipse((40, 12, 80, 42), 3)
    for side in (-1, 1):
        d.polygon(points(side, (6, 16), (16, 6), (18, 6), (19, 25)), 3)
        d.polygon(points(side, (17, 25), (22, 29), (19, 30), (21, 34), (12, 38)), 3)
        if striped:
            for y in (28, 33):
                d.polygon(points(side, (19, y), (13, y + 1), (19, y + 3)), 2)
    d.ellipse((46, 13, 74, 29), 4)
    d.ellipse((43, 17, 77, 35), 3)
    if striped:
        for x in (54, 60, 66):
            d.polygon([(x - 2, 14), (x + 2, 14), (x, 22 if x == 60 else 19)], 2)
    d.ellipse((47, 31, 73, 42), 5)
    d.ellipse((50, 32, 60, 38), 6)
    d.ellipse((60, 32, 70, 38), 6)
    paint(dst, a, base, patches)
    d = ImageDraw.Draw(dst)
    for side, eye in ((-1, near), (1, far)):
        d.polygon(points(side, (10, 17), (17, 9), (17, 21)), outline)
        d.polygon(points(side, (12, 17), (16, 12), (16, 20)), '#ee8477')
        d.line(points(side, (14, 17), (15, 18)), '#ffb18d')
        x = 60 + side * 9
        dark, light = eyes[eye]
        d.ellipse((x - 4, 23, x + 4, 31), '#291c30')
        d.ellipse((x - 3, 25, x + 3, 31), dark)
        d.ellipse((x - 2, 28, x + 2, 31), light)
        d.ellipse((x - 2, 24, x + 2, 29), '#21182a')
        d.rectangle((x - 2, 25, x - 1, 26), '#fffdf5')
        d.point((x + 1, 30), '#fff1d1')
        d.line(points(side, (0, 36), (2, 37), (4, 36)), outline)
        d.line(points(side, (10, 34), (21, 33)), '#9b675f')
        d.line(points(side, (10, 36), (20, 39)), '#9b675f')
    d.polygon([(58, 33), (62, 33), (60, 36)], outline)
    d.line((59, 33, 61, 33), '#db7375')


@lru_cache(maxsize=128)
def seated(coat, near, far, tail, style):
    dst = Image.new('RGBA', (96, 96))
    base = coats[coat][-1]
    striped = coat in ('Ginger', 'Gray tabby')
    body_marks, head_marks = [], []
    if coat in ('Calico', 'Black and white'):
        other = 'Brown' if coat == 'Calico' else 'Black'
        if style == 1:
            body_marks = [(other, [(24, 31, 51, 67)]), ('Black', [(12, 49, 43, 77)])]
            head_marks = [(other, [(33, 0, 60, 34)]), ('Black', [(60, 0, 86, 32)])]
        else:
            body_marks = [('Black', [(28, 33, 49, 55)]), (other, [(17, 58, 39, 76), (42, 53, 53, 65)])]
            head_marks = [('Black', [(34, 0, 55, 25)]), (other, [(64, 1, 86, 31)])]
    curled_tail(dst, tails(coat)[tail])
    torso(dst, base, striped, body_marks)
    face(dst, base, striped, head_marks, near, far)
    return dst
