"""Run with Python and Pillow. Coordinates use a 64-unit design grid."""
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
out = Path(__file__).resolve().parent
ink, shade, rust, orange, sun, gold, cream, white, pink, rose = (
    '#382032','#993b30','#cb5126','#f47a28','#ffac42','#ffda82',
    '#ffe2b3','#fff7df','#ff9480','#be4951')

def sprite(n):
    im=Image.new('RGBA',(512,512))
    d=ImageDraw.Draw(im)
    def p(c,*v):
        d.polygon([int(x*8) for x in v],fill=c)
    # Hook tail
    p(orange,23,39,16,39,13,36,12,30,12,23,10,20,7,19,4,20,2,23,2,27,4,29,5,37,7,42,12,46,19,48,24,46)
    p(rust,4,28,8,29,9,37,12,41,19,43,22,47,14,47,8,43,5,38)
    p(shade,12,45,15,40,19,39,17,47)
    p(rust,5,33,12,31,12,35,5,37)
    p(cream,2,23,4,20,7,19,10,20,12,24,9,26,5,28,2,27)
    p(white,2,23,4,20,8,20,5,22,4,26,2,26)
    # Far paws
    for x in (25,43):
        p(ink,x-3,40,x+6,40,x+5,51,x+8,53,x+8,56,x+6,57,x,57,x-2,55)
        p(shade,x-1,42,x+5,42,x+4,52,x+6,54,x,54)
        p(cream,x,52,x+5,52,x+7,54,x+7,56,x,56)
    # Back, haunch and front leg
    p(ink,14,45,15,37,19,32,25,29,43,28,49,37,45,49,44,53,47,55,47,58,45,59,37,59,35,57,35,50,27,50,24,54,27,56,27,59,16,59,14,56)
    p(orange,15,45,16,37,20,33,25,30,42,29,48,37,44,49,43,54,46,56,45,58,37,58,36,56,36,48,26,49,23,54,26,56,25,58,17,58,15,56)
    p(sun,16,40,17,36,21,33,26,30,36,30,35,36,24,36)
    p(rust,20,34,23,32,25,40,22,38)
    p(rust,27,30,31,30,30,38,28,36)
    p(rust,16,40,21,41,16,44)
    p(rust,15,46,21,46,15,49)
    p(rust,24,40,28,42,30,46,36,45,34,39,43,41,43,54,39,54,36,48,26,50,23,54,20,54,24,49,27,46,27,43)
    p(cream,28,47,37,44,36,49,26,49)
    p(cream,37,39,49,36,46,46,43,50,40,46,40,48,37,44)
    for x in (15,36):
        p(cream,x,54,x+8,53,x+10,55,x+10,58,x+2,58,x,57)
        p(white,x+2,54,x+8,53,x+10,55,x+10,56,x+1,56)
        if n>=64:
            p('#d08c69',x+7,56,x+7,58,x+6,58,x+6,57)
    # Ears and face
    p(ink,31,25,30,10,32,6,35,6,43,13,48,13,55,5,58,5,59,9,58,23,61,28,61,34,57,39,51,42,41,42,33,39,28,34,30,32,28,31)
    p(orange,32,25,31,10,33,7,35,7,43,15,49,14,56,6,57,6,58,10,57,24,60,28,60,34,56,38,51,41,41,41,34,38,30,34,33,32,30,30)
    p(rose,34,22,33,10,41,17)
    p(pink,35,20,34,13,39,17)
    p(rose,51,16,56,9,56,21)
    p(pink,53,16,56,12,56,19)
    p(sun,33,24,38,18,43,14,49,14,55,18,58,25,53,23,48,27,40,23)
    p(rust,41,16,45,14,46,22)
    p(rust,48,14,52,16,49,22)
    p(rust,31,25,38,27,31,29)
    p(rust,32,31,38,31,34,34)
    p(cream,33,36,40,34,46,32,50,27,53,32,59,33,58,36,52,40,49,41,41,41)
    p(white,42,34,48,32,50,29,53,32,59,33,57,37,51,38,49,37,46,38,42,36)
    for x,w in [(40,6),(54,4)]:
        p(ink,x,26,x+2,24,x+w,24,x+w,31,x+w-2,32,x,31)
        if n>=64:
            p('#408573',x+1,28,x+w-1,28,x+w-1,31,x+1,31)
            p('#97e49c',x+1,30,x+w-1,30,x+w-1,31,x+1,31)
        p(white,x+1,25,x+3,25,x+3,27,x+1,27)
    p(ink,48,32,54,32,51,35)
    if n>=64:
        p(pink,49,32,53,32,51,34)
        d.line([(380,283),(394,290),(408,278),(422,290),(435,282)],ink,9)
        d.line([(294,264),(332,270)],pink,14)
    if n==128:
        for x,y in [(350,272),(365,277),(355,285),(447,274),(439,280)]:
            d.rectangle((x,y,x+5,y+5),fill=shade)
        for y in [276,294]:
            d.line([(344,y),(280,y+(y-282))],shade,5)
    im=im.resize((n,n),Image.Resampling.NEAREST)
    border=Image.new('RGBA',im.size,ink)
    border.putalpha(im.getchannel('A').filter(ImageFilter.MaxFilter(5 if n==128 else 3)))
    border.alpha_composite(im)
    if n==32:
        small=ImageDraw.Draw(border)
        for x in (20,27):
            small.rectangle((x,12,x+2,15),fill=ink)
            small.point((x+1,12),fill=white)
            small.line((x,14,x+1,14),fill='#78ce98')
        small.rectangle((24,16,26,16),fill=ink)
        small.point((25,16),fill=pink)
        small.point((25,17),fill=ink)
        small.point((24,18),fill=ink)
        small.point((26,18),fill=ink)
        border=border.crop((0,1,32,33))
    assert border.getbbox()[3]==n*15//16
    return border

sheet=Image.new('RGB',(816,296),'#253044')
draw=ImageDraw.Draw(sheet)
for i,n in enumerate((32,64,128)):
    cat=sprite(n)
    cat.save(out/f'ginger_{n}.png')
    big=cat.resize((256,256),Image.Resampling.NEAREST)
    sheet.paste(big,(8+i*272,0),big)
    draw.text((136+i*272,268),f'{n} x {n}',fill=white,anchor='mm')
    print(n,cat.getbbox(),set(cat.getchannel('A').getdata()))
sheet.save(out/'ginger_preview.png')

