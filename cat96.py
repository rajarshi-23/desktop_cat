"""Run with Python and Pillow. Coordinates use a 64-unit design grid."""
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
out = Path(__file__).resolve().parent
from PIL import ImageColor
from functools import lru_cache
import random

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
tones={
 'Ginger':('#ae4222','#d65724','#f88730','#ffb743','#ffdfa1','#fff3d3'),
 'Gray':('#45445d','#585976','#888ea9','#b1bfd4','#dfe6ef','#fffafa'),
 'Brown':('#713421','#974222','#c06a32','#e58a42','#db803b','#ef9a51'),
 'Black':('#242035','#2c2a41','#393850','#51526c','#424159','#515069'),
 'White':('#aca2b9','#cfc8d6','#f5eee9','#fffdf5','#fff7f2','#ffffff')}
outline='#311e32'
def layer():
    a=Image.new('L',(96,96))
    return a,ImageDraw.Draw(a)

def paint(dst,a,color,patches=(),width=2):
    # Levels 1 through 6 are fur tones. Zero leaves the layer clear.
    mask=a.point([0]+[255]*255)
    if width:
        dst.paste(outline,(0,0,96,96),mask.filter(ImageFilter.MaxFilter(2*width+1)))
    def shade_map(name):
        return Image.merge('RGB',tuple(a.point([0]+[rgb(v)[i] for v in tones[name]]+[0]*249) for i in range(3)))
    tile=shade_map(color)
    for name,ovals in patches:
        patch,d=layer()
        for box in ovals: d.ellipse(box,255)
        tile.paste(shade_map(name),mask=patch)
    dst.paste(tile,mask=mask)

def draw_tail(dst,choice):
    color,pattern=choice
    a,d=layer()
    path=[(28,66),(21,65),(16,61),(12,56),(10,49),(10,40),(11,35),(14,32),(17,32)]
    for level,r,dy in [(1,6,0),(3,5,-1)]:
        for (x,y),(u,v) in zip(path,path[1:]):
            d.line((x,y+dy,u,v+dy),level,2*r+1)
        for x,y in path: d.ellipse((x-r,y+dy-r,x+r,y+dy+r),level)
    shape=a.copy()
    if pattern in ('both','rings'):
        d.arc((-2,35,21,48),26,154,1,4)
        d.arc((4,42,28,58),75,151,1,4)
        d.polygon([(14,67),(18,61),(22,60),(20,70)],1)
    d.arc((5,27,23,46),188,255,4,2)
    a.paste(0,mask=shape.point([255]+[0]*255))
    tip=[('White',[(5,21,27,38),(11,34,19,40)])] if pattern in ('both','tip') else []
    paint(dst,a,color,tip)

def body(dst,base,coat,style):
    a,d=layer()
    for x in (68,):
        d.rounded_rectangle((x,66,x+10,85),4,1)
        d.ellipse((x,78,x+13,86),2)
    paint(dst,a,base)
    a,d=layer()
    d.ellipse((19,41,75,84),1)
    d.ellipse((20,42,75,78),3)
    d.ellipse((24,43,61,61),4)
    d.ellipse((23,47,67,74),3)
    d.ellipse((34,67,69,79),5)
    d.ellipse((32,69,63,82),5)
    d.ellipse((24,52,53,75),3)
    d.ellipse((53,49,73,76),5)
    d.ellipse((59,56,73,71),6)
    d.ellipse((20,56,45,82),1)
    d.ellipse((20,55,43,81),3)
    for x in (22,55):
        d.rounded_rectangle((x,66,x+12,86),5,3)
        d.ellipse((x,78,x+15,87),5)
        d.ellipse((x+3,79,x+15,85),6)
        d.line((x+10,85,x+10,87),2)
    silhouette=a.copy()
    if coat in ('Ginger','Gray tabby'):
        for x,y in [(30,46),(38,43),(46,43)]:
            d.polygon([(x,y),(x+5,y-1),(x+2,y+8),(x,y+5)],2)
        for y in (60,67):
            d.polygon([(21,y),(30,y+2),(25,y+4),(21,y+4)],2)
    a.paste(0,mask=silhouette.point([255]+[0]*255))
    marks=[]
    if coat in ('Black and white','Calico'):
        other='Brown' if coat=='Calico' else 'Black'
        marks=[(other,[(26,36,60,62),(46,46,62,67)]),('Black',[(11,41,37,68),(18,54,32,72)])] if style==1 else [('Black',[(27,33,56,56),(39,45,51,60)]),(other,[(11,53,31,69),(48,61,57,70)])]
    paint(dst,a,base,marks)

def head(dst,base,coat,style):
    a,d=layer()
    for ear in [[(42,36),(41,15),(43,10),(46,10),(61,22)],[(69,23),(83,10),(86,10),(88,15),(87,36)]]:
        d.polygon(ear,3)
    d.ellipse((40,21,90,64),1)
    d.ellipse((40,20,90,61),3)
    d.ellipse((46,20,84,46),4)
    d.ellipse((43,25,88,58),3)
    for x in (40,72):
        d.ellipse((x,41,x+18,58),3)
    d.ellipse((49,50,86,62),5)
    d.ellipse((60,47,72,58),6)
    d.ellipse((69,47,81,58),6)
    silhouette=a.copy()
    if coat in ('Ginger','Gray tabby'):
        for x,y in [(55,23),(64,21),(73,23)]:
            d.polygon([(x,y),(x+6,y),(x+4,y+6),(x+3,y+9),(x+1,y+6)],2)
        for y in (41,47):
            d.polygon([(41,y),(49,y+3),(42,y+4)],2)
            d.polygon([(89,y),(85,y+2),(89,y+4)],2)
    a.paste(0,mask=silhouette.point([255]+[0]*255))
    marks=[]
    if coat in ('Black and white','Calico'):
        other='Brown' if coat=='Calico' else 'Black'
        marks=[(other,[(31,2,66,41),(37,23,63,50),(39,32,54,53)]),('Black',[(69,0,98,39),(74,24,96,49)])] if style==1 else [('Black',[(32,2,59,34),(46,24,64,47)]),(other,[(74,1,97,32),(77,19,91,36)])]
    paint(dst,a,base,marks)
    d=ImageDraw.Draw(dst)
    for ear in [[(45,29),(44,15),(46,15),(54,23)],[(77,22),(84,15),(85,16),(85,29)]]:
        d.polygon(ear,'#ba5360')
        d.polygon([(ear[0][0],ear[0][1]-2),(ear[1][0],19),ear[3]],'#ff9996')

def face(dst,left,right):
    d=ImageDraw.Draw(dst)
    for x,name in [(56,left),(80,right)]:
        dark,light=eyes[name]
        d.ellipse((x-5,36,x+4,47),'#271829')
        d.ellipse((x-4,39,x+3,46),dark)
        d.ellipse((x-3,42,x+2,46),light)
        d.ellipse((x-3,37,x+2,44),'#221629')
        d.ellipse((x-3,38,x,41),'white')
        d.point((x+2,44),'white')
    for x in (48,83): d.ellipse((x,48,x+5,49),'#f59186')
    d.line([(65,54),(66,55),(68,55),(70,53),(72,55),(74,55),(75,54)],outline,1)
    d.polygon([(66,50),(67,49),(73,49),(74,50),(70,54)],outline)
    d.line((68,50,72,50),'#ff8993',2)
    for x in (59,80):
        d.point((x,53),'#ab6865')
        d.point((x+2,52),'#ab6865')
    for y in (53,56):
        d.line((54,y,41,y+(y-54)),'#96585a')
        d.line((84,y,93,y+(y-54)),'#96585a')

@lru_cache(maxsize=128)
def _render(coat,left,right,tail,style):
    dst=Image.new('RGBA',(96,96))
    base=coats[coat][-1]
    draw_tail(dst,tails(coat)[tail])
    body(dst,base,coat,style)
    head(dst,base,coat,style)
    face(dst,left,right)
    return dst

def render(coat='Ginger',left='Green',right=None,tail=None,style=1):
    """Return an independent 96x96 RGBA image. Eyes are in screen order."""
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
    root.title('Cat Studio  /  96 px')
    root.configure(bg='#202035')
    panel=tk.Frame(root,bg='#202035',padx=24,pady=20)
    panel.pack(side='right',fill='y')
    canvas=tk.Label(root,bd=0)
    canvas.pack(side='left',padx=18,pady=18)
    actual=tk.Label(panel,bd=0,bg='#202035')
    actual.pack()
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
        bg=Image.new('RGB',(96,96),'#b4cacc')
        draw=ImageDraw.Draw(bg)
        for i in range(0,96,8):
            for j in range(0,96,8):
                if (i+j)%16: draw.rectangle((i,j,i+7,j+7),fill='#c4d7d6')
        bg.paste(cat,mask=cat)
        canvas.photo=ImageTk.PhotoImage(bg.resize((384,384),Image.Resampling.NEAREST))
        canvas.configure(image=canvas.photo)
        canvas.cat=cat
        actual.photo=ImageTk.PhotoImage(cat)
        actual.configure(image=actual.photo)
    def shuffle():
        coat.current(random.randrange(len(coats)))
        tail.set(random.choice(list(tails(coat.get()))))
        left.set(random.choice(list(eyes)))
        right.set(left.get() if random.random()<.75 else random.choice(list(eyes)))
        layout.current(random.randrange(2))
        refresh()
    def save():
        path=filedialog.asksaveasfilename(defaultextension='.png',initialfile=coat.get().lower().replace(' ','_')+'_96.png',filetypes=[('PNG','*.png')])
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
