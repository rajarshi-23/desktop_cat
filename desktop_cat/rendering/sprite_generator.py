"""Run with Python and Pillow. Coordinates use a 96-unit design grid."""
from PIL import Image, ImageDraw, ImageFilter
from PIL import ImageColor
from functools import lru_cache

@lru_cache(None)
def rgb(value):
    return ImageColor.getrgb(value)

eyes={'Green':('#348469','#96ec95'),'Amber':('#c37219','#ffdc57'),
      'Blue':('#2773b5','#67dcff'),'Copper':('#aa4322','#ff9951'),
      'Hazel':('#7a8539','#dbc958')}
coats={'Ginger':('Ginger',),'Black':('Black',),'White':('White',),
       'Black and white':('Black','White'),'Calico':('Brown','Black','White'),
       'Gray tabby':('Gray',)}
def tails(coat):
    options={}
    for color in coats[coat]:
        options[color+' solid']=(color,'solid')
        if color in ('Gray','Ginger','Brown'):
            options[color+' rings']=(color,'rings')
        if color!='White' and coat!='Black':
            options[color+' white tip']=(color,'tip')
            if color!='Black':
                options[color+' rings and white tip']=(color,'both')
    return options

# Each part has a local coat mask. The same light and shadow follow every color.
SEATED_WHITE = "Seated white"
TOE = 7
tones={
 'Ginger':('#ae4222','#d65724','#f88730','#ffb743','#ffdfa1','#fff3d3'),
 'Gray':('#45445d','#585976','#888ea9','#b1bfd4','#dfe6ef','#fffafa'),
 'Brown':('#713421','#974222','#c06a32','#e58a42','#db803b','#ef9a51'),
 'Black':('#302e46','#39364e','#42425c','#71738e','#53546d','#64657f'),
 # Cool midtones separate the seated legs from the white bib and paws.
 SEATED_WHITE:('#91869e','#afa4bd','#ebe6e7','#fffdf9','#fffaf7','#ffffff'),
 'White':('#aca2b9','#cfc8d6','#f5eee9','#fffdf5','#fff7f2','#ffffff')}
outline='#311e32'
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

def body(dst,base,coat,style):
    a,d=layer()
    # Far legs, staggered behind the weight-bearing pair.
    d.polygon([(26,54),(50,56),(37,76),(41,83),(34,85),(26,75)],1)
    d.polygon([(61,52),(76,48),(73,70),(73,83),(66,83)],1)
    for x in (34,66):
        d.rounded_rectangle((x,82,x+10,86),2,2)
    paint(dst,a,base)
    a,d=layer()
    d.ellipse((18,36,75,68),1)
    d.ellipse((19,35,76,65),3)
    d.polygon([(33,37),(49,34),(55,30),(61,22),(76,24),(78,43),(74,54),(66,66),(43,61)],3)
    d.ellipse((26,36,58,45),4)
    d.ellipse((31,39,62,57),3)
    d.ellipse((33,54,67,66),5)
    d.ellipse((38,45,59,58),3)
    d.ellipse((43,49,56,60),3)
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
        d.rounded_rectangle((x,80,x+8,87),2,5)
        d.rounded_rectangle((x,83,x+12,87),2,5)
        d.ellipse((x+3,82,x+11,86),6)
        d.line((x+8,86,x+8,87),TOE)
    clip=a.copy()
    if coat in ('Ginger','Gray tabby'):
        for x,y in [(29,36),(37,35),(45,34),(53,33)]:
            d.polygon([(x,y),(x+5,y),(x+3,y+5),(x-1,y+11),(x,y+4)],2)
        for y in (51,57):
            d.polygon([(17,y),(26,y+2),(21,y+4),(17,y+4)],2)
        d.arc((53,57,71,68),47,151,2,2)
    a.paste(0,mask=clip.point([255]+[0]*255))
    marks=[]
    if coat in ('Black and white','Calico'):
        other='Brown' if coat=='Calico' else 'Black'
        marks=[(other,[(26,28,59,54),(48,24,69,46)]),('Black',[(10,29,36,58),(15,45,29,66)])] if style==1 else [('Black',[(27,28,54,49),(40,44,50,54)]),(other,[(11,46,29,65),(52,35,68,57)])]
    paint(dst,a,base,marks)

def relaxed_eye(d, eye, x=78, y=29):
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

@lru_cache(maxsize=128)
def _render(coat,eye,tail,style):
    dst=Image.new('RGBA',(96,96))
    base=coats[coat][-1]
    draw_tail(dst,tails(coat)[tail])
    body(dst,base,coat,style)
    profile_head(dst, base, coat, style, eye, 0, -4)
    return dst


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


def render(coat='Ginger',left='Green',right=None,tail=None,style=1,facing="Right",pose="Standing"):
    """Return an independent 96x96 RGBA image. Eye names refer to the cat's sides."""
    if coat not in coats: raise ValueError('Unknown coat')
    if right is None: right=left
    if left not in eyes or right not in eyes: raise ValueError('Unknown eye color')
    if tail is None: tail=list(tails(coat))[-1] if coat in ('Ginger','Gray tabby') else next(iter(tails(coat)))
    if tail not in tails(coat): raise ValueError('Tail incompatible with coat')
    if style not in (1,2): raise ValueError('Unknown patch layout')
    if facing not in ('Right', 'Left', 'Front', 'Back'):
        raise ValueError('Unknown direction')
    if pose not in ('Standing', 'Sitting'):
        raise ValueError('Unknown pose')
    if facing in ('Front', 'Back'):
        from .idle import straight_view
        back = facing == 'Back'
        return straight_view(coat, None if back else left, None if back else right,
                             tail, style, pose == 'Sitting', back).copy()
    eye = right if facing == 'Right' else left
    if pose == 'Sitting':
        from .sitting import seated
        profile = seated(coat, eye, tail, style)
    else:
        profile = _render(coat, eye, tail, style)
    return profile.copy() if facing == 'Right' else profile.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
