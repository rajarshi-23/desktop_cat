from desktop_cat.ui import studio as c
from PIL import Image
import tkinter as tk
from tkinter import ttk,filedialog
from tempfile import TemporaryDirectory
from pathlib import Path
def test(root):
    root.update()
    buttons=[w for w in root.winfo_children()[0].winfo_children() if isinstance(w,ttk.Button)]
    buttons[0].invoke()
    with TemporaryDirectory() as folder:
        dest=Path(folder)/'test.png'
        filedialog.asksaveasfilename=lambda **kw:str(dest)
        buttons[1].invoke()
        assert Image.open(dest).size==(96,96)
    root.destroy()
if __name__ == "__main__":
    tk.Tk.mainloop=test
    c.launch()
