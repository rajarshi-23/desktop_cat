"""Draw indexed fur masks, outlines and colored patches."""
from functools import lru_cache

from PIL import Image, ImageColor, ImageDraw, ImageFilter

from .palette import SEATED_WHITE, outline, tones


@lru_cache(None)
def rgb(value):
    return ImageColor.getrgb(value)


def layer():
    a=Image.new('L',(96,96))
    return a,ImageDraw.Draw(a)


def paint(dst,a,color,patches=(),width=2):
    # Zero is clear, 1–6 are fur tones and 7 separates the toes.
    mask=a.point([0]+[255]*255)
    if width:
        dst.paste(outline,(0,0,96,96),mask.filter(ImageFilter.MaxFilter(2*width+1)))
    def shade_map(name):
        fur = tones[name]
        toe = '#786b86' if name in ('White', SEATED_WHITE) else fur[1]
        palette = fur + (toe,)
        return Image.merge('RGB', tuple(
            a.point([0] + [rgb(v)[i] for v in palette] + [0] * (255 - len(palette)))
            for i in range(3)))
    tile=shade_map(color)
    for name,ovals in patches:
        patch,d=layer()
        for box in ovals: d.ellipse(box,255)
        tile.paste(shade_map(name),mask=patch)
    dst.paste(tile,mask=mask)
