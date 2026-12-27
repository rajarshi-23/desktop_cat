"""Seated idle pose with a forward gaze and a curled tail."""
from functools import lru_cache

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from .sprite_generator import coats, eyes, layer, outline, paint, tail_curve, tails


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
    d.rounded_rectangle((35, 80, 49, 85), 3, 5)
    d.ellipse((40, 80, 47, 83), 6)
    d.line((45, 84, 45, 85), 2)
    for x, y in ((63, 78), (50, 80)):
        d.rounded_rectangle((x - 1, y - 1, x + 12, y + 7), 3, 1)
        d.rounded_rectangle((x, y, x + 11, y + 7), 3, 5)
        d.ellipse((x + 2, y, x + 10, y + 4), 6)
        for toe in (6, 9):
            d.line((x + toe, y + 5, x + toe, y + 7), 2)
    paint(dst, a, base, patches)


def eye_detail(d, x, side, color):
    dark, light = eyes[color]
    # Raise the outer corner, with a single glint above the iris.
    d.ellipse((x - 5, 26, x + 5, 34), '#291c30')
    d.polygon([(x, 26), (x + 6 * side, 27), (x + 4 * side, 30)], '#291c30')
    d.ellipse((x - 4, 28, x + 4, 34), dark)
    d.ellipse((x - 3, 31, x + 3, 34), light)
    d.ellipse((x - 2, 26, x + 4, 32), '#21182a')
    d.rectangle((x - 1, 28, x, 29), '#fffdf5')
    d.point((x + 2, 33), '#fff1d1')


def face(dst, base, striped, patches, near, far):
    a, d = layer()
    # Unequal ears and a forward muzzle turn the head toward the body direction.
    d.polygon([(64, 21), (78, 8), (79, 8), (78, 28)], 1)
    d.ellipse((39, 15, 81, 47), 1)
    d.ellipse((39, 15, 81, 45), 3)
    d.polygon([(42, 29), (36, 34), (40, 34), (38, 38), (51, 43)], 3)
    d.polygon([(78, 30), (83, 34), (80, 34), (81, 37), (74, 41)], 3)
    d.polygon([(41, 28), (39, 8), (41, 7), (56, 19)], 3)
    d.ellipse((48, 15, 75, 29), 4)
    d.ellipse((43, 19, 78, 39), 3)
    if striped:
        for x in (56, 62, 68):
            d.polygon([(x - 2, 16), (x + 2, 16), (x, 24 if x == 62 else 21)], 2)
        for y in (30, 35):
            d.polygon([(40, y), (48, y + 2), (40, y + 3)], 2)
            d.polygon([(80, y), (77, y + 2), (80, y + 3)], 2)
    d.ellipse((48, 33, 77, 45), 5)
    d.ellipse((54, 34, 65, 41), 6)
    d.ellipse((64, 34, 73, 41), 6)
    # Overlap the bib with a fur shadow instead of a heavy line below the chin.
    contour = a.point([0] + [255] * 255).filter(ImageFilter.MaxFilter(5))
    dst.paste(outline, (0, 0, 96, 96), ImageChops.subtract(contour, dst.getchannel('A')))
    paint(dst, a, base, patches, width=0)
    d = ImageDraw.Draw(dst)
    d.polygon([(43, 24), (41, 11), (51, 20)], outline)
    d.polygon([(44, 23), (43, 15), (49, 20)], '#ee8477')
    d.line([(44, 21), (45, 19), (47, 21)], '#ffb18d')
    d.polygon([(71, 18), (77, 12), (76, 22)], outline)
    d.polygon([(73, 18), (76, 15), (75, 20)], '#ee8477')
    eye_detail(d, 53, -1, near)
    eye_detail(d, 72, 1, far)
    d.polygon([(62, 35), (66, 35), (64, 39)], outline)
    d.line((63, 35, 65, 35), '#db7375')
    d.line([(60, 39), (62, 40), (64, 39), (66, 40), (68, 39)], outline)
    for x, end in ((55, 39), (73, 83)):
        d.line((x, 37, end, 36), '#9b675f')
        d.line((x, 39, end, 41), '#9b675f')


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
            head_marks = [(other, [(31, 0, 63, 37)]), ('Black', [(62, 0, 88, 35)])]
        else:
            body_marks = [('Black', [(28, 33, 49, 55)]), (other, [(17, 58, 39, 76), (42, 53, 53, 65)])]
            head_marks = [('Black', [(34, 0, 55, 25)]), (other, [(64, 1, 86, 31)])]
    curled_tail(dst, tails(coat)[tail])
    torso(dst, base, striped, body_marks)
    face(dst, base, striped, head_marks, near, far)
    return dst
