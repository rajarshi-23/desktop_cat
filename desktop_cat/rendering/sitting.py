"""Seated profile with a curled tail."""
from functools import lru_cache

from PIL import Image, ImageDraw

from .sprite_generator import SEATED_WHITE, TOE, coats, layer, paint, profile_head, tail_curve, tails


def curled_tail(dst, choice):
    color, pattern = choice
    a = tail_curve([[(33, 81), (15, 85), (5, 74), (9, 62)],
                    [(9, 62), (10, 58), (13, 56), (12, 51)]])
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
    # Sloping shoulder and a low, folded haunch.
    d.polygon([(23, 65), (39, 47), (47, 31), (68, 35), (72, 54),
               (69, 81), (55, 85), (33, 85)], 1)
    d.ellipse((20, 54, 55, 85), 1)
    d.ellipse((20, 53, 53, 82), 3)
    d.polygon([(24, 61), (37, 47), (46, 32), (68, 37), (67, 60),
               (53, 75), (31, 71)], 3)
    d.line([(27, 58), (38, 47), (43, 39)], 4, 2)
    d.ellipse((48, 35, 72, 64), 5)
    d.polygon([(52, 50), (61, 65), (70, 55)], 5)
    d.polygon([(52, 41), (59, 56), (61, 54), (64, 60), (70, 44)], 6)
    # The far wrist sits a little higher and behind the near one.
    d.polygon([(63, 62), (71, 56), (70, 74), (73, 82), (63, 83)], 1)
    d.polygon([(64, 61), (70, 58), (68, 74), (71, 81), (65, 81)], 3)
    d.ellipse((39, 48, 58, 70), 3)
    d.polygon([(43, 59), (58, 57), (59, 75), (62, 85), (49, 85)], 1)
    d.polygon([(42, 54), (56, 54), (57, 74), (60, 82), (51, 82)], 3)
    d.arc((42, 43, 64, 69), 139, 194, 2)
    d.line([(53, 65), (54, 73), (56, 79)], 4)
    d.ellipse((22, 56, 48, 81), 1)
    d.ellipse((21, 56, 46, 80), 3)
    d.arc((22, 56, 47, 80), 203, 293, 4, 2)
    d.polygon([(26, 76), (43, 74), (36, 81), (46, 83), (30, 83)], 3)
    if striped:
        for y in (63, 69):
            d.polygon([(21, y), (33, y + 1), (22, y + 4)], 2)
        d.polygon([(35, 50), (44, 56), (38, 47)], 2)
        d.arc((46, 59, 57, 67), 17, 161, 2, 2)
        d.arc((63, 58, 70, 64), 5, 172, 2, 2)
    if base == SEATED_WHITE:
        d.line([(57, 51), (59, 57), (59, 62)], 2)
        d.line([(34, 79), (39, 78), (44, 74)], 2)
        d.line([(65, 64), (66, 73), (67, 76)], 4)
    d.rounded_rectangle((35, 80, 49, 85), 3, 5)
    d.ellipse((40, 80, 47, 83), 6)
    d.line((45, 84, 45, 85), TOE)
    for x, y in ((63, 78), (50, 80)):
        d.rounded_rectangle((x - 1, y - 1, x + 12, y + 7), 3, 1)
        d.rounded_rectangle((x, y, x + 11, y + 7), 3, 5)
        d.ellipse((x + 2, y, x + 10, y + 4), 6)
        for toe in (6, 9):
            d.line((x + toe, y + 5, x + toe, y + 7), TOE)
    paint(dst, a, base, patches)


@lru_cache(maxsize=128)
def seated(coat, eye, tail, style):
    dst = Image.new('RGBA', (96, 96))
    base = coats[coat][-1]
    striped = coat in ('Ginger', 'Gray tabby')
    body_marks = []
    if coat in ('Calico', 'Black and white'):
        other = 'Brown' if coat == 'Calico' else 'Black'
        if style == 1:
            # Carry the back patch into the small gap below the nape tuft.
            body_marks = [(other, [(24, 31, 51, 67), (44, 32, 46, 34)]),
                          ('Black', [(12, 49, 43, 77)])]
        else:
            body_marks = [('Black', [(28, 33, 49, 55)]), (other, [(17, 58, 39, 76), (42, 53, 53, 65)])]
    curled_tail(dst, tails(coat)[tail])
    torso(dst, SEATED_WHITE if base == 'White' else base, striped, body_marks)
    profile_head(dst, base, coat, style, eye, -10, 1)
    return dst
