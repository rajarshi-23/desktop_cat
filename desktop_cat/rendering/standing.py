"""Standing side profile and paw placement."""
from functools import lru_cache

from PIL import Image

from .palette import TOE, coats, tails
from .heads import profile_head
from .layers import layer, paint
from .tail_shapes import draw_tail


def body(dst,base,coat,style):
    a,d=layer()
    # Far legs, staggered behind the weight-bearing pair.
    d.polygon([(26,54),(50,56),(37,76),(41,83),(34,85),(26,75)],1)
    d.polygon([(61,52),(76,48),(73,70),(73,83),(66,83)],1)
    for x in (34,66):
        d.rounded_rectangle((x,82,x+10,86),2,2)
    paint(dst,a,base)
    a,d=layer()
    trunk(d)
    fixed_legs(d)
    finish(dst,a,d,base,coat,style)


def trunk(d):
    d.ellipse((18,36,75,68),1)
    d.ellipse((19,35,76,65),3)
    d.polygon([(33,37),(49,34),(55,30),(61,22),(76,24),(78,43),(74,54),(66,66),(43,61)],3)
    d.ellipse((26,36,58,45),4)
    d.ellipse((31,39,62,57),3)
    d.ellipse((33,54,67,66),5)
    d.ellipse((38,45,59,58),3)
    d.ellipse((43,49,56,60),3)


def fixed_legs(d):
    # A forward knee and a rearward hock.
    d.ellipse((17,39,42,68),1)
    d.polygon([(19,51),(38,56),(33,68),(23,75),(24,85),(17,85),(14,72),(18,63)],1)
    d.ellipse((17,39,40,65),3)
    d.polygon([(19,55),(32,63),(28,68),(20,74),(21,84),(17,84),(15,72),(19,62)],3)
    d.arc((18,40,40,60),187,269,4,2)
    # Near shoulder, chest and straight foreleg.
    # Taper the bib over the shoulder, then carry the weight into the paw.
    d.ellipse((55,32,77,60),5)
    d.ellipse((50,38,69,64),3)
    d.polygon([(53,57),(69,54),(66,65),(65,76),(67,84),(58,84),(56,69)],1)
    d.polygon([(54,50),(69,49),(65,64),(63,74),(65,82),(59,82),(57,68)],3)
    d.polygon([(71,37),(78,37),(76,48),(73,53),(73,50),(69,55),(70,48)],6)
    d.arc((51,41,70,66),147,211,2,1)
    for x in (17,58):
        paw(d, x, 0)


def paw(d, x, lift):
    y = 87 - lift
    d.rounded_rectangle((x,y-7,x+8,y),2,5)
    d.rounded_rectangle((x,y-4,x+12,y),2,5)
    d.ellipse((x+3,y-5,x+11,y-1),6)
    d.line((x+8,y-1,x+8,y),TOE)


def finish(dst,a,d,base,coat,style,phase=0):
    clip=a.copy()
    if not phase and coat in ('Ginger','Gray tabby'):
        for x,y in [(29,36),(37,35),(45,34),(53,33)]:
            d.polygon([(x,y),(x+5,y),(x+3,y+5),(x-1,y+11),(x,y+4)],2)
        for y in (51,57):
            d.polygon([(17,y),(26,y+2),(21,y+4),(17,y+4)],2)
        d.arc((53,57,71,68),47,151,2,2)
    a.paste(0,mask=clip.point([255]+[0]*255))
    marks=[]
    if coat in ('Black and white','Calico'):
        other='Brown' if coat=='Calico' else 'Black'
        # The shoulder rotates forward over the haunch as the spine tilts.
        if style == 1:
            marks = [(other, [(26, 28+phase, 59-2*phase, 54+3*phase),
                              (48-phase, 24+2*phase, 69-5*phase, 46-2*phase)]),
                     ('Black', [(10, 29+5*phase, 36+2*phase, 58+5*phase),
                                (15, 45+4*phase, 29+2*phase, 66+3*phase)])]
        else:
            marks = [('Black', [(27, 28+phase, 54-phase, 49+2*phase),
                                (40, 44+phase, 50, 54)]),
                     (other, [(11+phase, 46+3*phase, 29+2*phase, 65+3*phase),
                              (52-2*phase, 35+4*phase, 68-4*phase, 57+2*phase)])]
    paint(dst,a,base,marks)


@lru_cache(maxsize=128)
def standing(coat,eye,tail,style,sway=0):
    dst=Image.new('RGBA',(96,96))
    base=coats[coat][-1]
    draw_tail(dst,tails(coat)[tail], sway)
    body(dst,base,coat,style)
    profile_head(dst, base, coat, style, eye, 0, -4)
    return dst
