import standing96 as c
import tkinter as tk
from tkinter import ttk,filedialog
from tempfile import TemporaryDirectory
from pathlib import Path
count=0
for coat in c.coats:
    for tail in c.tails(coat):
        for style in ([1,2] if len(c.coats[coat])>1 else [1]):
            for left in c.eyes:
                for right in c.eyes:
                    a=c.render(coat,left,right,tail,style)
                    assert a.size==(96,96) and a.mode=='RGBA' and a.getbbox()[3]==90
                    b=c.render(coat,left,right,tail,style,'Left')
                    assert b.transpose(c.Image.Transpose.FLIP_LEFT_RIGHT).tobytes()==c.render(coat,left,left,tail,style).tobytes()
                    count+=1
print(count)
try: c.render(tail='Black solid')
except ValueError: pass
else: raise AssertionError
def test(root):
    root.update()
    buttons=[w for w in root.winfo_children()[0].winfo_children() if isinstance(w,ttk.Button)]
    buttons[0].invoke()
    with TemporaryDirectory() as folder:
        dest=Path(folder)/'test.png'
        filedialog.asksaveasfilename=lambda **kw:str(dest)
        buttons[1].invoke()
        assert c.Image.open(dest).size==(96,96)
    root.destroy()
tk.Tk.mainloop=test
c.launch()
c.render().save('standing_ginger_96.png')
