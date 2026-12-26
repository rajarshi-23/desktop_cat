"""Windows desktop cat sizing study. Run with python compare_cats.py."""
import ctypes
from ctypes import wintypes
import sys
from PIL import Image, ImageTk, ImageDraw
import tkinter as tk
import cat64, cat128

user = ctypes.WinDLL("user32", use_last_error=True)
try:
    user.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
except AttributeError:
    user.SetProcessDPIAware()
sizes = (64, 80, 96, 128)
key = '#01ff02'
root = tk.Tk()
root.withdraw()
root.overrideredirect(True)
root.configure(bg=key)
root.attributes('-transparentcolor',key,'-topmost',True)
root.title('Cat size comparison')
canvas = tk.Canvas(root, bg=key, bd=0, highlightthickness=0)
canvas.pack()
sprites = {64: cat64.render(), 128: cat128.render()}
for size in (80,96):
    sprites[size] = sprites[128].resize((size,size),Image.Resampling.NEAREST)
photos = {n:ImageTk.PhotoImage(im) for n,im in sprites.items()}
solo = None
last = None

def workarea():
    r = wintypes.RECT()
    if not user.SystemParametersInfoW(48,0,ctypes.byref(r),0):
        raise ctypes.WinError(ctypes.get_last_error())
    return r.right,r.bottom

def pill(x,y,width,label,action,accent=False):
    tag = 'button'+str(x)+'_'+str(y)
    bg,fg = ('#ffca80','#302033') if accent else ('#29263e','#fff3df')
    canvas.create_rectangle(x-width//2,y-10,x+width//2,y+10,fill=bg,outline='',tags=tag)
    canvas.create_text(x,y,text=label,font=('Segoe UI',-12,'bold'),fill=fg,tags=tag)
    canvas.tag_bind(tag,'<Button-1>',lambda e: action())

def show(choice=None):
    global solo,last
    solo = choice
    last = workarea()
    right,bottom = last
    items = sizes if solo is None else (solo,)
    width = 520 if solo is None else 164
    height = 172
    canvas.delete('all')
    canvas.configure(width=width,height=height)
    root.geometry(f'{width}x{height}+{right-width-14}+{bottom-height-10}')
    for i,n in enumerate(items):
        x = (76,182,300,440)[i] if solo is None else width//2
        y = height-sprites[n].getbbox()[3]
        tag = 'cat'+str(n)
        canvas.create_image(x,y,anchor='n',image=photos[n],tags=tag)
        action = (lambda size=n: show(size)) if solo is None else (lambda:show())
        canvas.tag_bind(tag,'<Button-1>',lambda e,f=action:f())
        if solo is None:
            pill(x,y-12,64,f'{n} px',action)
        else:
            pill(24,13,42,'All',action,True)
            pill(86,13,70,f'{n} px  >',lambda:show(sizes[(sizes.index(n)+1)%4]))
    pill(width-13,13,22,'X',root.destroy)
    root.deiconify()

def watch():
    if workarea()!=last:
        show(solo)
    root.after(1500,watch)

canvas.bind('<Button-3>',lambda e:root.destroy())
root.bind('<Escape>',lambda e:root.destroy())
show()
if '--test' in sys.argv:
    for n in (*sizes,None):
        show(n)
        root.update()
        assert root.winfo_y()+root.winfo_height()==workarea()[1]-10
        assert all(photos[k].width()==photos[k].height()==k for k in sizes)
    print('All views passed',workarea(),root.winfo_geometry(),flush=True)
    root.destroy()
else:
    watch()
    root.mainloop()
