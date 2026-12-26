"""Run with Python and Pillow. Coordinates use a 64-unit design grid."""
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
out = Path(__file__).resolve().parent
ink, shade, rust, orange, sun, gold, cream, white, pink, rose = (
    '#382032','#993b30','#cb5126','#f47a28','#ffac42','#ffda82',
    '#ffe2b3','#fff7df','#ff9480','#be4951')

def template():
    n=128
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
    tail=im
    im=Image.new('RGBA',(512,512))
    d=ImageDraw.Draw(im)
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
        p("#feffff",x+1,25,x+3,25,x+3,27,x+1,27)
    p(ink,48,32,54,32,51,35)
    if n>=64:
        p(pink,49,32,53,32,51,34)
        d.line([(380,283),(394,290),(408,278),(422,290),(435,282)],ink,9)
        d.line([(294,264),(332,270)],pink,14)
    tail_mask=Image.new('L',im.size)
    tail_mask.paste(tail.getchannel('A'))
    tail_mask.paste(0,mask=im.getchannel('A'))
    im=Image.alpha_composite(tail,im)
    im=im.resize((n,n),Image.Resampling.NEAREST)
    border=Image.new('RGBA',im.size,ink)
    border.putalpha(im.getchannel('A').filter(ImageFilter.MaxFilter(5 if n==128 else 3)))
    border.alpha_composite(im)
    assert border.getbbox()[3]==n*15//16
    return border,tail_mask.resize((128,128),Image.Resampling.NEAREST)


from PIL import ImageColor
from functools import lru_cache
import random

@lru_cache(None)
def rgb(value):
    return ImageColor.getrgb(value)

# Dark shadow, marking, base, highlight, bib, muzzle
palettes={
 'Ginger':(shade,rust,orange,sun,cream,white),
 'Black':('#222131','#323245','#38384c','#51516b','#424257','#51516b'),
 'White':('#a59ab0','#ddd9df','#eeeaf0','#fffefa','#f9f6f1','#ffffff'),
 'Brown':('#653529','#8d4629','#b96938','#e39752','#d78649','#efaa62'),
 'Gray':('#45435a','#565b76','#828da7','#abbdd0','#d5dbe5','#faf9ef')}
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

base,tailmask=template()
levels={rgb(v):i for i,v in enumerate((shade,rust,orange,sun,cream,white))}
def patch(x,y,style,coat):
    if coat=='Black and white':
        if style==1:
            return 'Black' if (y<35 and abs(x-49)>(y-16)*0.32 or x<36 and y<48) else 'White'
        return 'Black' if ((x-36)**2+(y-17)**2<132 or
            (x-25)**2+(y-35)**2<91 or x>54 and y<24) else 'White'
    if coat=='Calico':
        if style==2:
            if (x-37)**2+(y-16)**2<123 or (x-26)**2+(y-35)**2<64: return 'Black'
            if x>51 and y<30 or x<21 and y<50 or (x-36)**2+(y-44)**2<26: return 'Brown'
        else:
            if x>50 and y<23 or (x-18)**2+(y-39)**2<49: return 'Black'
            if (x-36)**2+(y-19)**2<114 or (x-30)**2+(y-32)**2<67: return 'Brown'
        return 'White'
    return coats[coat][0]

@lru_cache(maxsize=128)
def _render(coat,left,right,tail,style):
    color,pattern=tails(coat)[tail]
    im=base.copy()
    for y in range(128):
        for x in range(128):
            pixel=base.getpixel((x,y))
            if not pixel[3]: continue
            c=pixel[:3]
            if c in levels:
                level=levels[c]
                if tailmask.getpixel((x,y)):
                    fur=color
                    if level>=4 and pattern not in ('tip','both'): level-=2
                    elif level>=4: fur='White'
                    if level==1 and pattern not in ('rings','both'): level=2
                    if level==0 and pattern not in ('rings','both'): level=2
                else:
                    fur=patch((x+.5)/2,(y+.5)/2,style,coat)
                    if fur in ('White','Black') and level==1 and y<78: level=2
                c=rgb(palettes[fur][level])
            elif c==rgb(ink) and 'Black' in coats[coat]: c=rgb('#151421')
            elif c==rgb('#d08c69'): c=rgb('#242335' if coat=='Black' else '#aa96a1')
            elif c==rgb('#feffff'): c=(255,255,255)
            im.putpixel((x,y),(*c,255))
    d=ImageDraw.Draw(im)
    for x,w,eye in [(80,12,left),(108,8,right)]:
        dark,light=eyes[eye]
        mid=x+w//2
        d.rectangle((x+1,49,x+w-2,61),fill='#211829')
        d.rectangle((x+2,52,x+w-3,60),fill=dark)
        d.rectangle((x+2,59,x+w-3,61),fill=light)
        d.rectangle((mid-1,50,mid,58),fill='#151322')
        d.rectangle((x+1,50,x+3,52),fill='white')
        d.point((x+w-3,58),fill='white')
    whisker='#c0aabe' if coat=='Black' else '#8a5360'
    for y in (69,73):
        d.line((86,y,70,y+(y-71)*2),fill=whisker)
    for pt in [(87,68),(91,69),(89,71),(111,68),(109,70)]:
        d.point(pt,fill=whisker)
    return im

def render(coat='Ginger',left='Green',right=None,tail=None,style=1):
    """Return an independent 128x128 RGBA image. Eyes are in screen order."""
    if coat not in coats: raise ValueError('Unknown coat')
    if right is None: right=left
    if left not in eyes or right not in eyes: raise ValueError('Unknown eye color')
    if tail is None: tail=list(tails(coat))[-1] if coat in ('Ginger','Gray tabby') else next(iter(tails(coat)))
    if tail not in tails(coat): raise ValueError('Tail incompatible with coat')
    if style not in (1,2): raise ValueError('Unknown patch layout')
    return _render(coat,left,right,tail,style).copy()

def launch():
    import tkinter as tk
    from tkinter import ttk,filedialog
    from PIL import ImageTk
    root=tk.Tk()
    root.title('Cat Studio  /  128 px')
    root.configure(bg='#202035')
    panel=tk.Frame(root,bg='#202035',padx=24,pady=20)
    panel.pack(side='right',fill='y')
    canvas=tk.Label(root,bd=0)
    canvas.pack(side='left',padx=18,pady=18)
    def label(s):
        tk.Label(panel,text=s,fg='#fff0d5',bg='#202035',font=('Segoe UI',11,'bold')).pack(anchor='w',pady=(8,3))
    def combo(name,items):
        label(name)
        box=ttk.Combobox(panel,values=list(items),state='readonly',width=28)
        box.current(0)
        box.pack()
        box.bind('<<ComboboxSelected>>',refresh)
        return box
    def refresh(event=None):
        choices=list(tails(coat.get()))
        tail.configure(values=choices)
        if tail.get() not in choices: tail.current(0)
        layout.configure(state='readonly' if len(coats[coat.get()])>1 else 'disabled')
        cat=render(coat.get(),left.get(),right.get(),tail.get(),layout.current()+1)
        bg=Image.new('RGB',(128,128),'#b4cacc')
        draw=ImageDraw.Draw(bg)
        for i in range(0,128,8):
            for j in range(0,128,8):
                if (i+j)%16: draw.rectangle((i,j,i+7,j+7),fill='#c4d7d6')
        bg.paste(cat,mask=cat)
        canvas.photo=ImageTk.PhotoImage(bg.resize((384,384),Image.Resampling.NEAREST))
        canvas.configure(image=canvas.photo)
        canvas.cat=cat
    def shuffle():
        coat.current(random.randrange(len(coats)))
        tail.set(random.choice(list(tails(coat.get()))))
        left.set(random.choice(list(eyes)))
        right.set(left.get() if random.random()<.75 else random.choice(list(eyes)))
        layout.current(random.randrange(2))
        refresh()
    def save():
        path=filedialog.asksaveasfilename(defaultextension='.png',initialfile=coat.get().lower().replace(' ','_')+'_128.png',filetypes=[('PNG','*.png')])
        if path: canvas.cat.save(path,'PNG')
    coat=combo('Coat',coats)
    layout=combo('Patch layout',['Classic','Spotted'])
    tail=combo('Tail',tails('Ginger'))
    tail.current(3)
    left=combo('Left eye',eyes)
    right=combo('Right eye',eyes)
    ttk.Button(panel,text='Randomize',command=shuffle).pack(fill='x',pady=(20,6))
    ttk.Button(panel,text='Export transparent PNG',command=save).pack(fill='x')
    refresh()
    root.mainloop()

if __name__=='__main__':
    launch()
