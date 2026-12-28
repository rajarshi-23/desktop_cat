"""Shared eye design and heads for profile, front and rear views."""
from PIL import Image, ImageDraw

from .palette import eyes, outline
from .layers import layer, paint, rgb


def relaxed_eye(d, eye, x=78, y=29):
    if eye is None:
        d.line([(x-4, y), (x-2, y+2), (x+2, y+2), (x+4, y)], '#21182a', 2)
        return
    dark, light = eyes[eye]
    # Same lid, iris, forward gaze and catchlights for every visible eye.
    d.ellipse((x-4, y-4, x+4, y+4), '#291c30')
    d.ellipse((x-3, y-2, x+3, y+4), dark)
    d.ellipse((x-2, y+1, x+3, y+4), light)
    d.ellipse((x-1, y-3, x+3, y+2), '#21182a')
    d.rectangle((x-2, y-2, x-1, y-1), '#fffdf5')
    d.point((x+2, y+3), '#fff1d1')


def head(dst,base,coat,style,eye):
    a,d=layer()
    d.polygon([(72,20),(83,10),(84,10),(83,27)],1)
    d.ellipse((56,17,87,44),1)
    d.ellipse((56,17,87,42),3)
    d.polygon([(57,31),(54,34),(58,34),(56,37),(65,40)],3)
    d.polygon([(58,26),(60,11),(61,10),(64,11),(73,21)],3)
    d.ellipse((62,18,84,29),4)
    d.ellipse((60,21,83,37),3)
    d.ellipse((69,32,89,42),5)
    d.ellipse((77,30,90,39),6)
    if coat in ('Ginger','Gray tabby'):
        d.polygon([(71,18),(76,18),(73,24)],2)
        d.polygon([(78,19),(82,21),(78,24)],2)
        for y in (29,34):
            d.polygon([(58,y),(68,y+2),(59,y+3)],2)
    marks=[]
    if coat in ('Black and white','Calico'):
        other='Brown' if coat=='Calico' else 'Black'
        # Cover the tip of the nape tuft with the same patch as the cheek.
        marks=[(other,[(51,3,74,36),(55,23,66,40),(53,33,56,35)]),('Black',[(70,5,91,29),(75,19,84,33)])] if style==1 else [('Black',[(51,3,71,30)]),(other,[(75,8,92,26)])]
    # Let the coat continue through the nape without a dark collar.
    paint(dst,a,base,marks)
    d=ImageDraw.Draw(dst)
    d.polygon([(61,25),(62,13),(70,22)],outline)
    d.polygon([(62,24),(63,16),(68,22)],'#ee8477')
    d.line([(63,23),(63,21),(65,22)],'#ffb18d')
    relaxed_eye(d,eye)
    d.polygon([(87,32),(91,32),(89,35)],outline)
    d.line((88,32,90,32),'#db7375')
    d.line([(88,35),(87,37),(84,38),(82,37)],outline)
    for y in (36,38):
        d.line((78,y,67,y+(y-36)*2),'#9b675f')
    d.point((80,35),'#a26756')


def profile_head(dst, base, coat, style, eye, dx, dy):
    profile = Image.new('RGBA', dst.size)
    head(profile, base, coat, style, eye)
    # Let the cheek overlap the neck without drawing a collar.
    ink = rgb(outline)
    for x in range(52, 82):
        for y in range(31, 47):
            below = dst.getpixel((x + dx, y + dy))
            if profile.getpixel((x, y))[:3] == ink and below[3] and below[:3] != ink:
                profile.putpixel((x, y), (0, 0, 0, 0))
    dst.alpha_composite(profile, (dx, dy))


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
