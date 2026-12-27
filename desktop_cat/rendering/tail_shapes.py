"""Tail paths, rings and tips for all views."""
from PIL import ImageDraw, ImageFilter

from .palette import outline
from .layers import layer, paint


def tail_curve(segments):
    a,d=layer()
    # Cubic curves sampled as overlapping disks give a tapered hook.
    for seg,points in enumerate(segments):
        for i in range(81):
            t=i/80
            weights=((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3)
            x,y=[round(sum(v*w for v,w in zip(values,weights))) for values in zip(*points)]
            r=round(5-1.4*t) if not seg else round(3.6-1.1*t)
            d.ellipse((x-r,y-r,x+r,y+r),1)
            d.ellipse((x-r+1,y-r,x+r,y+r-1),3)
    return a.filter(ImageFilter.MedianFilter(3))


def draw_tail(dst,choice):
    color,pattern=choice
    a=tail_curve([[(28,50),(1,48),(2,22),(14,16)],
                  [(14,16),(17,13),(22,12),(26,13)]])
    d=ImageDraw.Draw(a)
    clip=a.copy()
    if pattern in ('both','rings'):
        for box in [(-1,22,18,31),(0,29,21,39),(9,32,26,47)]:
            d.arc(box,20,166,2,4)
    d.arc((6,11,35,38),186,263,4,2)
    a.paste(0,mask=clip.point([255]+[0]*255))
    tip=[('White',[(10,4,34,18),(9,11,18,20)])] if pattern in ('both','tip') else []
    paint(dst,a,color,tip)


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
