"""Run with python -m desktop_cat.ui.ginger_walk. Click the cat to quit."""
import ctypes
from ctypes import wintypes
import tkinter as tk

from PIL import ImageTk

from desktop_cat.rendering.patrol import patrol


def work_area():
    # SPI_GETWORKAREA excludes the taskbar on the primary Windows monitor.
    area = wintypes.RECT()
    if not ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(area), 0):
        raise ctypes.WinError()
    return area


def launch():
    area = work_area()
    root = tk.Tk()
    root.withdraw()
    key = '#ff00ff'
    root.overrideredirect(True)
    root.attributes('-transparentcolor', key, '-topmost', True)
    label = tk.Label(root, bg=key, borderwidth=0, highlightthickness=0)
    label.pack()
    root.bind('<Button-1>', lambda event: root.destroy())
    root.bind('<Button-3>', lambda event: root.destroy())
    root.bind('<Escape>', lambda event: root.destroy())

    width = area.right - area.left - 24
    frames = iter(patrol(width))
    images = {}

    def advance():
        nonlocal frames
        item = next(frames, None)
        if item is None:
            frames = iter(patrol(width))
            item = next(frames)
        x, sprite, delay = item
        pixels = sprite.tobytes()
        if pixels not in images:
            images[pixels] = ImageTk.PhotoImage(sprite)
        label.configure(image=images[pixels])
        root.geometry(f'96x96+{area.left + 12 + x}+{area.bottom - 96}')
        root.after(delay, advance)

    advance()
    root.deiconify()
    root.mainloop()


if __name__ == '__main__':
    launch()
