import random
from PIL import Image, ImageDraw
from desktop_cat.rendering.sprite_generator import coats, eyes, render, tails


def launch():
    import tkinter as tk
    from tkinter import ttk,filedialog
    from PIL import ImageTk
    root=tk.Tk()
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
        root.title(f'Cat Studio  /  {pose.get()}  /  96 px')
        cat=render(coat.get(),left.get(),right.get(),tail.get(),layout.current()+1,
                   direction.get(),pose=pose.get())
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
        name = f'{coat.get()}_{pose.get()}_{direction.get()}_96.png'.lower().replace(' ', '_')
        path=filedialog.asksaveasfilename(defaultextension='.png',initialfile=name,filetypes=[('PNG','*.png')])
        if path: canvas.cat.save(path,'PNG')
    pose=combo('Pose',['Standing','Sitting'])
    coat=combo('Coat',coats)
    layout=combo('Patch layout',['Classic','Spotted'])
    tail=combo('Tail',tails('Ginger'))
    tail.current(3)
    direction=combo('Facing',['Right','Left','Front','Back'])
    left=combo('Left eye',eyes)
    right=combo('Right eye',eyes)
    ttk.Button(panel,text='Randomize',command=shuffle).pack(fill='x',pady=(20,6))
    ttk.Button(panel,text='Export transparent PNG',command=save).pack(fill='x')
    refresh()
    root.mainloop()

if __name__=='__main__':
    launch()
