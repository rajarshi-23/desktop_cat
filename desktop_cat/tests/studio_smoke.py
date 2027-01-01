from desktop_cat.ui import studio as c
from PIL import Image
import tkinter as tk
from tkinter import ttk,filedialog
from tempfile import TemporaryDirectory
from pathlib import Path
def test(root):
    root.update()
    panel, canvas = root.winfo_children()
    buttons=[w for w in panel.winfo_children() if isinstance(w,ttk.Button)]
    boxes = [w for w in panel.winfo_children() if isinstance(w, ttk.Combobox)]
    pose = boxes[0]
    facing = next(box for box in boxes if 'Front' in box['values'])
    buttons[0].invoke()
    with TemporaryDirectory() as folder:
        dest=Path(folder)/'test.png'
        def save_path(**kw):
            assert kw['initialfile'].endswith('_' + pose.get().lower() + '_' + facing.get().lower() + '_96.png')
            return str(dest)
        filedialog.asksaveasfilename = save_path
        frames = set()
        for name in ('Standing', 'Sitting'):
            pose.set(name)
            pose.event_generate('<<ComboboxSelected>>')
            for view in ('Front', 'Back', 'Left', 'Right'):
                facing.set(view)
                facing.event_generate('<<ComboboxSelected>>')
                root.update()
                assert name in root.title()
                buttons[1].invoke()
                with Image.open(dest) as exported:
                    assert exported.size == (96, 96) and exported.mode == 'RGBA'
                    assert exported.tobytes() == canvas.cat.tobytes()
                    frames.add(exported.tobytes())
        assert len(frames) == 8
        export = next(w for w in panel.winfo_children() if isinstance(w, ttk.Menubutton))
        menu = root.nametowidget(str(export["menu"]))
        for index in range(len(c.ANIMATIONS)):
            dest = Path(folder) / f"loop_{index}.gif"
            filedialog.asksaveasfilename = lambda **kw: str(dest)
            menu.invoke(index)
            with Image.open(dest) as gif:
                assert gif.format == "GIF" and gif.info["loop"] == 0
                assert gif.n_frames > 1
    root.destroy()
if __name__ == "__main__":
    tk.Tk.mainloop=test
    c.launch()
