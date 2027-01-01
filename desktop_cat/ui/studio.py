"""Cat Studio controls, sprite selection and PNG/GIF export."""
import random
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from desktop_cat.rendering import DIRECTIONS, POSES, coats, eyes, render, tails
from desktop_cat.rendering.gifs import ANIMATIONS, GROOMING, save_gif
from desktop_cat.rendering.palette import default_tail
from .preview import display

BACKGROUND = "#202035"


class Studio:
    def __init__(self, root):
        self.root = root
        root.configure(bg=BACKGROUND)
        self.panel = tk.Frame(root, bg=BACKGROUND, padx=24, pady=20)
        self.panel.pack(side="right", fill="y")
        self.canvas = tk.Label(root, bd=0)
        self.canvas.pack(side="left", padx=18, pady=18)
        self.actual = tk.Label(self.panel, bd=0, bg=BACKGROUND)
        self.actual.pack()

        self.pose = self.combo("Pose", POSES)
        self.coat = self.combo("Coat", coats)
        self.layout = self.combo("Patch layout", ["Classic", "Spotted"])
        self.tail = self.combo("Tail", tails(self.coat.get()))
        self.tail.set(default_tail(self.coat.get()))
        self.direction = self.combo("Facing", DIRECTIONS)
        self.left = self.combo("Left eye", eyes)
        self.right = self.combo("Right eye", eyes)
        ttk.Button(self.panel, text="Randomize", command=self.shuffle).pack(
            fill="x", pady=(20, 6))
        ttk.Button(self.panel, text="Export transparent PNG", command=self.save).pack(fill="x")
        export = ttk.Menubutton(self.panel, text="Export animated GIF")
        self.gif_menu = tk.Menu(export, tearoff=False)
        for name in ANIMATIONS:
            self.gif_menu.add_command(label=name, command=lambda key=name: self.save_animation(key))
        export.configure(menu=self.gif_menu)
        export.pack(fill="x", pady=(6, 0))
        self.refresh()

    def combo(self, name, items):
        label = tk.Label(self.panel, text=name, fg="#fff0d5", bg=BACKGROUND,
                         font=("Segoe UI", 11, "bold"))
        label.pack(anchor="w", pady=(8, 3))
        box = ttk.Combobox(self.panel, values=list(items), state="readonly", width=28)
        box.current(0)
        box.pack()
        box.bind("<<ComboboxSelected>>", self.refresh)
        return box

    def refresh(self, event=None):
        coat = self.coat.get()
        choices = list(tails(coat))
        self.tail.configure(values=choices)
        if self.tail.get() not in choices:
            self.tail.current(0)
        self.layout.configure(state="readonly" if len(coats[coat]) > 1 else "disabled")
        self.root.title(f"Cat Studio  /  {self.pose.get()}  /  96 px")
        self.canvas.cat = render(**self.appearance(), facing=self.direction.get(), pose=self.pose.get())
        display(self.canvas, self.actual, self.canvas.cat)

    def appearance(self):
        return dict(coat=self.coat.get(), left=self.left.get(), right=self.right.get(),
                    tail=self.tail.get(), style=self.layout.current() + 1)

    def save_animation(self, animation):
        facing = "Left" if self.direction.get() == "Left" else "Right"
        name = f"{self.coat.get()}_{animation}_{facing}.gif"
        if animation == GROOMING:
            name = f"{self.coat.get()}_paw_lick_front.gif"
        path = filedialog.asksaveasfilename(
            defaultextension=".gif", filetypes=[("GIF", "*.gif")],
            initialfile=name.lower().replace(",", "").replace(" ", "_"),
        )
        if path:
            try:
                save_gif(path, animation, facing, **self.appearance())
            except OSError as error:
                messagebox.showerror("Could not save GIF", str(error), parent=self.root)

    def shuffle(self):
        self.coat.current(random.randrange(len(coats)))
        self.tail.set(random.choice(list(tails(self.coat.get()))))
        self.left.set(random.choice(list(eyes)))
        self.right.set(self.left.get() if random.random() < .75 else random.choice(list(eyes)))
        self.layout.current(random.randrange(2))
        self.refresh()

    def save(self):
        name = f"{self.coat.get()}_{self.pose.get()}_{self.direction.get()}_96.png"
        path = filedialog.asksaveasfilename(
            defaultextension=".png", initialfile=name.lower().replace(" ", "_"),
            filetypes=[("PNG", "*.png")],
        )
        if path:
            self.canvas.cat.save(path, "PNG")


def launch():
    root = tk.Tk()
    Studio(root)
    root.mainloop()


if __name__ == "__main__":
    launch()
